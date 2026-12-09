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
   skill-items/2, written by the interfaces stage: one item per skill, its
   problems, their worked solutions, and each worked solution's replay on the
   skill's component, one drop per entry; note 170) and the declared box
   (procedure/durations.json), counts note 44's features on what each item
   displays and accepts, and writes procedure/durations.out.json: per item,
   unscaled minutes of its shortest and typical runs in each mode the game
   runs it in. An item's par is `item_par` (below). It then writes each node
   of the subject's dag.json its `minutes`, {lesson, review}: τ of each, from
   `node_minutes` over the node's pool (its listed gate items, or else the
   item compiled under its own id, as game/src/content/schema.ts serves it).
   A node with no item gets none, and the game prices a course that has such
   a node by its floor rule (game/src/core/economy.ts). Run it again after
   the dag stage, which writes dag.json without minutes.
2. `node_minutes(pool, table)`: the lesson and review protocols of note 42
   composed over a node's item pool.

Features (note 44 item 2; note 67 §4), all counted, none declared:
  commit:drag        one per drop of a problem's replay on its component
                     (every step is one drag; note 169)
  sentences          lines displayed: the item's prompt, and each worked
                     step's reason, shown as the guided walk's goal and
                     direction lines
  done               one per Done (Next, Close) a run ends with

No mode refuses a wrong move, and nothing caps kept moves or undo (decision
2026-12-01 "Items are playgrounds, not replays of one stored method"), so a
run has no longest time. Each item is priced, in each mode the game runs it
in (game/src/ui/Card.tsx), at two runs:
  shortest  the fastest correct run (every feature at its fast cost, the
            skill's cheapest problem): `walk` the guided walk of the worked
            example ("Show me how" after a miss), `lesson` one practice
            problem, `test` a scored problem, and `test_any` the shortest
            submission (Done before any commit);
  typical   the careful correct run the game plans by (every feature at its
            slow cost, the cheapest problem; decision 2026-12-01 "Lessons are
            priced at a careful correct run, not the worst case").
An item is refused when one of its problems' worked solutions takes no
commit.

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


def _drops(iid, script):
    """A problem's replay on its component (one entry per worked step, each the drops it takes: a call's,
    then the step's, none for a base step the component carries out without one; and a last entry for the
    drop that states the answer, where no step does) as its number of drops."""
    n = sum(len(entry) for entry in script)
    if not n:
        raise DurationsError(f"{iid}: a problem whose worked solution takes no drop")
    return n


def item_row(iid, it, box):
    """Unscaled minutes for one skill's item: its `shortest` run in each mode the game runs it in (walk,
    lesson, test, test_any), and its `typical` run in each."""
    for f in ("commit:drag", "sentences", "done"):
        if f not in box:
            raise DurationsError(f"durations.json: the box declares no cost range for {f!r}")
    sl, sh = box["sentences"]
    dl, dh = box["done"]
    prompt = _lines(it.get("prompt"))
    cost = lambda drops, end: drops * box["commit:drag"][end]
    if len(it["scripts"]) != len(it["problems"]):
        raise DurationsError(f"{iid}: {len(it['problems'])} problems but {len(it['scripts'])} replays")
    runs = [_drops(iid, sc) for sc in it["scripts"]]
    # a scored problem is any of the skill's problems: priced at its cheapest correct run
    fast, slow = min(cost(a, 0) for a in runs), min(cost(a, 1) for a in runs)
    # the guided walk of the worked example: its drops, and each step's goal and direction line
    walk = runs[0]
    lines = prompt + 2 * sum(_lines(st.get("reason")) for st in it["problems"][0]["steps"])
    shortest = {"walk": cost(walk, 0) + dl + sl * lines, "lesson": fast + dl + sl * prompt, "test": fast + dl + sl * prompt,
                "test_any": dl + sl * prompt}
    typical = {"walk": cost(walk, 1) + dh + sh * lines, "lesson": slow + dh + sh * prompt, "test": slow + dh + sh * prompt}
    return {"shortest": shortest, "typical": typical}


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


def item_par(it, klm):
    """A scored item's par in minutes (note 155 §2; game/src/core/pace.ts): the Keystroke-Level Model's own
    prediction, one standard time per feature (`klm`, the subject's durations.json, minutes), never a range.
    `commit`: one drop of each unit's step (every step is one drag; note 169); `read`: the prompt's sentences,
    which the game adds to the first commit's unit."""
    for f in ("commit:drag", "sentences"):
        if f not in klm:
            raise DurationsError(f"durations.json: klm declares no standard time for {f!r}")
    # a step's entry in its problem's replay is the drops it takes; a step with none is no commit
    rules = sorted({st["rule"] for p, sc in zip(it["problems"], it["scripts"]) for st, e in zip(p["steps"], sc) if e})
    return {"read": klm["sentences"] * _lines(it.get("prompt")), "commit": {r: klm["commit:drag"] for r in rules}}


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


def pool_of(node, items):
    """The items a node's lessons and reviews pose (note 67 C10), as the game serves them
    (game/src/content/schema.ts normalize): its listed gate items, or else the item under its own id."""
    if isinstance(node.get("gate"), list) and node["gate"]:
        return node["gate"]
    return [node["id"]] if node["id"] in items else []


def write_minutes(dag, tab):
    """Set each node's `minutes` to τ of its lesson and its review (node_minutes); drop it from a node whose
    pool has no priced item. Returns the ids of the nodes left without minutes."""
    missing = []
    for n in dag["nodes"]:
        m = node_minutes(pool_of(n, tab["items"]), tab)
        if m is None:
            n.pop("minutes", None)
            missing.append(n["id"])
        else:
            n["minutes"] = {"lesson": m["lesson"]["tau"], "review": m["review"]["tau"]}
    return missing


def run(subject, items_path=None):
    subject = pathlib.Path(subject)
    proc = subject / "procedure"
    items_path = pathlib.Path(items_path) if items_path else ROOT / "interfaces" / "src" / subject.resolve().name / "items.json"
    if not items_path.exists():
        raise DurationsError(f"{items_path} does not exist: run the interfaces stage first (note 67 §5)")
    rec = json.loads(items_path.read_text())
    if rec.get("schema") != "skill-items/2":
        raise DurationsError(f"{items_path}: schema {rec.get('schema')!r}, expected 'skill-items/2'")
    decl = json.loads((proc / "durations.json").read_text())
    if "tasks" in decl:
        raise DurationsError("durations.json lists tasks by hand; the pools are the DAG's gates (note 67 §1 item 2). "
                             "Declare only box and speed.")
    out = table(rec, decl)
    (proc / "durations.out.json").write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    dag_path = subject / "dag.json"
    dag = json.loads(dag_path.read_text())
    missing = write_minutes(dag, out)
    dag_path.write_text(json.dumps(dag, indent=1) + "\n")
    print(f"durations: {len(out['items'])} items priced; minutes on {len(dag['nodes']) - len(missing)} of "
          f"{len(dag['nodes'])} skills" + (f"; none for {', '.join(missing)} (no item)" if missing else ""))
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
