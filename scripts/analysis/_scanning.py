"""Shared file discovery and reporting for the IBM i analysis commands."""

import argparse
import codecs
import fnmatch
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys


VERSION = 1
LANGUAGES = {"rpg", "sqlrpg", "cl", "cobol", "sqlcobol", "sql", "dds"}
OBJECT_KINDS = {"program", "procedure", "file", "database", "sql-procedure", "include"}
EXTENSIONS = {
    "rpg": (".rpg", ".rpgle"),
    "sqlrpg": (".sqlrpg", ".sqlrpgle"),
    "cl": (".cl", ".clle", ".clp"),
    "cobol": (".cbl", ".cob", ".cblle", ".cpy", ".cop"),
    "sqlcobol": (".sqlcbl", ".sqlcblle"),
    "sql": (".sql",),
    "dds": (".dds", ".pf", ".lf", ".dspf", ".prtf"),
}
EXCLUDED_DIRS = {
    ".git", ".hg", ".svn", ".venv", "venv", "__pycache__", "node_modules",
    "vendor", "packages", "dist", "build", "target", "out", "outputs", ".cache",
    "analysis-output",
}
BOMS = (
    (codecs.BOM_UTF32_LE, "utf-32"),
    (codecs.BOM_UTF32_BE, "utf-32"),
    (codecs.BOM_UTF8, "utf-8-sig"),
    (codecs.BOM_UTF16_LE, "utf-16"),
    (codecs.BOM_UTF16_BE, "utf-16"),
)
RPG_FIXED = re.compile(r"^[ 0-9]{5}[HFDICOP](?!\*)", re.I)
RPG_FREE_CODE = re.compile(
    r"^\s*(?:ctl-opt|dcl-[a-z]+|end-[a-z]+|monitor|on-error|eval|if|for|"
    r"dow|dou|select|begsr|endsr|exsr|return|callp|exec\s+sql)\b", re.I
)


def add_output_argument(parser):
    parser.add_argument("--output-dir", required=True, type=Path)


