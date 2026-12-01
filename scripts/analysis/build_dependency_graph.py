"""Build a source dependency graph from matching inventory and references files."""

import argparse
from collections import defaultdict
import hashlib
from pathlib import Path, PurePosixPath
import posixpath
import re
import sys

sys.dont_write_bytecode = True
from _scanning import OBJECT_KINDS, VERSION, add_output_argument, json_text, read_json, scan_command, write_outputs


RELATIONS = {
    "program": "caller-callee",
    "procedure": "caller-callee",
    "sql-procedure": "database-dependency",
    "database": "database-dependency",
    "file": "file-dependency",
    "include": "include-dependency",
}
SQL_IDENTIFIER = re.compile(r'"(?:[^"]|"")*"|[^"./]+|[./]')


def lookup_key(kind, value):
    value = value.strip()
    if kind in {"database", "sql-procedure"}:
        # SQL delimited identifiers preserve case and embedded punctuation.
        return (kind, "".join(
            part if part.startswith('"') else part.upper()
            for part in SQL_IDENTIFIER.findall(value)
        ))
    if kind == "include":
        if value.startswith(("./", "../")) or "/" in value and "." in PurePosixPath(value).name:
            return (kind, value)
    return kind, value.upper()


def node_id(kind, key):
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
    return f"{kind}_{digest}"


def manifest(document, field):
    if not isinstance(document, dict) or document.get("schema_version") != VERSION:
        raise ValueError("expected a version 1 analysis document")
    if not isinstance(document.get(field), list):
        raise ValueError(f"missing {field} array")
    return document[field]


def text_field(record, key):
    if not isinstance(record, dict) or not isinstance(record.get(key), str) or not record[key]:
        raise ValueError(f"invalid or missing {key}")
    return record[key]


def source_index(document):
    index = {}
    for item in manifest(document, "sources"):
        path = text_field(item, "path")
        if path in index:
            raise ValueError(f"duplicate source path: {path}")
        index[path] = (
            text_field(item, "sha256"), text_field(item, "language"), item.get("encoding")
        )
    return index


def object_index(inventory, paths):
    result = defaultdict(set)
    for item in manifest(inventory, "objects"):
        path = text_field(item, "path")
        kind = text_field(item, "kind")
        name = text_field(item, "name")
        if path not in paths or kind not in OBJECT_KINDS:
            raise ValueError(f"invalid profile object entry: {path}")
        result[lookup_key(kind, name)].add(path)
    return result


def resolve(row, objects, paths):
    kind, value, mode = row["target_kind"], row["value"], row["modality"]
    if mode != "static":
        return [], mode
    if kind == "include" and value.startswith(("./", "../")):
        target = posixpath.normpath(posixpath.join(posixpath.dirname(row["path"]), value))
        if target in paths:
            return [target], "explicit-relative-path"
    matches = sorted(objects.get(lookup_key(kind, value), []))
    if len(matches) == 1:
        return matches, "profile-object"
    if matches:
        return matches, "ambiguous-profile-object"
    return [], "no-declared-target"


def build_graph(inventory, references):
    sources = source_index(inventory)
    if sources != source_index(references):
        raise ValueError("inventory and references must use the same sources, profile and bytes")
    objects = object_index(inventory, sources)
    source_nodes = {path: node_id("source", path) for path in sources}
    nodes = {identifier: {"id": identifier, "kind": "source", "label": path,
                          "language": sources[path][1]}
             for path, identifier in source_nodes.items()}
    edges = []
    for row in manifest(references, "references"):
        path = text_field(row, "path")
        kind = text_field(row, "target_kind")
        value = text_field(row, "value")
        ref_type = text_field(row, "type")
        modality = text_field(row, "modality")
        confidence = text_field(row, "confidence")
        line = row.get("line")
        if (path not in sources or kind not in RELATIONS or type(line) is not int or line < 1
                or modality not in {"static", "dynamic", "indeterminate"}):
            raise ValueError(f"invalid reference in {path}")
        matches, reason = resolve(row, objects, sources)
        # An unresolved dynamic expression is scoped to its reference.
        # Repeated static names in different source units may resolve differently.
        if len(matches) == 1:
            target = source_nodes[matches[0]]
            resolution = "resolved-to-source"
        else:
            key = json_text([path, line if modality != "static" else None, kind, value, reason])
            target = node_id("unresolved", key)
            nodes[target] = {"id": target, "kind": "unresolved", "label": value,
                             "target_kind": kind, "reason": reason}
            resolution = "unresolved"
        edges.append({
            "caller": source_nodes[path], "callee": target,
            "relation": RELATIONS[kind], "resolution": resolution, "basis": reason,
            "candidates": matches, "reference": {"path": path, "line": line, "type": ref_type,
                                               "value": value, "target_kind": kind,
                                               "modality": modality, "confidence": confidence},
        })
    edges.sort(key=lambda edge: (
        edge["reference"]["path"], edge["reference"]["line"],
        edge["reference"]["type"], edge["reference"]["value"],
    ))
    return {
        "schema_version": VERSION,
        "partial": bool(inventory.get("partial") or references.get("partial")),
        "input_diagnostics": {"inventory": inventory.get("diagnostics", []),
                              "references": references.get("diagnostics", [])},
        "nodes": sorted(nodes.values(), key=lambda node: (node["kind"], node["label"], node["id"])),
        "edges": edges,
    }


def mermaid_label(label):
    # Keep only simple label characters literal. Mermaid entity-escapes the rest.
    return "".join(char if char.isalnum() or char in " _.-/" else f"#{ord(char)};"
                   for char in label)


def render_mermaid(graph):
    lines = ["flowchart LR"]
    names = {node["id"]: f"n{index}" for index, node in enumerate(graph["nodes"], 1)}
    for node in graph["nodes"]:
        identifier = names[node["id"]]
        label = mermaid_label(node["label"])
        if node["kind"] == "unresolved":
            label = f"No resuelto · {label}"
        lines.append(f'    {identifier}["{label}"]')
    drawn = set()
    for edge in graph["edges"]:
        start = names[edge["caller"]]
        end = names[edge["callee"]]
        relation = edge["relation"]
        key = (start, end, relation)
        if key in drawn:
            continue
        drawn.add(key)
        if edge["resolution"] == "unresolved":
            lines.append(f"    {start} -. {relation} .-> {end}")
        else:
            lines.append(f"    {start} -->|{relation}| {end}")
    if not names:
        lines.append('    empty["Sin fuentes en el alcance"]')
    return "\n".join(lines) + "\n"


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", required=True, type=Path)
    parser.add_argument("--references", required=True, type=Path)
    add_output_argument(parser)
    args = parser.parse_args()
    graph = build_graph(read_json(args.inventory), read_json(args.references))
    write_outputs(args.output_dir.resolve(), {
        "dependency-graph.json": json_text(graph),
        "dependency-graph.mmd": render_mermaid(graph),
    })
    return 2 if graph["partial"] else 0


if __name__ == "__main__":
    sys.exit(scan_command(run))
