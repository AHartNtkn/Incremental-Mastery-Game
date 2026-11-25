"""Standard task durations from the worked solution (note 44 resolution).

Subject-free. For each task (a lesson under the note 42 profile, or a review)
this expands the published protocol into its possible executions, counts a
feature vector on each, and publishes three numbers at a declared cost box:

  L  = σ- · min over payable executions of a-·x   (shortest payable time)
  τ  = U = σ+ · max over payable executions of a+·x   (the harvest award)
  H  = σ+ · max over every charged execution of a+·x  (day-budget certificate)

τ = U minimizes the worst spread of pay per real minute on every menu at
once, with value max U/L (note 44 Q1). The scheduler charges H against the
day's budget on every attempt, including failed lessons that earn nothing
(Q3). The award is fixed per task and never depends on the player's record
(Q4).

Features (note 44, "What the builder computes", item 2):
  commit         one per trace step the player commits, base steps included
  extra_options  at each decision, its number of options minus one
  sentences      sentence presentations to read (declared per screen)

A step's units are not counted again: they identify its kind, not extra work.
A call step counts once in compact form or as its expansion's steps in
expanded form; both forms are possible executions unless the item fixes one.

Input: content/<subject>/procedure/durations.json
  {"box":   {"commit": [a-, a+], "extra_options": [a-, a+], "sentences": [a-, a+]},  # minutes
   "speed": [σ-, σ+],
   "tasks": {"<task id>": {"kind": "lesson" | "review",
                           "items": ["<bank problem id>", ...],   # the pool the task draws from
                           "form": "compact" | "expanded" | "either",   # default "either"
                           "example_sentences": n, "item_sentences": n, "feedback_sentences": n}}}
The box and speed are declared conventions (note 44 §"What the builder
computes" item 3); this tool supplies no default numbers.

Lesson protocol (note 42 Q2): worked example, one practice item with
feedback, two scored items, a third only if the two disagree; pass or fail
by majority. Payable = passing executions; charged = all. Every lesson has a
passing execution of length example + practice + 3 items, so H = U.
Review protocol: one whole item (the engine's current review); payable =
charged = every completed execution.

Usage: python3 procedure/durations.py content/<subject>   (prints JSON)
"""
import json, pathlib, sys

FEATURES = ("commit", "extra_options", "sentences")


def flattenings(steps):
    """Feature vectors of every compact/expanded flattening of a trace."""
    outs = [(0, 0)]
    for st in steps:
        here = [(1, max(len(st.get("options", [])) - 1, 0) if st.get("kind") == "decision" else 0)]
        if st.get("kind") == "call" and st.get("expansion"):
            here += flattenings(st["expansion"])
        outs = [(a + c, b + d) for a, b in outs for c, d in here]
    return outs


def item_vectors(trace_steps, form, sentences):
    fl = flattenings(trace_steps)
    if form == "compact":
        fl = [fl[0]]
    elif form == "expanded":
        fl = [fl[-1]]
    return [{"commit": c, "extra_options": o, "sentences": sentences} for c, o in fl]


def cost(x, a):
    return sum(a[f] * x.get(f, 0) for f in FEATURES)


def task_durations(task, bank, box, speed):
    lo = {f: box[f][0] for f in FEATURES}
    hi = {f: box[f][1] for f in FEATURES}
    form = task.get("form", "either")
    vecs = []
    for pid in task["items"]:
        for tr in bank[pid]["traces"]:
            vecs += item_vectors(tr["steps"], form, task.get("item_sentences", 0))
    if not vecs:
        raise ValueError("task has no items")
    item_min = min(cost(v, lo) for v in vecs)
    item_max = max(cost(v, hi) for v in vecs)
    if task["kind"] == "review":
        L, U, H = item_min, item_max, item_max
    elif task["kind"] == "lesson":
        ex = task.get("example_sentences", 0)
        fb = task.get("feedback_sentences", 0)
        fixed_lo = lo["sentences"] * (ex + fb)
        fixed_hi = hi["sentences"] * (ex + fb)
        # shortest pass: practice + 2 agreeing scored items; longest: practice + 3
        L = fixed_lo + 3 * item_min
        U = fixed_hi + 4 * item_max
        H = U  # the longest failing execution also takes practice + 3 items
    else:
        raise ValueError(f"unknown task kind {task['kind']!r}")
    L, U, H = speed[0] * L, speed[1] * U, speed[1] * H
    if not 0 < L <= U:
        raise ValueError("payable times must be positive and finite (note 44: 0 < L <= U)")
    return {"L": L, "tau": U, "H": H, "spread": U / L}


def run(subject):
    proc = pathlib.Path(subject) / "procedure"
    decl = json.loads((proc / "durations.json").read_text())
    for f in FEATURES:
        if f not in decl["box"]:
            raise ValueError(f"durations.json: the box declares no cost range for feature {f!r}")
    bank = {}
    for p in (proc / "bank").glob("*.json"):
        q = json.loads(p.read_text())
        bank[q["id"]] = q
    out = {tid: task_durations(t, bank, decl["box"], decl["speed"]) for tid, t in decl["tasks"].items()}
    out["_menu_spread_all_tasks"] = max(v["spread"] for v in out.values())
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    print(json.dumps(run(sys.argv[1]), indent=1))
