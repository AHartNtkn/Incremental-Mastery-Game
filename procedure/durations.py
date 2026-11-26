"""Standard task durations from the compiled items (note 44 resolution; note 67 §4).

Subject-free. Note 44 publishes three numbers per task at a declared cost box:

  L  = σ- · min over payable executions of a-·x   (shortest payable time)
  τ  = U = σ+ · max over payable executions of a+·x   (the harvest award)
  H  = σ+ · max over every charged execution of a+·x  (day-budget certificate)

τ = U minimizes the worst spread of pay per real minute on every menu at
once (note 44 Q1). The scheduler charges H on every attempt, failed lessons
included (Q3). The award is fixed per task, never by the player's record (Q4).

This file has two parts, one per rule:

1. The `durations` stage (run from content/<subject>/procedure):
       python3 ../../../procedure/durations.py ../../<subject>
   reads the compiled items (interfaces/src/<subject>/items.json, schema
   compiled-items/1, written by the interfaces stage) and the declared box
   (procedure/durations.json), counts note 44's features on what each item
   displays and accepts, and writes procedure/durations.out.json: per item,
   unscaled minutes [min at a-, max at a+] for the item, its worked example
   and its practice feedback.
2. `node_minutes(pool, table)`: the lesson and review protocols of note 42
   composed over a node's item pool. Called by procedure/dag.py, which knows
   the pools (a node's gate items, note 67 C10).

Features (note 44 item 2; note 67 §4), all counted, none declared:
  commit:<mode>      one per commit, by the mode the translation record gives
                     its step type (a box key commit:<mode>:<template> takes
                     precedence for that template)
  extra_options      at a decision, its number of options minus one
  sentences          lines displayed: the item's prompt_sentences, each
                     non-empty goal and direction line of the worked example,
                     each feedback line shown after a refused commit

Executions of one item run from the shortest passing one (one method's
commits, none refused) to the longest the engine accepts: a method's commits
plus cap.refused_in_lesson refused ones at the dearest step, with the lesson
feedback (feedback.lesson) after each refused commit in practice, and
feedback.test in scored items when it is shown. An item whose engine enforces
no cap on refused commits has no finite longest execution and is refused
(note 44: unrestricted retries support no hard guarantee).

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


def item_row(iid, it, box):
    """Unscaled [lo, hi] minutes for one compiled item: alone, its worked example, its practice feedback."""
    if "sentences" not in box:
        raise DurationsError("durations.json: the box declares no cost range for 'sentences'")
    methods = it.get("methods") or []
    if not methods or not all(m.get("steps") for m in methods):
        raise DurationsError(f"{iid}: no compiled method with steps")
    refused = (it.get("cap") or {}).get("refused_in_lesson")
    if not isinstance(refused, int) or refused < 0:
        raise DurationsError(f"{iid}: the engine enforces no cap on refused commits in one item (cap.refused_in_lesson "
                             f"is {refused!r}), so its longest execution is unbounded and note 44 gives no finite τ or H "
                             f"(note 67 §1 item 4)")
    lens = [len(m["steps"]) for m in methods]
    sl, sh = box["sentences"]
    prompt = it.get("prompt_sentences", 0)
    lo = min(sum(_step_cost(s, box, 0) for s in m["steps"]) for m in methods) + sl * prompt
    dearest = max(_step_cost(s, box, 1) for m in methods for s in m["steps"])
    hi = max(sum(_step_cost(s, box, 1) for s in m["steps"]) for m in methods) + refused * dearest + sh * prompt
    ex_lines = prompt + sum(_lines(s.get("goal")) + _lines(s.get("direction")) for s in it.get("script") or [])
    fb = it.get("feedback") or {}
    fb_hi = sh * refused * _lines(fb.get("lesson"))   # practice: a feedback line after each refused commit
    if fb.get("test"):
        hi += sh * refused * _lines(fb.get("test"))    # scored items that show feedback read it too
    return {"item": [lo, hi], "example": [sl * ex_lines, sh * ex_lines], "feedback": [0.0, fb_hi]}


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
    """Lesson and review minutes for a node whose items are `pool` (note 42 Q2-Q3; note 44)."""
    rows = [tab["items"][i] for i in pool if i in tab["items"]]
    if not pool or len(rows) != len(pool):
        return None
    s_lo, s_hi = tab["speed"]
    lo = min(r["item"][0] for r in rows)
    hi = max(r["item"][1] for r in rows)
    # Lesson: worked example, one practice item with feedback, two scored items, a third on disagreement.
    L = s_lo * (min(r["example"][0] for r in rows) + min(r["item"][0] + r["feedback"][0] for r in rows) + 2 * lo)
    U = s_hi * (max(r["example"][1] for r in rows) + max(r["item"][1] + r["feedback"][1] for r in rows) + 3 * hi)
    if not 0 < L <= U:
        raise DurationsError(f"payable times must be positive and finite (note 44: 0 < L <= U); pool {pool[:3]}")
    # Review: one whole item; the game charges a review its cap times this (game README choice 12).
    rL, rU = s_lo * lo, s_hi * hi
    if not 0 < rL <= rU:
        raise DurationsError(f"payable times must be positive and finite (note 44: 0 < L <= U); pool {pool[:3]}")
    return {"lesson": {"L": L, "tau": U, "H": U}, "review": {"L": rL, "tau": rU, "H": rU}}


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
