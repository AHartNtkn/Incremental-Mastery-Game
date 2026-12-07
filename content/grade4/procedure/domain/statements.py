"""The sampled problems as the skill side reads them (procedure/tasks.md, row 1's output).

    python3 content/grade4/procedure/domain/statements.py     (the sample stage)

Reads the item table (items.csv, written once from the publishers' tables, with each item's standard,
type, key and difficulty), each in-scope item's family and released numbers (mapping.py) and the items
transcribed by hand where the release does not show their numbers (transcribed.json). Writes
statements.json: per sampled problem its id, family, givens and in-scope weight, and nothing else. A
source's name, chapter, standard, tags and answer format decide nothing (P, "Sources are evidence,
nothing more"), so the skill side never reads them: it reads this file. Nothing in it tells them either:
a problem's id is its family and a digest of its givens, not the item's source, year or number; the item
parts that pose the same problem are one problem with their weights summed; whether the numbers were
released or transcribed stays here; and the file is in the order of the ids.
"""
import csv
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from mapping import MAP  # noqa: E402

TRANSCRIBED = json.loads((HERE / "transcribed.json").read_text())


def main():
    weight = {}
    with open(HERE / "items.csv", newline="") as f:
        for row in csv.DictReader(f):
            if row["in_scope"] == "yes":
                key = f"{row['source']}-{row['year']}-{row['item']}{row['part']}"
                weight[key] = (row["family"], float(row["weight"] or 0))
    out = {}
    for key, (fid, givens) in MAP.items():
        if key not in weight:
            sys.exit(f"{key}: mapped but not an in-scope item of items.csv")
        if weight[key][0] != fid:
            sys.exit(f"{key}: items.csv names family {weight[key][0]}, mapping.py {fid}")
        if givens is None:
            if key not in TRANSCRIBED:
                sys.exit(f"{key}: the release does not show its numbers; transcribe them from the source in transcribed.json")
            givens = TRANSCRIBED[key]["givens"]
        pid = f"{fid}.{hashlib.sha256(json.dumps(givens, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:8]}"
        if pid in out:
            if out[pid]["givens"] != givens:
                sys.exit(f"{key}: two problems share the id {pid}")
            out[pid]["weight"] += weight[key][1]
        else:
            out[pid] = {"id": pid, "family": fid, "givens": givens, "weight": weight[key][1]}
    missing = sorted(set(weight) - set(MAP))
    if missing:
        sys.exit(f"in-scope items with no family in mapping.py: {missing}")
    (HERE / "statements.json").write_text(json.dumps([out[k] for k in sorted(out)], indent=1, ensure_ascii=False) + "\n")
    print(f"{len(MAP)} item parts, {len(out)} sampled problems")


if __name__ == "__main__":
    main()
