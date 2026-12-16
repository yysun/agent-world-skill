"""Rebuild paired scores and production costs from the recorded receipts."""
import csv
import json
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from statistics import mean

base = Path(__file__).resolve().parent
previous = base.parent / "yuanshi"


def load(path):
    with path.open() as file:
        return list(csv.DictReader(file))


def save(name, rows):
    with (base / name).open("w") as file:
        writer = csv.DictWriter(file, rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def verify(directory):
    for line in (directory / "checksums.txt").read_text().splitlines():
        checksum, name = line.split("  ", 1)
        assert sha256((directory / name).read_bytes()).hexdigest() == checksum, name


def usage(label, stage, rows):
    start = min(row["start"] for row in rows)
    end = max(row["end"] for row in rows)
    def stamp(value):
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    wall = (stamp(end) - stamp(start)).total_seconds()
    data = dict(run=label, stage=stage, turns=len(rows), wall=wall,
                summed=round(sum(float(row["seconds"]) for row in rows), 3))
    for key in ("fresh", "cached", "output", "net", "total"):
        data[key] = sum(int(row[key]) for row in rows)
    assert data["net"] == data["fresh"] + data["output"]
    assert data["net"] + data["cached"] == data["total"]
    return data


def production(label, rows):
    assert len(rows) <= 16
    assert all((r["model"], r["effort"]) == ("gpt-6.3-astra", "high") for r in rows)
    assert [int(r["images"]) for r in rows[:8]] == [0, 1, 1, 1, 1, 1, 5, 5]
    assert rows[0]["role"].endswith("plan") and rows[6]["role"].endswith("synth")
    assert rows[7]["role"].endswith("verify")
    assert max(r["end"] for r in rows[1:6]) < rows[6]["start"]
    stages = [("production", rows), ("planner", rows[:1]), ("stories", rows[1:6]),
              ("editor", rows[6:7]), ("verification_and_repairs", rows[7:])]
    if len(rows) == 9:
        stages += [("void_check", rows[7:8]), ("final_check", rows[8:])]
    return [usage(label, stage, group) for stage, group in stages]


verify(previous)
old = [x for x in load(previous / "roles.csv") if x["group"] == "rerun"]
records = load(base / "roles.csv")
new = [x for x in records if x["group"] == "production"]
judges = [x for x in records if x["group"] == "judge"]
costs = production("previous", old) + production("refactored", new)
assert costs[0]["net"] == 113195 and costs[0]["wall"] == 280.063
assert len(judges) == 4 and all(int(x["images"]) == 5 for x in judges)
save("usage.csv", costs + [usage("paired", "judging", judges)])

dimensions = ["fidelity", "comprehension", "engagement", "sequencing", "execution"]
scores, votes, summary = [], [], []
for i, order in enumerate([("previous", "refactored"), ("refactored", "previous"),
                           ("refactored", "previous"), ("previous", "refactored")], 1):
    ballot = json.loads((base / "ballots" / f"{i}.json").read_text())
    totals = {}
    for key, label in zip("XY", order):
        matrix = ballot[key]["scores"]
        assert len(matrix) == 5
        for s, row in enumerate(matrix, 1):
            assert len(row) == 5 and all(type(x) is int and 1 <= x <= 5 for x in row)
            scores.append(dict(judge=i, position=key, run=label, story=s,
                               **dict(zip(dimensions, row)), total=4 * sum(row)))
        totals[label] = mean(4 * sum(row) for row in matrix)
    winner = "tie" if totals["previous"] == totals["refactored"] else max(totals, key=totals.get)
    votes.append(dict(judge=i, first=order[0], **totals, higher=winner))

for run in ("previous", "refactored"):
    for s in ["all", 1, 2, 3, 4, 5]:
        rows = [r for r in scores if r["run"] == run and (s == "all" or r["story"] == s)]
        averages = {key: round(mean(r[key] for r in rows), 2) for key in dimensions + ["total"]}
        summary.append(dict(run=run, story=s, **averages))
save("scores.csv", scores)
save("votes.csv", votes)
save("quality.csv", summary)

edits = load(base / "edits.csv")
assert len(edits) == 5
for entry, old_entry in zip(edits, load(previous / "edits.csv")):
    assert (entry["story"], entry["original"], entry["previous"]) == (
        old_entry["story"], old_entry["original"], old_entry["draft"])
    original = set(range(1, int(entry["original"]) + 1))
    merges = [tuple(map(int, pair.split(">"))) for pair in entry["merged_into"].split()]
    removed = list(map(int, entry["removed"].split())) + [i for i, _ in merges]
    assert len(removed) == len(set(removed)) and set(removed) <= original
    kept = original - set(removed)
    assert all(j in kept for _, j in merges)
    assert len(kept) == int(entry["refactored"])
    assert f'《{entry["story"]}》｜{entry["original"]} 幅，建议 {len(kept)} 幅' in (base / "review.md").read_text()
assert (base / "inputs.sha256").read_bytes() == (previous / "inputs.sha256").read_bytes()

# Only the completed editor version can be delivered or scored.
assert (base / "draft.md").read_bytes() == (base / "review.md").read_bytes()
digest = sha256((base / "review.md").read_bytes()).hexdigest()
recheck = (base / "recheck.md").read_text()
assert "PASS" in recheck and digest in recheck
events = load(base / "handoffs.csv")
for role, expected in {
    "yr2verify": ["early.md", "draft.md"],
    "yr2judge1": ["previous", "draft.md"],
    "yr2judge2": ["draft.md", "previous"],
    "yr2judge3": ["draft.md", "previous"],
    "yr2judge4": ["previous", "draft.md"],
}.items():
    reads = [r for r in events if r["role"] == role and r["event"] == "full text read"]
    assert [r["text"] for r in reads] == expected, (role, reads)
    assert all(r["time"] > new[6]["end"] for r in reads if r["text"] == "draft.md")
assert new[8]["role"] == "yr2verify" and new[8]["turn"] == "2" and new[8]["images"] == "5"
order = load(base / "reader-order.csv")
assert [row["role"] for row in order] == [row["role"] for row in new[1:6]]
for row in order:
    assert row["brief"] <= row["captions"] <= row["painting_sheet"]
    assert row["painting_sheet"] < row["impression_write_call"] < row["source_notes"]
if (base / "checksums.txt").exists():
    verify(base)
