"""Extract candidate references and retain their physical source coordinates."""

import sys

sys.dont_write_bytecode = True
from _references import extract
from _scanning import SourceScan, json_text, scan_command, scan_parser, write_outputs


def run():
    args = scan_parser(__doc__).parse_args()
    scan = SourceScan(args)
    sources = []
    rows = []
    for entry, lines in scan.sources():
        path = entry["path"]
        sources.append({"path": path, "language": entry["language"], "sha256": entry["sha256"],
                        "encoding": entry["encoding"]})
        if lines is not None:
            rows.extend({"path": path, **row} for row in extract(entry["language"], lines))
    rows.sort(key=lambda row: (row["path"], row["line"], row["type"], row["value"]))
    payload = scan.report(sources=sorted(sources, key=lambda item: item["path"]), references=rows)
    write_outputs(scan.output, {"references.json": json_text(payload)})
    return 2 if payload["partial"] else 0


if __name__ == "__main__":
    sys.exit(scan_command(run))
