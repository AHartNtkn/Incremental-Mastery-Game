"""The work of each skill's problems, for the puzzle measurement M4 (note 116 §4), as numbers only.

    python3 tools/gate_work.py      (from content/grade4/procedure; the problems stage's sets must be built first)

M4 admits a puzzle only when it is more involved than the skill problems it contains: its worked solutions
take more drags than the problems of every skill it performs. The puzzle task never sees a skill's problems
(procedure/tasks.md), so this tool, run on the problem side, reads each skill's solved set and publishes only
each skill's number: the most drags any of its problems' worked solutions takes. Every step of a worked
solution is one drag on the skill's component (note 169, "One step is one drag"), so a problem's drags are its
first worked solution's steps. Writes gate_work.json, {skill id: drags}, for the skills that have problems.
"""
import json
import pathlib

PROC = pathlib.Path(__file__).resolve().parent.parent


def main():
    work = {}
    for f in sorted((PROC / "solved").glob("*.json")):
        d = json.loads(f.read_text())
        work[d["node"]] = max(len(s["traces"][0]["steps"]) for s in d["seeds"])
    (PROC / "gate_work.json").write_text(json.dumps(dict(sorted(work.items())), indent=1, ensure_ascii=False) + "\n")
    print(f"gate_work: {len(work)} skills with problems")


if __name__ == "__main__":
    main()
