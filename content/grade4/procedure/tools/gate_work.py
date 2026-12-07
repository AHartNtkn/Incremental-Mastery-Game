"""The work of each skill's item, for the puzzle measurement M4 (note 116 §4), as numbers only.

    python3 tools/gate_work.py      (from content/grade4/procedure; the interfaces stage runs it after compiling)

M4 admits a puzzle only when it is more involved than the skill problems it contains: its worked solutions
take more commits than the item of every skill it performs. The puzzle task never sees a skill's problems
(procedure/tasks.md row 9), so this tool, run on the problem side, reads the compiled items and publishes
only each skill's number: the most commits any of its problems' worked solutions takes (a step with no
component, a value taken as it is, is no commit). Writes gate_work.json, {node: commits}.
"""
import json
import pathlib

PROC = pathlib.Path(__file__).resolve().parent.parent
ROOT = PROC.parents[2]


def main():
    rec = json.loads((ROOT / "interfaces/src/grade4/items.json").read_text())
    comps = rec["components"]
    work = {node: max(sum(st["rule"] in comps for st in p["steps"]) for p in it["problems"])
            for node, it in rec["items"].items()}
    (PROC / "gate_work.json").write_text(json.dumps(dict(sorted(work.items())), indent=1) + "\n")
    print(f"gate_work: {len(work)} skills with an item")


if __name__ == "__main__":
    main()
