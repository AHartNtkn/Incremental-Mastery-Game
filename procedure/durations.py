"""Each skill's lesson and review minutes, as the typical player spends them (note 166; note 170).

Subject-free. The economy plans every price for the typical player, in expectation (note 166, the project lead
2026-12-08: "what the median looks like. What happens in expectation"), and its only use of time is each skill's
lesson and review minutes (game/src/core/economy.ts, `minutes` on each DAG node). So those minutes are the
expected time the typical player spends on the skill's lesson and on one review of it: never a slowest or a
careful run, and never a failed one counted as if every one failed.

The `durations` stage (run from content/<subject>/procedure):
    python3 ../../../procedure/durations.py ../../<subject>
reads the compiled items (interfaces/src/<subject>/items.json, schema skill-items/2: per skill its problems,
their worked solutions and each one's replay on the skill's component, one entry of drops per worked step;
note 170) and the subject's standard times (procedure/durations.json `klm`), writes procedure/durations.out.json
(per item the expected minutes of each part of a run, and its par), and sets each node of dag.json its
`minutes`, {lesson, review}. A node with no item gets none. Run it again after the dag stage.

A run, as the game runs it (game/src/ui/Card.tsx; design.md A5):
  problem   one of the skill's problems, any of them equally (design.md A5, "Which problem comes up"), so
            the mean over the problems: each drop of its replay, Done, and the prompt read once
  walk      the guided walk of the worked example: its drops, Done, the prompt, and each worked step's reason
            read once, as the line that directs that step
  lesson    the walk, one practice problem and two scored problems (design.md A5: a third only when the two
            split, and lesson failures are not modelled, note 166 §4)
  review    one scored problem; a review comes due when recall has fallen to 90% (design.md A5, "When a review
            is due"), so the walk "Show me how" adds after a miss is counted 1 − 0.9 = 0.1 of the time

Standard times (durations.json `klm`, minutes; each with its source in `sources`):
  drag      one drop (every step is one drag, note 169)
  done      one Done
  wpm       words read per minute; a line's time is its words over wpm
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
RECALL_AT_DUE = 0.9          # design.md A5, "When a review is due"
SCORED_IN_LESSON = 2         # design.md "What it is": two scored problems pass the lesson


class DurationsError(Exception):
    pass


def _words(text):
    return len(str(text or "").split())


def _drops(iid, script):
    """A problem's replay on its component (one entry per worked step, each the drops it takes; a last entry
    for the drop that states the answer where no step does) as its number of drops."""
    n = sum(len(entry) for entry in script)
    if not n:
        raise DurationsError(f"{iid}: a problem whose worked solution takes no drop")
    return n


def _klm(decl):
    klm = decl.get("klm") or {}
    for f in ("drag", "done", "wpm"):
        if not (isinstance(klm.get(f), (int, float)) and klm[f] > 0):
            raise DurationsError(f"durations.json: klm declares no positive standard value for {f!r}")
    return klm


def item_row(iid, it, klm):
    """Expected minutes of one skill's item, for the typical player: a problem, the walk, a lesson and a review."""
    if len(it["scripts"]) != len(it["problems"]):
        raise DurationsError(f"{iid}: {len(it['problems'])} problems but {len(it['scripts'])} replays")
    read = lambda words: words / klm["wpm"]
    prompt = read(_words(it.get("prompt")))
    drops = [_drops(iid, sc) for sc in it["scripts"]]
    problem = sum(d * klm["drag"] for d in drops) / len(drops) + klm["done"] + prompt
    reasons = sum(_words(st.get("reason")) for st in it["problems"][0]["steps"])
    walk = drops[0] * klm["drag"] + klm["done"] + prompt + read(reasons)
    return {"problem": problem, "walk": walk,
            "lesson": walk + (1 + SCORED_IN_LESSON) * problem,
            "review": problem + (1 - RECALL_AT_DUE) * walk,
            "par": item_par(it, klm)}


def item_par(it, klm):
    """A scored item's par in minutes (note 155 §2; game/src/core/pace.ts): the KLM prediction of the intended
    solution. `drop`: one standard drop, which the game counts for each drop of the posed problem's replay, by
    the skill the drop is made in; `read`: the prompt's reading, which it adds to the item's own skill."""
    return {"read": _words(it.get("prompt")) / klm["wpm"], "drop": klm["drag"]}


def table(items_record, decl):
    klm = _klm(decl)
    rows, errs = {}, []
    for iid, it in sorted(items_record["items"].items()):
        try:
            rows[iid] = item_row(iid, it, klm)
        except DurationsError as e:
            errs.append(str(e) if str(e).startswith(iid + ":") else f"{iid}: {e}")
    if errs:
        raise DurationsError("; ".join(errs))
    return {"schema": "item-minutes/2", "klm": klm, "items": rows}


def node_minutes(pool, tab):
    """Lesson and review minutes for a node whose items are `pool`: the mean over the pool, since the game poses
    any of them (game/src/content/schema.ts)."""
    rows = [tab["items"][i] for i in pool if i in tab["items"]]
    if not pool or len(rows) != len(pool):
        return None
    mean = lambda k: sum(r[k] for r in rows) / len(rows)
    return {"lesson": mean("lesson"), "review": mean("review")}


def pool_of(node, items):
    """The items a node's lessons and reviews pose (note 67 C10), as the game serves them
    (game/src/content/schema.ts normalize): its listed gate items, or else the item under its own id."""
    if isinstance(node.get("gate"), list) and node["gate"]:
        return node["gate"]
    return [node["id"]] if node["id"] in items else []


def write_minutes(dag, tab):
    """Set each node's `minutes` (node_minutes); drop it from a node whose pool has no item. Returns the ids of
    the nodes left without minutes."""
    missing = []
    for n in dag["nodes"]:
        m = node_minutes(pool_of(n, tab["items"]), tab)
        if m is None:
            n.pop("minutes", None)
            missing.append(n["id"])
        else:
            n["minutes"] = m
    return missing


def run(subject, items_path=None):
    subject = pathlib.Path(subject)
    proc = subject / "procedure"
    items_path = pathlib.Path(items_path) if items_path else ROOT / "interfaces" / "src" / subject.resolve().name / "items.json"
    if not items_path.exists():
        raise DurationsError(f"{items_path} does not exist: run the interfaces stage first")
    rec = json.loads(items_path.read_text())
    if rec.get("schema") != "skill-items/2":
        raise DurationsError(f"{items_path}: schema {rec.get('schema')!r}, expected 'skill-items/2'")
    out = table(rec, json.loads((proc / "durations.json").read_text()))
    (proc / "durations.out.json").write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    dag_path = subject / "dag.json"
    dag = json.loads(dag_path.read_text())
    missing = write_minutes(dag, out)
    dag_path.write_text(json.dumps(dag, indent=1) + "\n")
    print(f"durations: {len(out['items'])} items timed; minutes on {len(dag['nodes']) - len(missing)} of "
          f"{len(dag['nodes'])} skills")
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
