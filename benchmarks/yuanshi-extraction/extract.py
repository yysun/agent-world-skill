"""Check the single-file skill's handoff contract without rewriting its questions."""
from pathlib import Path
import re
import sys


def collect(reports):
    seen = {}
    sections = []
    for owner, text in reports:
        selected = []
        none = False
        for raw in text.splitlines():
            line = raw.strip().removeprefix("- ").strip("`").strip()
            if not line.startswith(("?", "？")):
                continue
            fields = [p.strip() for p in re.split(r"[|｜]", line[1:])]
            if fields == ["NONE"]:
                none = True
                continue
            if len(fields) != 5 or not all(fields):
                raise ValueError(f"{owner} incomplete test {line}")
            key = fields[0]
            if key in seen:
                raise ValueError(f"{owner} repeated ID {key}")
            seen[key] = owner
            selected.append(raw)
        if bool(selected) == none:
            raise ValueError(f"{owner} missing tests or conflicting NONE")
        sections.append(f"## {owner}\n\n" + "\n".join(selected or ["? NONE"]))
    return "\n\n".join(sections) + "\n", seen


def from_folder(root):
    reports = [(str(n), (root / "roles" / f"{n}.md").read_text()) for n in range(1, 6)]
    recovered = root / "recovered.md"
    if recovered.exists():
        reports.append(("Recovery", recovered.read_text()))
    return collect(reports)


def require_coverage(ids, audit):
    missing = [key for key in ids if not re.search(
        r"(?<![A-Za-z0-9_-])" + re.escape(key) + r"(?![A-Za-z0-9_-])", audit)]
    if missing:
        raise ValueError(f"Missing evidence IDs {missing}")


if __name__ == "__main__":
    root = Path(sys.argv[1])
    text, ids = from_folder(root)
    path = root / "concerns.md"
    if path.exists():
        if path.read_text() != text:
            raise ValueError("Handoff differs from source reports")
    else:
        path.write_text(text)
    print(len(ids), "concerns from five reports")
    for verdict in sys.argv[2:]:
        require_coverage(ids, Path(verdict).read_text())
