"""Rebuild paired scores and production costs from the recorded receipts."""
import csv
import json
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from statistics import mean

base = Path(__file__).resolve().parent
from blind import runs, orders
from route import selected, require_coverage, from_folder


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


paths = [base.parent / "yuanshi-discovery", base.parent / "yuanshi-extraction", base]
costs = []
for run, folder in zip(runs, paths):
    if folder != base:
        verify(folder)
    assert (folder / "inputs.sha256").read_bytes() == (base / "inputs.sha256").read_bytes()
    records = load(folder / "roles.csv")
    rows = [row for row in records if row["group"] == "production"]
    at = next(i for i, r in enumerate(rows) if r["role"].endswith("synth"))
    assert len(rows) <= 16
    assert all((r["model"],r["effort"]) == ("gpt-6.3-astra","high") for r in rows)
    assert [int(r["images"]) for r in rows[:6]] == [0,1,1,1,1,1]
    assert max(r["end"] for r in rows[1:6]) < rows[at]["start"]
    costs += [usage(run, "production", rows), usage(run, "planner", rows[:1]),
              usage(run, "stories", rows[1:6])]
    if at > 6:
        costs.append(usage(run, "omissions", rows[6:at]))
    costs.append(usage(run, "editor", rows[at:at+1]))
    if len(rows)>at+1:
        costs.append(usage(run, "verification_and_repairs", rows[at+1:]))

judges = [r for r in records if r["group"] == "judge"]
assert len(judges) == len(orders) and all(int(r["images"]) == 5 for r in judges)
assert rows[-1]["end"] < min(r["start"] for r in judges)
save("usage.csv", costs + [usage("panel", "judging", judges)])

dimensions = ["fidelity", "comprehension", "engagement", "sequencing", "execution"]
scores, votes, summary = [], [], []
for i, order in enumerate(orders, 1):
    ballot = json.loads((base / "ballots" / f"{i}.json").read_text())
    totals = {}
    for key, label in zip("XYZ", order):
        matrix = ballot[key]["scores"]
        assert len(matrix) == 5
        for story, row in enumerate(matrix, 1):
            assert len(row) == 5 and all(type(x) is int and 1 <= x <= 5 for x in row)
            scores.append(dict(judge=i, position=key, run=label, story=story,
                               **dict(zip(dimensions, row)), total=4*sum(row)))
        totals[label] = mean(4*sum(row) for row in matrix)
    votes.append(dict(judge=i, order=" ".join(order), **{k:totals[k] for k in runs},
                      highest=" ".join(k for k in runs if totals[k]==max(totals.values()))))
for run in runs:
    for story in ["all", 1, 2, 3, 4, 5]:
        group = [r for r in scores if r["run"] == run and (story=="all" or r["story"]==story)]
        summary.append(dict(run=run,story=story,**{key:round(mean(r[key] for r in group),2)
                        for key in dimensions+["total"]}))
save("votes.csv", votes)
save("scores.csv", scores)
save("quality.csv", summary)

for r in rows[:7]:
    assert "shiqu-rules" in r["observed"], r["role"]
readorder = load(base / "reader-order.csv")
assert [x["role"] for x in readorder] == [x["role"] for x in rows[1:6]]
for row in readorder:
    assert row["brief"] <= row["captions"] <= row["painting_sheet"]
    assert row["painting_sheet"] < row["impression_write_call"] < row["source_notes"]
events = load(base / "handoffs.csv")
reports_seen = {e["text"] for e in events
                if e["role"] == "yr5synth" and e["event"] == "full text read"
                and rows[6]["start"] <= e["time"] <= rows[6]["end"]}
assert {f"{n}.md" for n in range(1,6)} <= reports_seen
for i, order in enumerate(orders, 1):
    seen = [e["text"].replace("extraction", "exhaustive").replace("corrected.md", "lean")
            .replace("draft.md", "lean") for e in events
            if e["role"] == f"yr5judge{i}" and e["event"] == "full text read"]
    assert tuple(dict.fromkeys(seen)) == order, (i, seen)


def validate_version(revision=False):
    handoff, flags = selected(base,revision)
    flagsfile = "reflags.md" if revision else "flags.md"
    assert handoff == (base / flagsfile).read_text()
    stamp, digest = (base / ("revision.txt" if revision else "freeze.txt")).read_text().split()
    candidate = "corrected.md" if revision else "draft.md"
    assert sha256((base / candidate).read_bytes()).hexdigest() == digest
    edit = rows[-2] if revision else rows[6]
    check = rows[-1] if revision else rows[7]
    assert edit["role"] == "yr5synth" and check["role"] == "yr5verify"
    assert edit["end"] <= stamp < check["start"]
    for file in [flagsfile, candidate]:
        assert any(e["role"] == "yr5verify" and e["text"] == file
                   and check["start"] <= e["time"] <= check["end"] for e in events), file
    verdict = (base / ("recheck.md" if revision else "audit.md")).read_text()
    require_coverage(flags, verdict)
    assert digest in verdict
    return candidate, verdict


candidate, verdict = validate_version()
if (base / "revision.txt").exists():
    candidate, verdict = validate_version(True)
assert "PASS" in verdict.splitlines()[0]
assert (base / "review.md").read_bytes() == (base / candidate).read_bytes()
print("Compared",len(scores),"story ratings across",len(judges),"blind ballots.")

# Reconcile the manually transcribed edit list with the published recommendations.
review = (base / "review.md").read_text()
assert len(review) <= 5500
edits = load(base / "edits.csv")
assert len(edits) == 5 and sum(int(e["original"]) for e in edits) == 104
for e in edits:
    original = int(e["original"])
    removed = e["removed"].split()
    groups = [g.split("+") for g in e["merge_groups"].split()]
    touched = [int(p) for p in removed + sum(groups, [])]
    assert len(touched) == len(set(touched))
    assert all(1 <= p <= original for p in touched)
    count = original - len(touched) + len(groups)
    assert count == int(e["updated"])
    assert f'《{e["story"]}》｜现有 {original} 幅 → 建议 {count} 幅' in review
print("Proposed panels", sum(int(e["updated"]) for e in edits))
print("Questions", len(from_folder(base)[1]), "flagged", selected(base)[1])
if (base / "checksums.txt").exists():
    verify(base)