def scan_parser(description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--config", type=Path, help="JSON profile")
    parser.add_argument("--exclude", action="append", default=[], metavar="PATTERN")
    add_output_argument(parser)
    return parser


def parse_config(path):
    config = {} if path is None else read_json(path)
    allowed = {"rules", "exclude", "objects"}
    if not isinstance(config, dict) or set(config) - allowed:
        raise ValueError("config must contain only rules, exclude and/or objects")
    for key in allowed:
        if key in config and not isinstance(config[key], list):
            raise ValueError(f"config {key} must be an array")
    if any(not isinstance(item, str) or not item for item in config.get("exclude", [])):
        raise ValueError("exclusions must be nonempty glob strings")
    for rule in config.get("rules", []):
        if not isinstance(rule, dict) or set(rule) - {"pattern", "language", "encoding"}:
            raise ValueError("a source rule contains pattern, language and optional encoding")
        if not isinstance(rule.get("pattern"), str) or not rule["pattern"]:
            raise ValueError("source rule pattern must be a nonempty string")
        if not isinstance(rule.get("language"), str) or rule["language"] not in LANGUAGES:
            raise ValueError("source rule has an unknown language")
        if "encoding" in rule:
            if not isinstance(rule["encoding"], str):
                raise ValueError("source rule encoding must be a codec name")
            codecs.lookup(rule["encoding"])
    for item in config.get("objects", []):
        if not isinstance(item, dict) or set(item) != {"path", "kind", "name"}:
            raise ValueError("an object entry contains path, kind and name")
        if not isinstance(item["path"], str) or not isinstance(item["name"], str):
            raise ValueError("object path and name must be strings")
        path_parts = PurePosixPath(item["path"]).parts
        if not path_parts or ".." in path_parts or ":" in item["path"] or "\\" in item["path"]:
            raise ValueError("object paths must be relative POSIX paths within the root")
        if item["path"].startswith("/") or not item["name"].strip():
            raise ValueError("object path and name must not be empty or absolute")
        if not isinstance(item["kind"], str) or item["kind"] not in OBJECT_KINDS:
            raise ValueError("unknown object kind")
    return config


def read_json(path):
    with path.open(encoding="utf-8-sig") as stream:
        return json.load(stream)


def matches(path, pattern):
    return fnmatch.fnmatchcase(path, pattern) or (
        pattern.startswith("**/") and fnmatch.fnmatchcase(path, pattern[3:])
    )


def source_rule(relative, rules):
    for rule in rules:
        if matches(relative, rule["pattern"]):
            return rule["language"], rule.get("encoding")
    suffix = PurePosixPath(relative).suffix.lower()
    for language, extensions in EXTENSIONS.items():
        if suffix in extensions:
            return language, None
    return None, None


def is_link_or_reparse(path):
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def decode_source(data, encoding):
    if encoding:
        text = data.decode(encoding)
        return text.removeprefix("\ufeff"), encoding, "configured"
    for bom, codec in BOMS:
        if data.startswith(bom):
            return data.decode(codec), codec, "bom"
    text = data.decode("utf-8")
    if "\x00" in text or any(ord(char) < 32 and char not in "\r\n\t\f" for char in text):
        raise ValueError("unexpected control characters; supply the source encoding")
    return text, "ascii" if data.isascii() else "utf-8", "bytes"


def split_source(text):
    if not text:
        return []
    lines = re.split(r"\r\n|\n|\r", text)
    if lines[-1] == "":
        lines.pop()
    return lines


def rpg_format(lines):
    fixed = []
    free = []
    fully_free = False
    first_content = True
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        stripped = line.strip()
        if first_content and re.match(r"^\*\*FREE(?:\s|$)", line, re.I):
            free.append(number)
            fully_free = True
        elif stripped.startswith("//") or (not fully_free and line[6:7] == "*"):
            continue
        elif not fully_free and RPG_FIXED.match(line):
            fixed.append(number)
        elif not fully_free and re.match(r"^\s*/(?:END-)?FREE\b", line, re.I):
            free.append(number)
        elif RPG_FREE_CODE.match(line):
            free.append(number)
        first_content = False
    if fully_free:
        label, confidence = "Free", "high"
    elif fixed and free:
        label, confidence = "Mixed", "medium"
    elif fixed:
        label, confidence = "Fixed", "medium"
    elif free:
        label, confidence = "Free", "medium"
    else:
        label, confidence = "Unknown", "low"
    return {"format": label, "confidence": confidence, "fully_free_marker": fully_free,
            "fixed_lines": fixed[:10], "free_lines": free[:10]}


class SourceScan:
    def __init__(self, args):
        self.root = args.root.resolve(strict=True)
        if not self.root.is_dir():
            raise ValueError("--root must be a directory")
        self.output = args.output_dir.resolve()
        if self.root == self.output:
            raise ValueError("--output-dir must differ from the source root")
        self.config = parse_config(args.config)
        self.exclusions = self.config.get("exclude", []) + args.exclude
        self.diagnostics = []

    def excluded(self, relative):
        return any(matches(relative, pattern) for pattern in self.exclusions)

    def on_error(self, error):
        relative = os.path.relpath(error.filename or self.root, self.root)
        self.diagnostics.append({
            "path": Path(relative).as_posix(), "code": "walk-error",
            "detail": error.strerror or "source directory could not be read",
        })

    def sources(self):
        for base, dirs, files in os.walk(self.root, onerror=self.on_error, followlinks=False):
            directory = Path(base)
            keep = []
            for name in sorted(dirs):
                candidate = directory / name
                relative = candidate.relative_to(self.root).as_posix()
                if name.casefold() in EXCLUDED_DIRS or candidate == self.output or self.excluded(relative):
                    continue
                try:
                    if not is_link_or_reparse(candidate):
                        keep.append(name)
                except OSError as error:
                    self.on_error(error)
            dirs[:] = keep
            for name in sorted(files):
                candidate = directory / name
                relative = candidate.relative_to(self.root).as_posix()
                language, encoding = source_rule(relative, self.config.get("rules", []))
                if not language or self.excluded(relative):
                    continue
                try:
                    if is_link_or_reparse(candidate) or not candidate.is_file():
                        continue
                    data = candidate.read_bytes()
                except OSError as error:
                    self.on_error(error)
                    continue
                entry = {"path": relative, "language": language, "extension": candidate.suffix,
                         "size_bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                         "encoding": None, "encoding_basis": None, "line_count": None}
                try:
                    source, codec, basis = decode_source(data, encoding)
                except (UnicodeError, ValueError, LookupError) as error:
                    detail = error.reason if isinstance(error, UnicodeError) else str(error)
                    self.diagnostics.append({"path": relative, "code": "decode-error", "detail": detail})
                    yield entry, None
                    continue
                lines = split_source(source)
                entry.update(encoding=codec, encoding_basis=basis, line_count=len(lines))
                yield entry, lines

    def report(self, **fields):
        return {"schema_version": VERSION, **fields, "partial": bool(self.diagnostics),
                "diagnostics": sorted(self.diagnostics, key=lambda item: (item["path"], item["code"]))}


def json_text(payload):
    return json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def write_outputs(directory, outputs):
    """Use exclusive creation so an existing report or source is preserved."""
    directory.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for name, content in outputs.items():
            path = directory / name
            stream = path.open("x", encoding="utf-8", newline="\n")
            created.append(path)
            with stream:
                stream.write(content)
    except OSError:
        for path in created:
            try:
                path.unlink()
            except OSError:
                pass
        raise


def scan_command(action):
    try:
        return action()
    except (OSError, ValueError, LookupError) as error:
        print(f"analysis: {error}", file=sys.stderr)
        return 1
