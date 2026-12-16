"""Rebuild paired scores and production costs from the recorded receipts."""
import csv
import json
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from statistics import mean

base = Path(__file__).resolve().parent
previous = base.parent / "yuanshi-discovery"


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
    at = 7 if label == "updated" else 6
    assert [int(r["images"]) for r in rows[:6]] == [0, 1, 1, 1, 1, 1]
    assert rows[0]["role"].endswith("plan") and rows[at]["role"].endswith("synth")
    assert rows[at+1]["role"].endswith("verify")
    assert rows[at]["images"] == rows[at+1]["images"] == "5"
    assert max(r["end"] for r in rows[1:6]) < rows[6]["start"]
    stages = [("production", rows), ("planner", rows[:1]), ("stories", rows[1:6])]
    if at == 7:
        assert rows[6]["role"].endswith("recover") and rows[6]["end"] < rows[7]["start"]
        stages.append(("check_omissions", rows[6:7]))
    stages += [("editor", rows[at:at+1]), ("through_editing", rows[:at+1]),
               ("verification_and_repairs", rows[at+1:])]
    return [usage(label, stage, group) for stage, group in stages]


verify(previous)
old = [x for x in load(previous / "roles.csv") if x["group"] == "production"]
records = load(base / "roles.csv")
new = [x for x in records if x["group"] == "production"]
judges = [x for x in records if x["group"] == "judge"]
costs = production("previous", old) + production("updated", new)
assert costs[0]["net"] == 134533 and costs[0]["wall"] == 332.092
assert len(judges) == 4 and all(int(x["images"]) == 5 for x in judges)
save("usage.csv", costs + [usage("paired", "judging", judges)])

dimensions = ["fidelity", "comprehension", "engagement", "sequencing", "execution"]
scores, votes, summary = [], [], []
for i, order in enumerate([("previous", "updated"), ("updated", "previous"),
                           ("updated", "previous"), ("previous", "updated")], 1):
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
    winner = "tie" if totals["previous"] == totals["updated"] else max(totals, key=totals.get)
    votes.append(dict(judge=i, first=order[0], **totals, higher=winner))

for run in ("previous", "updated"):
    for s in ["all", 1, 2, 3, 4, 5]:
        rows = [r for r in scores if r["run"] == run and (s == "all" or r["story"] == s)]
        averages = {key: round(mean(r[key] for r in rows), 2) for key in dimensions + ["total"]}
        summary.append(dict(run=run, story=s, **averages))
save("scores.csv", scores)
save("votes.csv", votes)
save("quality.csv", summary)


assert (base / "inputs.sha256").read_bytes() == (previous / "inputs.sha256").read_bytes()
from extract import from_folder, require_coverage

handoff, ids = from_folder(base)
assert handoff == (base / "concerns.md").read_text()
for file in ["decisions.md", "audit.md", "recheck.md"]:
    require_coverage(ids, (base / file).read_text())
order = load(base / "reader-order.csv")
assert [row["role"] for row in order] == [row["role"] for row in new[1:6]]
for row in order:
    assert row["brief"] <= row["captions"] <= row["painting_sheet"]
    assert row["painting_sheet"] < row["impression_write_call"] < row["source_notes"]
events = load(base / "handoffs.csv")
for role in ("yr4synth", "yr4verify"):
    assert any(r["text"] == "concerns.md" and r["role"] == role for r in events)
assert new[-1]["end"] < min(row["start"] for row in judges)


def check_freeze(stamp_file, candidate, audit, editor, verifier):
    stamp, digest = (base / stamp_file).read_text().split()
    assert editor["end"] <= stamp < verifier["start"]
    assert sha256((base / candidate).read_bytes()).hexdigest() == digest
    verdict = (base / audit).read_text()
    assert digest in verdict
    assert any(e["role"] == verifier["role"] and e["text"] == candidate
               and e["time"] >= stamp for e in events)


check_freeze("freeze.txt", "draft.md", "audit.md", new[7], new[8])
final = "draft.md"
verdict = "audit.md"
if (base / "revision.txt").exists():
    final, verdict = "corrected.md", "recheck.md"
    assert new[-2]["role"] == "yr4synth" and new[-1]["role"] == "yr4verify"
    check_freeze("revision.txt", final, verdict, new[-2], new[-1])
assert [i for i,(a,b) in enumerate(zip((base/"draft.md").read_bytes().splitlines(),
        (base/final).read_bytes().splitlines()),1) if a!=b] == [53]
assert len((base/"draft.md").read_bytes().splitlines()) == len((base/final).read_bytes().splitlines())
assert (base / "review.md").read_bytes() == (base / final).read_bytes()
assert "PASS" in (base / verdict).read_text().splitlines()[0]
for index in range(1, 5):
    seen = [e["text"] for e in events if e["role"] == f"yr4judge{index}"
            and e["text"] in ("previous", final)]
    expected = ["previous", final] if index in (1, 4) else [final, "previous"]
    assert list(dict.fromkeys(seen)) == expected, seen
if (base / "checksums.txt").exists():
    verify(base)

edits = load(base / "edits.csv")
assert len(edits) == 5
for record, prior in zip(edits, load(previous / "edits.csv")):
    assert record["story"] == prior["story"]
    assert record["original"] == prior["original"]
    assert record["previous"] == prior["updated"]
    groups = [list(map(int, x.split("+"))) for x in record["merge_groups"].split()]
    touched = list(map(int, record["removed"].split())) + sum(groups, [])
    assert len(touched) == len(set(touched))
    assert all(1 <= i <= int(record["original"]) for i in touched)
    result = int(record["original"]) - len(touched) + len(groups)
    assert result == int(record["updated"])
    assert f'《{record["story"]}》｜原{record["original"]}幅，建议{result}幅' in (base / final).read_text()
