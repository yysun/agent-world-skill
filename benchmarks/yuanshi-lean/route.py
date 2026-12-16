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
    return collect(reports)


def require_coverage(ids, audit):
    missing = [key for key in ids if not re.search(
        r"(?<![A-Za-z0-9_-])" + re.escape(key) + r"(?![A-Za-z0-9_-])", audit)]
    if missing:
        raise ValueError(f"Missing evidence IDs {missing}")


def route(reports, editor):
    """Only transfer flagged lines, whether raised before or during editing."""
    text, owners = collect(reports)
    new = [x for x in editor.splitlines() if x.strip().startswith("? ")]
    if new:
        text, owners = collect(reports + [("editor", "\n".join(new))])
    lines = {}
    for line in text.splitlines():
        key = line.strip().removeprefix("- ").strip("`").strip()
        if key.startswith(("?", "？")) and key != "? NONE":
            lines[re.split(r"[|｜]", key[1:])[0].strip()] = line
    flags = {}
    for item in editor.splitlines():
        item = item.strip().removeprefix("- ").strip("`")
        if not item.startswith("!"):
            continue
        tag, category, key = item.split()
        if tag != "!" or category not in {"F", "C", "M"} or key not in owners or key in flags:
            raise ValueError(item)
        flags[key] = category
    if not flags and editor.strip() != "NONE":
        raise ValueError("Missing flags or explicit NONE")
    return "\n".join(f"! {category} {key}\n{lines[key]}" for key, category in flags.items())+"\n", flags


def selected(root, revision=False):
    reports = [(str(n), (root / "roles" / f"{n}.md").read_text()) for n in range(1, 6)]
    screen = root / ("rescreening.md" if revision else "screening.md")
    return route(reports, screen.read_text())


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    revision = "revision" in sys.argv[2:]
    body, flags = selected(folder, revision)
    path = folder / ("reflags.md" if revision else "flags.md")
    if path.exists():
        assert path.read_text() == body
    else:
        path.write_text(body)
    print(flags)
