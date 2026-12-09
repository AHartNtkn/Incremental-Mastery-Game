"""Carry job 2's divided files over a recollection.

    python3 content/euclid-book1/procedure/job2/sync.py <git rev of the collected.json the files were divided from>

A divided file stays valid while its solution's text is unchanged, whatever ids job 1 gives it. For each file:
its solution is found in the current collected.json by its text; the file is renamed to the current ids, and
each `answers` naming a problem job 1 merged into another is pointed at the problem that now holds its
solutions. A file whose text was recut, or whose `answers` names a problem no longer collected, is removed
and listed, to be divided again. not_divided.json keeps only entries still collected with the same text.
"""
import json
import pathlib
import subprocess
import sys

here = pathlib.Path(__file__).resolve().parent
proc = here.parent
cur_path = proc / "domain/collect/collected.json"
rel = cur_path.relative_to(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=here, text=True).strip())
old = {p["id"]: p for p in json.loads(subprocess.check_output(["git", "show", f"{sys.argv[1]}:{rel}"], cwd=here))}
cur = json.loads(cur_path.read_text())
by_text = {}
for p in cur:
    for s in p["solutions"]:
        by_text.setdefault(s["text"], (p["id"], s["id"]))
cur_ids = {p["id"] for p in cur}


def old_text(pid, sid):
    return next((s["text"] for s in old.get(pid, {}).get("solutions", []) if s["id"] == sid), None)


# a problem no longer collected maps to the problem now holding most of its solutions' texts
merged = {}
for pid, p in old.items():
    if pid in cur_ids:
        continue
    homes = [by_text[s["text"]][0] for s in p["solutions"] if s["text"] in by_text]
    if homes:
        merged[pid] = max(set(homes), key=homes.count)

removed, moved = [], 0
missing_path = here / "missing.json"
missing = json.loads(missing_path.read_text()) if missing_path.exists() else {}
for f in sorted((proc / "divided").glob("*.json")):
    d = json.loads(f.read_text())
    t = old_text(d["problem"], d["solution"])
    home = by_text.get(t)
    if t is None or home is None:
        removed.append(f.stem)
        f.unlink()
        continue
    d["problem"], d["solution"] = home
    for s in d["steps"]:
        if "answers" in s:
            s["answers"] = merged.get(s["answers"], s["answers"])
            if s["answers"] not in cur_ids:
                missing.setdefault(".".join(home), []).append(f"{s['id']}: rested on {s.pop('answers')}, dropped by job 1")
    f.unlink()
    (proc / "divided" / f"{home[0]}.{home[1]}.json").write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
    moved += 1

missing_path.write_text(json.dumps(dict(sorted(missing.items())), indent=2, ensure_ascii=False) + "\n")
nd_path = here / "not_divided.json"
nd = json.loads(nd_path.read_text())
kept = {}
for k, why in nd.items():
    home = by_text.get(old_text(*k.split(".")))
    if home:
        kept[".".join(home)] = why
nd_path.write_text(json.dumps(dict(sorted(kept.items())), indent=2, ensure_ascii=False) + "\n")
print(f"{moved} carried over, {len(removed)} removed to divide again, {len(kept)} of {len(nd)} not_divided still collected unchanged")
print("merged problems:", len(merged))
for r in removed:
    print("  removed", r)
