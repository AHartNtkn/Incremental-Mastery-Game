"""The commits of every problem the game poses, for Book I's kit.

    python3 tools/instances.py            (from content/euclid-book1/procedure; writes instance_commits.json)

Every skill's problems (solved/, the problems stage, tools/problems.py) are posed by the item compiler at
load; the kit reads each commit's listed responses, the template's number of distinct responses and the
right one ([problem][trace][step path] -> {listed, size, right}) for the record's selected templates, by the
record's own function (tools/record.py commits_of), under the item compiler's problem ids <family>@<seed>.
A family the record refuses (rule 7(d)) gets none. The file is {"lists": [...], "commits": {...}}: each
distinct listed-responses list once, a commit's `listed` its index there.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
import record as RC     # noqa: E402

COMMITS = PROC / "instance_commits.json"


def main():
    rec = json.loads((PROC / "translation.json").read_text())
    fams, anchor_fams = RC.families()
    keep = {f for f, r in rec["families"].items() if not r.get("refused")}
    probs = [q for q in RC.T.posed() if q["family"] in keep]
    occ = RC.T.contexts(probs, {**fams, **anchor_fams})
    types = {r: t for r, t in rec["types"].items() if t.get("template")}
    missing = sorted(r for r in occ if r not in types)
    if missing:
        raise SystemExit(f"instances: the record selects no template for {', '.join(missing)}, which a posed problem's worked solution uses")
    commits = RC.commits_of(occ, types) if occ else {}
    # each distinct listed-responses list stored once ("lists"), a commit naming its list by index: the same
    # palette of cards is listed at most cite commits, so writing it at each made the file 85 MB
    lists, at = [], {}
    for k in sorted(commits):
        for tr in commits[k].values():
            for c in tr.values():
                key = json.dumps(c["listed"], ensure_ascii=False)
                if key not in at:
                    at[key] = len(lists)
                    lists.append(c["listed"])
                c["listed"] = at[key]
    COMMITS.write_text('{"lists": [\n' + ",\n".join(json.dumps(x, separators=(",", ":"), ensure_ascii=False) for x in lists)
                       + '\n],\n"commits": {\n' + ",\n".join(f"{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, separators=(',', ':'), ensure_ascii=False)}"
                                                             for k, v in sorted(commits.items())) + "\n}}\n")
    print(f"instances: {len(probs)} posed problems, {sum(len(s) for q in commits.values() for s in q.values())} commits")


if __name__ == "__main__":
    main()
