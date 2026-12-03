"""Standard task durations from the compiled items (note 44 resolution; note 67 §4).

Subject-free. Note 44 publishes three numbers per task at a declared cost box:

  L  = σ- · the shortest payable execution at a-   (shortest payable time)
  τ  = U = σ+ · the careful correct run at a+       (the harvest award)
  H  = U plus the walk a miss adds                  (day-budget charge)

Note 44 set U at the longest payable execution; with no cap on moves there
is none, and U is the careful correct run (decision 2026-12-01 "Lessons are
priced at a careful correct run, not the worst case"). The scheduler charges
H on every attempt, failed lessons included (Q3). The award is fixed per
task, never by the player's record (Q4).

This file has two parts, one per rule:

1. The `durations` stage (run from content/<subject>/procedure):
       python3 ../../../procedure/durations.py ../../<subject>
   reads the compiled items (interfaces/src/<subject>/items.json, schema
   compiled-items/1, written by the interfaces stage) and the declared box
   (procedure/durations.json), counts note 44's features on what each item
   displays and accepts, and writes procedure/durations.out.json: per item,
   unscaled minutes of its shortest and typical runs in each mode the game
   runs it in, and its par (below).
2. `node_minutes(pool, table)`: the lesson and review protocols of note 42
   composed over a node's item pool. Called by procedure/dag.py, which knows
   the pools (a node's gate items, note 67 C10).

Features (note 44 item 2; note 67 §4), all counted, none declared:
  commit:<mode>      one per commit, by the mode the translation record gives
                     its step type (a box key commit:<mode>:<template> takes
                     precedence for that template)
  extra_options      at a decision, its number of options minus one
  sentences          lines displayed: the item's prompt_sentences, and each
                     non-empty goal and direction line of the guided walk
  done               one per Done (Next, Close) a run ends with

No mode refuses a wrong move, and nothing caps kept moves or undo (decision
2026-12-01 "Items are playgrounds, not replays of one stored method"), so a
run has no longest time. Each item is priced, in each mode the game runs it
in (game/src/ui/Card.tsx), at two runs:
  shortest  the fastest correct run (every feature at its fast cost, the
            cheapest method): `walk` the guided walk of the script (the
            worked example; "Show me how" after a miss), `lesson` one
            practice instance, `test` a scored item, and `test_any` the
            shortest submission (Done before any commit);
  typical   the careful correct run the game plans by (every feature at its
            slow cost, the cheapest method; decision 2026-12-01 "Lessons are
            priced at a careful correct run, not the worst case").
An item is refused when a method can never complete (a cycle in its deps and
after), or when its script does not name its steps (script[].key).

durations.json, the chosen inputs (note 44 item 3; this tool supplies no
default numbers):
  {"box": {"<feature>": [a-, a+], ...}, "speed": [σ-, σ+]}   # minutes
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


class DurationsError(Exception):
    pass


def _lines(text):
    return sum(1 for ln in str(text or "").splitlines() if ln.strip())


def _commit_key(step, box):
    t = f"commit:{step.get('mode')}:{step.get('template')}"
    if t in box:
        return t
    k = f"commit:{step.get('mode')}"
    if k not in box:
        raise DurationsError(f"durations.json: the box declares no cost range for {k!r} (note 44 item 3)")
    return k


def _step_cost(step, box, end):
    c = box[_commit_key(step, box)][end]
    if step.get("kind") == "decision":
        opts = step.get("options") or 0
        opts = len(opts) if isinstance(opts, list) else int(opts)
        if opts > 1:
            if "extra_options" not in box:
                raise DurationsError("durations.json: the box declares no cost range for 'extra_options'")
            c += box["extra_options"][end] * (opts - 1)
    return c


def _methods(iid, it):
    """Each method as (its sigs, its own dependencies: deps and after, per method as compile.ts keeps them)."""
    out = []
    for m in it["methods"]:
        sigs = [st["sig"] for st in m["steps"]]
        dep = {st["sig"]: frozenset(st.get("deps") or []) | frozenset(st.get("after") or []) for st in m["steps"]}
        left, done = set(sigs), set()
        while left:                                          # D5: a method the engine can never complete
            ready = {x for x in left if dep[x] <= done}
            if not ready:
                raise DurationsError(f"{iid}: method {m.get('method')} can never complete: its steps {sorted(left)[:4]} "
                                     f"wait on each other (a cycle in deps and after), so the item has no payable "
                                     f"execution (note 44: P_i nonempty)")
            done |= ready; left -= ready
        out.append((frozenset(sigs), dep))
    return out


def _enabled(ms, done):
    """compile.ts `enabled`: steps of a method still alive (it holds every done step), not done, its own
    dependencies done."""
    out = set()
    for sigs, dep in ms:
        if done <= sigs:
            out |= {x for x in sigs - done if dep[x] <= done}
    return out


def item_row(iid, it, box):
    """Unscaled minutes for one compiled item: its `shortest` run in each mode the game runs it in (walk,
    lesson, test, test_any), its `typical` run in each, and its `par` (see the module docstring)."""
    for f in ("sentences", "done"):
        if f not in box:
            raise DurationsError(f"durations.json: the box declares no cost range for {f!r}")
    if not it.get("methods") or not all(m.get("steps") for m in it["methods"]):
        raise DurationsError(f"{iid}: no compiled method with steps")
    ms = _methods(iid, it)
    sl, sh = box["sentences"]
    dl, dh = box["done"]
    steps = {st["sig"]: st for m in it["methods"] for st in m["steps"]}
    clo = {x: _step_cost(st, box, 0) for x, st in steps.items()}
    chi = {x: _step_cost(st, box, 1) for x, st in steps.items()}
    prompt = it.get("prompt_sentences", 0)
    fast = min(sum(clo[x] for x in sigs) for sigs, _ in ms)
    slow = min(sum(chi[x] for x in sigs) for sigs, _ in ms)

    # the guided walk of the script: its directed commits, with the guide's goal and direction lines
    script = it.get("script") or []
    walk_fast = walk_slow = 0.0
    if script:
        key = {st.get("key"): st["sig"] for st in steps.values() if st.get("key") is not None}
        if not all(x.get("key") in key for x in script):
            raise DurationsError(f"{iid}: the script does not name its steps (script[].key), so the guided walk's moves "
                                 f"cannot be priced (review 2 of durations, D3)")
        done = frozenset()
        for j, x in enumerate(script):
            d = key[x["key"]]
            if d not in _enabled(ms, done):
                raise DurationsError(f"{iid}: script step {j} ({d}) is not offered where the walk reaches it")
            done |= {d}
        lines = prompt + sum(_lines(x.get("goal")) + _lines(x.get("direction")) for x in script)
        walk_fast = sum(clo[key[x["key"]]] for x in script) + dl + sl * lines
        walk_slow = sum(chi[key[x["key"]]] for x in script) + dh + sh * lines
    shortest = {"walk": walk_fast, "lesson": fast + dl + sl * prompt, "test": fast + dl + sl * prompt,
                "test_any": dl + sl * prompt}
    typical = {"walk": walk_slow, "lesson": slow + dh + sh * prompt, "test": slow + dh + sh * prompt}
    # one commit of each unit's step at both ends, and the prompt's lines (item_par; the game's per-unit pace)
    per_unit = {}
    for x, st in steps.items():
        lo_hi = per_unit.setdefault(st.get("rule") or x.split("(")[0], [0.0, 0.0])   # the step's unit
        lo_hi[0], lo_hi[1] = max(lo_hi[0], clo[x]), max(lo_hi[1], chi[x])
    par = {"commit": per_unit, "read": [sl * prompt, sh * prompt]}
    return {"shortest": shortest, "typical": typical, "par": par}


def item_par(row, tab):
    """A scored item's par in minutes (decision 2026-12-01 "Lessons and reviews are graded by time against
    par"; game/src/core/pace.ts), at the box's fast end (σ-, a-) and slow end (σ+, a+): `commit`, one commit
    of each unit's step, by the step's own mode, template and options; `read`, the prompt's lines, which the
    game adds to the first commit's unit; and the whole shortest correct run, `fast` and `careful` (the
    careful run the game plans by)."""
    s_lo, s_hi = tab["speed"]
    p = row["par"]
    return {"fast": s_lo * row["shortest"]["test"], "careful": s_hi * row["typical"]["test"],
            "read": [s_lo * p["read"][0], s_hi * p["read"][1]],
            "commit": {u: [s_lo * lo, s_hi * hi] for u, (lo, hi) in sorted(p["commit"].items())}}


def table(items_record, decl):
    box, speed = decl.get("box") or {}, decl.get("speed")
    if not (isinstance(speed, list) and len(speed) == 2 and 0 < speed[0] <= speed[1]):
        raise DurationsError("durations.json: speed must be [σ-, σ+] with 0 < σ- <= σ+ (note 44 item 3)")
    for f, ab in box.items():
        if not (isinstance(ab, list) and len(ab) == 2 and 0 <= ab[0] <= ab[1]):
            raise DurationsError(f"durations.json: box[{f!r}] must be [a-, a+] with 0 <= a- <= a+")
    rows, errs = {}, []
    for iid, it in sorted(items_record["items"].items()):
        try:
            rows[iid] = item_row(iid, it, box)
        except DurationsError as e:
            errs.append(str(e) if str(e).startswith(iid + ":") else f"{iid}: {e}")
    if errs:
        raise DurationsError("; ".join(errs))
    return {"schema": "item-minutes/1", "box": box, "speed": speed, "items": rows}


def node_minutes(pool, tab):
    """Lesson and review minutes for a node whose items are `pool` (note 42 Q2-Q3; note 44), as the game runs
    them (game/src/ui/Card.tsx): a lesson is the worked example's guided walk, one practice instance (a wrong
    one is followed by its correction walk and a fresh instance, up to LESSON_WRONG_ANSWERS; theory/127; the
    typical run answers the first right), two scored items and a third on disagreement, and on a miss "Show me how", a guided walk of the scored item; a review
    is one scored item, and on a miss the same walk. The game charges a review its cap times this (game README
    choice 12)."""
    rows = [tab["items"][i] for i in pool if i in tab["items"]]
    if not pool or len(rows) != len(pool):
        return None
    s_lo, s_hi = tab["speed"]
    lo = lambda k: min(r["shortest"][k] for r in rows)
    L = s_lo * (lo("walk") + lo("lesson") + 2 * lo("test"))
    # planned at the typical run (item_row "typical"), the most typical of the pool's items being its largest:
    # a careful learner's correct lesson, and a missed one adds the walk (decision 2026-12-01 "Lessons are
    # priced at a careful correct run, not the worst case")
    typ = lambda k: max(r["typical"][k] for r in rows)
    U = s_hi * (typ("walk") + typ("lesson") + 2 * typ("test"))
    H = U + s_hi * typ("walk")
    rL = s_lo * lo("test_any")
    rU = s_hi * (typ("test") + typ("walk"))                           # a review, and its walk on a miss
    for a, b in ((L, U), (rL, rU)):
        if not 0 < a <= b < float("inf"):
            raise DurationsError(f"payable times must be positive and finite (note 44: 0 < L <= U); pool {pool[:3]}")
    return {"lesson": {"L": L, "tau": U, "H": H}, "review": {"L": rL, "tau": rU, "H": rU}}


def run(subject, items_path=None):
    subject = pathlib.Path(subject)
    proc = subject / "procedure"
    items_path = pathlib.Path(items_path) if items_path else ROOT / "interfaces" / "src" / subject.resolve().name / "items.json"
    if not items_path.exists():
        raise DurationsError(f"{items_path} does not exist: run the interfaces stage first (note 67 §5)")
    rec = json.loads(items_path.read_text())
    if rec.get("schema") != "compiled-items/1":
        raise DurationsError(f"{items_path}: schema {rec.get('schema')!r}, expected 'compiled-items/1'")
    decl = json.loads((proc / "durations.json").read_text())
    if "tasks" in decl:
        raise DurationsError("durations.json lists tasks by hand; the pools are the DAG's gates (note 67 §1 item 2). "
                             "Declare only box and speed.")
    out = table(rec, decl)
    (proc / "durations.out.json").write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    return out


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        print(__doc__)
        sys.exit(2)
    try:
        run(*sys.argv[1:])
    except DurationsError as e:
        print(f"durations: refused: {e}", file=sys.stderr)
        sys.exit(1)
