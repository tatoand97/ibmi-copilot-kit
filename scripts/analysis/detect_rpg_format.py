"""Report heuristic Fixed, Free, Mixed or Unknown classifications."""

import sys

sys.dont_write_bytecode = True
from _scanning import SourceScan, json_text, rpg_format, scan_command, scan_parser, write_outputs


def run():
    args = scan_parser(__doc__).parse_args()
    scan = SourceScan(args)
    formats = []
    for entry, lines in scan.sources():
        if entry["language"] not in {"rpg", "sqlrpg"}:
            continue
        result = rpg_format([] if lines is None else lines)
        formats.append({"path": entry["path"], "sha256": entry["sha256"], **result})
    payload = scan.report(formats=sorted(formats, key=lambda entry: entry["path"]))
    write_outputs(scan.output, {"rpg-formats.json": json_text(payload)})
    return 2 if payload["partial"] else 0


if __name__ == "__main__":
    sys.exit(scan_command(run))
