"""Inventory local IBM i source members using names and an optional profile."""

import sys

sys.dont_write_bytecode = True
from _scanning import SourceScan, json_text, rpg_format, scan_command, scan_parser, write_outputs


def run():
    args = scan_parser(__doc__).parse_args()
    scan = SourceScan(args)
    records = []
    for entry, lines in scan.sources():
        entry["rpg_format"] = (
            rpg_format(lines)
            if lines is not None and entry["language"] in {"rpg", "sqlrpg"}
            else None
        )
        records.append(entry)
    records.sort(key=lambda entry: entry["path"])
    paths = {entry["path"] for entry in records}
    objects = sorted(scan.config.get("objects", []), key=lambda item: (item["path"], item["kind"], item["name"]))
    for item in objects:
        if item["path"] not in paths:
            scan.diagnostics.append({"path": item["path"], "code": "missing-object-source",
                                     "detail": "profile entry has no inventoried source"})
    payload = scan.report(sources=records, objects=[item for item in objects if item["path"] in paths])
    write_outputs(scan.output, {"inventory.json": json_text(payload)})
    return 2 if payload["partial"] else 0


if __name__ == "__main__":
    sys.exit(scan_command(run))
