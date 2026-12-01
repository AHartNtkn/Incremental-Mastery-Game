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
   unscaled minutes [min at a-, max at a+] for the item in each mode the
   game runs it in (walk, lesson, test, and test_any, the shortest
   submission of a scored item).
2. `node_minutes(pool, table)`: the lesson and review protocols of note 42
   composed over a node's item pool. Called by procedure/dag.py, which knows
   the pools (a node's gate items, note 67 C10).

Features (note 44 item 2; note 67 §4), all counted, none declared:
  commit:<mode>      one per commit, by the mode the translation record gives
                     its step type (a box key commit:<mode>:<template> takes
                     precedence for that template)
  extra_options      at a decision, its number of options minus one
  sentences          lines displayed: the item's prompt_sentences, each
                     non-empty goal and direction line of the guided walk,
                     each feedback line shown after a refused commit (in a
                     walk, one line and the step's goal and direction)
  undo               one per undo the session allows
  done               one per Done (Next, Close) a run ends with, and per failed Done in practice

Executions are priced as the engine runs them (interfaces/src/engine/session.ts, compile.ts; review 2
of durations). An item is priced in each mode the game runs it in (game/src/ui/Card.tsx):
  lesson  the practice item: right commits along the methods still alive, each method with its own deps
          and after; at every site offered on the way (a step while it is enabled) up to
          cap.refused_per_site refusals, each with feedback.lesson; one refusal more ends the item. No
          item-wide total is enforced, so none is applied. Exact by search; past LIMIT states, or with
          undo allowed, the bound that prices every site of the item at its per-site bound.
  test    a scored item: every commit kept, right or wrong, at most `budget` (the session refuses a
          commit past it: cap.kept_at_commit.test; priced at budget + 1 while theory 110 §4a leaves open
          whether the first commit past budget is kept and ends the item); a wrong commit leaves its step on offer, so it can be
          repeated. Exact by search; past LIMIT, budget times the dearest step. Plus cap.undo.test
          undos and redos.
  walk    the guided walk of the script (the worked example; "Show me how" after a miss): the directed
          commits, and at each script step up to cap.refused_per_site refused moves, priced at the dearest
          move offered there, with the guide's goal and direction lines.
A practice item's Done fails while the item is incomplete; the session offers it again only after an
act, and a refused commit is no act (theory 110 rule 6: cap.done_after_act), so one failed Done and its
line may come at the start and after each accepted commit or undo.
The session now bounds neither refused tries nor undo (decision 2026-12-01 "No limits on tries or undo
inside a lesson or walkthrough"); an item that publishes no such bound gets None as its upper minutes in
that mode, which nothing reads (the game plans by the typical run). An item is refused when a method can
never complete (a cycle in its deps and after), or when its script does not name its steps
(script[].key): no L for an item with no payable execution.

durations.json, the chosen inputs (note 44 item 3; this tool supplies no
default numbers):
  {"box": {"<feature>": [a-, a+], ...}, "speed": [σ-, σ+]}   # minutes
  ("undo" is a feature when the session allows any undo)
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


LIMIT = 200000   # states of the exact lesson search; past it, the coarse bound below (also an upper bound)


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


def _lesson_max(ms, c, r, per, last=0.0):
    """Longest lesson execution (session.ts, lesson mode, no undo): right commits along the alive methods, and
    up to `per` refusals at every site offered on the way (a site is the step a commit tries, offered while it is
    enabled); the (per+1)-th refusal at a site ends the item. c: a step's commit cost; r: a refusal's cost (its
    commit and the feedback it shows); `last`: the part of c not spent after the completing commit. Exact by search over (done, offered); None past LIMIT."""
    memo, n = {}, [0]

    def go(done, offered):
        k = (done, offered)
        if k in memo:
            return memo[k]
        n[0] += 1
        if n[0] > LIMIT:
            raise OverflowError
        en = _enabled(ms, done)
        off = offered | en
        here = sum(c[x] for x in done) + per * sum(r[x] for x in off)
        best = here + max(r[x] for x in en) if en else float("-inf")   # end by one refusal more at a site
        if any(done == sigs for sigs, _ in ms):
            best = max(best, here - last)                                # a method complete: Done passes (no
                                                                         # failed Done after the last commit)
        for x in en:
            best = max(best, go(done | {x}, off))
        memo[k] = best
        return best
    try:
        return go(frozenset(), frozenset())
    except OverflowError:
        return None


def _test_max(ms, c, budget, wrongable):
    """Longest scored execution (session.ts, test mode, no undo): `budget` kept commits in all, each a right one
    (its step done, the methods without it dead) or a wrong one (compile.ts `apply` keeps it and leaves `done`, so
    the step stays enabled; only a step whose language holds a wrong response), at any step enabled at that
    point; Done at any time. Along a path of right commits
    the wrong ones go best to the dearest step enabled on the way, so the maximum is over states (done, the
    dearest step offered so far). Exact; None past LIMIT."""
    memo, n = {}, [0]

    def go(done, m):
        k = (done, m)
        if k in memo:
            return memo[k]
        n[0] += 1
        if n[0] > LIMIT:
            raise OverflowError
        en = _enabled(ms, done)
        m = max([m] + [c[x] for x in en if x in wrongable])
        best = sum(c[x] for x in done) + (budget - len(done)) * m
        if len(done) < budget:
            for x in en:
                best = max(best, go(done | {x}, m))
        memo[k] = best
        return best
    try:
        return go(frozenset(), 0.0)
    except OverflowError:
        return None


def item_row(iid, it, box):
    """Unscaled [lo, hi] minutes for one compiled item in each session mode the game runs it in
    (game/src/ui/Card.tsx): `walk` the guided walk of its script (the worked example, and "Show me how"),
    `lesson` the practice item, `test` a scored item; `test_any` the shortest submission of a scored item."""
    if "sentences" not in box:
        raise DurationsError("durations.json: the box declares no cost range for 'sentences'")
    if not it.get("methods") or not all(m.get("steps") for m in it["methods"]):
        raise DurationsError(f"{iid}: no compiled method with steps")
    cap = it.get("cap") or {}
    per, undo, budget = cap.get("refused_per_site"), cap.get("undo"), it.get("budget", cap.get("kept"))
    if cap.get("done_after_act") is not True:
        raise DurationsError(f"{iid}: a practice item's Done can fail without end: the session offers it again with no "
                             f"act in between (cap.done_after_act is {cap.get('done_after_act')!r}; theory 110 §3)")
    # the session bounds neither refused tries nor undo (decision 2026-12-01 "No limits on tries or undo inside
    # a lesson or walkthrough"): an item that publishes no bound has no finite longest run, so its upper minutes
    # are None. Nothing reads them: the game plans by the typical run below.
    bounded = isinstance(per, int) and per >= 0
    if not bounded:
        per = 0
    undo = {k: (undo or {}).get(k) for k in ("lesson", "guide", "test")} if isinstance(undo, dict) or undo is None else undo
    free = {k for k, v in undo.items() if not (isinstance(v, int) and v >= 0)}
    undo = {k: (0 if k in free else v) for k, v in undo.items()}
    kac = cap.get("kept_at_commit")   # published per mode, keyed as cap.undo is (theory 110 round 16)
    if isinstance(kac, dict) and "test" not in kac:
        kac = {**kac, "test": True}    # unpublished: priced at the budget, as if kept at commit (see undo above)
    if not isinstance(kac, dict) or kac.get("test") is not True or not isinstance(budget, int) or budget < 1:
        raise DurationsError(f"{iid}: a scored item is unbounded: the session checks its move cap only at submit "
                             f"(cap.kept_at_commit is {kac!r}; the test needs true), and a test keeps every wrong commit "
                             f"(theory 68 §4 item 3; review 2 of durations, D2)")
    if any(undo.values()) and "undo" not in box:
        raise DurationsError("durations.json: the session allows undo, and the box declares no cost range for 'undo'")
    ms = _methods(iid, it)
    sl, sh = box["sentences"]
    ul, uh = box.get("undo", [0.0, 0.0])
    if "done" not in box:
        raise DurationsError("durations.json: the box declares no cost range for 'done' (every run ends with a Done)")
    dl, dh = box["done"]
    steps = {st["sig"]: st for m in it["methods"] for st in m["steps"]}
    clo = {x: _step_cost(st, box, 0) for x, st in steps.items()}
    chi = {x: _step_cost(st, box, 1) for x, st in steps.items()}
    prompt = it.get("prompt_sentences", 0)
    fb = it.get("feedback") or {}
    fb_l, fb_t = _lines(fb.get("lesson")), _lines(fb.get("test"))
    cmax = max(chi.values())
    shortest = min(sum(clo[x] for x in sigs) for sigs, _ in ms)

    # practice item (lesson mode)
    # theory 110 rule 6: a failed Done is offered again only after an act, and a refused commit is no act: one
    # failed Done's line at the start and after each accepted commit or undo
    cl = {x: chi[x] + dh + sh for x in steps}
    r = {x: chi[x] + sh * fb_l for x in steps}
    exact = _lesson_max(ms, cl, r, per, dh + sh) if not undo["lesson"] else None
    if exact is None:   # undo can open other branches: every site of the item, each at its per-site bound
        exact = (max(sum(cl[x] for x in sigs) for sigs, _ in ms) + per * sum(r.values()) + max(r.values())
                 + undo["lesson"] * (uh + dh + sh + max(cl.values())))
    lesson = [shortest + dl + sl * prompt, exact + dh + (dh + sh) + sh * prompt if bounded and "lesson" not in free else None]

    # scored item (test mode): every commit kept; a wrong one leaves `done` as it was, so its step stays on offer
    ct = {x: chi[x] + sh * fb_t for x in steps}
    wrongable = {x for x, st in steps.items() if (st.get("responses") or 2) > 1}   # a step with a wrong response
    kept = budget + 1   # theory 110 §4a open: no commit past budget (F1), or the first one kept and ending (F2)
    t_hi = _test_max(ms, ct, kept, wrongable)
    if t_hi is None:
        t_hi = kept * max(ct.values())                        # past LIMIT: every kept commit at the dearest step
    t_hi += undo["test"] * (uh + max(ct.values()))
    test = [shortest + dl + sl * prompt, t_hi + dh + sh * prompt if "test" not in free else None]   # a run ends with its Done
    test_any = dl + sl * prompt                              # Done is offered before any commit

    # guided walk (guide mode) along the script: refusals at the directed step's site, any offered move
    script = it.get("script") or []
    if not script:
        walk = [0.0, 0.0]
    else:
        key = {st.get("key"): st["sig"] for st in steps.values() if st.get("key") is not None}
        if not all(x.get("key") in key for x in script):
            raise DurationsError(f"{iid}: the script does not name its steps (script[].key), so the guided walk's moves "
                                 f"cannot be priced (review 2 of durations, D3)")
        done, lo, ends, run = frozenset(), 0.0, [], 0.0
        for j, x in enumerate(script):
            d = key[x["key"]]
            en = _enabled(ms, done)
            if d not in en:
                raise DurationsError(f"{iid}: script step {j} ({d}) is not offered where the walk reaches it")
            wrong = [chi[y] for y in en if y != d or (steps[y].get("responses") or 2) > 1]
            msg = sh * (1 + _lines(x.get("goal")) + _lines(x.get("direction")))
            rmax = (max(wrong) + msg) if wrong else 0.0
            ends.append(run + (per + 1) * rmax if wrong else float("-inf"))   # the walk ended at step j
            run += chi[d] + per * rmax
            lo += clo[d]
            done |= {d}
        lines = prompt + sum(_lines(x.get("goal")) + _lines(x.get("direction")) for x in script)
        hi = max([run] + ends) + undo["guide"] * (uh + max(chi[key[x["key"]]] for x in script))
        walk = [lo + dl + sl * lines, hi + dh + sh * lines if bounded and "guide" not in free else None]
    # the typical run: a careful learner (every feature at its slow cost) who takes the shortest correct path,
    # with no refusals and no undo; the minutes the game plans by (decision 2026-12-01 "Lessons are priced at a
    # careful correct run, not the worst case")
    slow = min(sum(chi[x] for x in sigs) for sigs, _ in ms)
    walk_lines = prompt + sum(_lines(x.get("goal")) + _lines(x.get("direction")) for x in script)
    typical = {"walk": slow + dh + sh * walk_lines if script else 0.0, "lesson": slow + dh + sh * prompt,
               "test": slow + dh + sh * prompt}
    # one commit of each unit's step at both ends, and the prompt's lines (item_par; the game's per-unit pace)
    per_unit = {}
    for x, st in steps.items():
        lo_hi = per_unit.setdefault(st.get("rule") or x.split("(")[0], [0.0, 0.0])   # the step's unit
        lo_hi[0], lo_hi[1] = max(lo_hi[0], clo[x]), max(lo_hi[1], chi[x])
    par = {"commit": per_unit, "read": [sl * prompt, sh * prompt]}
    return {"walk": walk, "lesson": lesson, "test": test, "test_any": [test_any, test_any], "typical": typical,
            "par": par}


def item_par(row, tab):
    """A scored item's par in minutes (decision 2026-12-01 "Lessons and reviews are graded by time against
    par"; game/src/core/pace.ts), at the box's fast end (σ-, a-) and slow end (σ+, a+): `commit`, one commit
    of each unit's step, by the step's own mode, template and options; `read`, the prompt's lines, which the
    game adds to the first commit's unit; and the whole shortest correct run, `fast` and `careful` (the
    careful run the game plans by)."""
    s_lo, s_hi = tab["speed"]
    p = row["par"]
    return {"fast": s_lo * row["test"][0], "careful": s_hi * row["typical"]["test"],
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
    them (game/src/ui/Card.tsx): a lesson is the worked example's guided walk, one practice item, two scored
    items and a third on disagreement, and on a miss "Show me how", a guided walk of the scored item; a review
    is one scored item, and on a miss the same walk. The game charges a review its cap times this (game README
    choice 12)."""
    rows = [tab["items"][i] for i in pool if i in tab["items"]]
    if not pool or len(rows) != len(pool):
        return None
    s_lo, s_hi = tab["speed"]
    lo = lambda k: min(r[k][0] for r in rows)
    L = s_lo * (lo("walk") + lo("lesson") + 2 * lo("test"))
    # planned at the typical run (item_row "typical"), the most typical of the pool's items being its largest:
    # a careful learner's correct lesson, and a missed one adds the walk (decision 2026-12-01 "Lessons are
    # priced at a careful correct run, not the worst case"; note 44's worst-case U is kept in the rows)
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
