"""Present each of the six anonymous orders exactly once."""
from itertools import permutations
from pathlib import Path
import sys

base = Path(__file__).resolve().parent
runs = ["discovery", "exhaustive", "lean"]
orders = list(permutations(runs))


def copy_exact(source, target):
    data = source.read_bytes()
    if target.exists():
        assert target.read_bytes() == data, target
    else:
        target.write_bytes(data)


if __name__ == "__main__":
    work = Path(sys.argv[1])
    sources = {"discovery": base.parent / "yuanshi-discovery",
               "exhaustive": base.parent / "yuanshi-extraction", "lean": base}
    for i, order in enumerate(orders, 1):
        folder = work / f"j{i}"
        folder.mkdir(exist_ok=True)
        for key, run in zip("XYZ", order):
            copy_exact(sources[run] / "review.md", folder / f"{key}.md")
        if (folder / "ballot.json").exists():
            copy_exact(folder / "ballot.json", base / "ballots" / f"{i}.json")
    print(len(list((base / "ballots").glob("*.json"))), "ballots collected")
