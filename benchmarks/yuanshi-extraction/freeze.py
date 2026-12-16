"""Freeze only a finished editor's text. Recheck receipt order when scoring."""
import csv
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import sys


def freeze(rows, source, destination):
    producers = [r for r in rows if r["group"] == "production"]
    if not producers or producers[-1]["role"] != "yr4synth" or not all(r["end"] for r in producers):
        raise ValueError("Missing completed editor or producer receipt")
    expected = {"yr4plan", "yr4synth", *("yr4" + x for x in "abcde")}
    if not expected <= {r["role"] for r in producers}:
        raise ValueError("Missing producer receipt")
    if not all(r["end"] <= producers[-1]["end"] for r in producers):
        raise ValueError("Producer still active at editor completion")
    data = source.read_bytes()
    if not data.strip():
        raise ValueError("Empty candidate")
    with destination.open("xb") as out:
        out.write(data)
    destination.chmod(0o444)
    return sha256(data).hexdigest()


if __name__ == "__main__":
    work = Path(sys.argv[1])
    base = Path(__file__).resolve().parent
    with (base / "roles.csv").open() as file:
        rows = list(csv.DictReader(file))
    revision = len(sys.argv) == 3 and sys.argv[2] == "revision"
    assert any(r["role"] == "yr4recover" for r in rows)
    digest = freeze(rows, work / ("corrected.md" if revision else "draft.md"),
                    work / ("revision.md" if revision else "frozen.md"))
    stamp = datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
    print(stamp, digest)
    (base / ("revision.txt" if revision else "freeze.txt")).write_text(f"{stamp} {digest}\n")
