"""Grade 4's monument puzzles (note 116; note 76 Prop. 8 and §5; note 95; CLAUDE.md ruling 12).

    python3 content/grade4/procedure/tools/puzzles.py

Anthony's procedure (2026-11-26 19:35): after the DAG and its interfaces, "make lots and lots, sometimes hundreds
of different puzzles", then "pick the ones which are best, as well as which ones are the most unique". And on
2026-12-03 01:26: generate a whole bunch of things, then filter. So this stage does not design puzzles. It
generates every puzzle design the grade 4 kit offers along a few axes, draws candidates of each by one fixed rule,
measures every candidate, and lets the filter and the set rule choose:

  1. DESIGNS: every combination of
       - the operations, in order, that combine the numbers (one of +, −, ×, ÷, or two of +, −, ×): the course's
         whole-number skills whose taught methods tools/teacher.py writes;
       - how many digit cards are dealt (4 to 7) and how many digits a number made from them may have (2 to 4);
       - how the target is set (one rule each, written once and never adjusted to the filter): the result of a
         random arrangement of all the cards, of a random arrangement of some of them, or a whole number drawn
         evenly between the least and the greatest result any arrangement gives;
       - which scores are kept besides the distance from the target (the API's metrics, note 76 §4 item 5):
         cards used, the largest number made, both, and for ÷ also what is left over.
  2. For each design, CANDIDATES seeded draws (cards 0 to 9, each drawn evenly; the target by the design's rule).
  3. Designs are generated in a seeded random order per set of skills until one passes, with no cap ("generate
     puzzles until you have enough distinct and high quality puzzles", Anthony, 2026-12-03 01:38); a set whose
     designs all fail is a gap in the design space. Every solution of each candidate is enumerated exactly; its Pareto front is taken inside the metrics' box.
  4. A candidate is admitted when it passes note 116 §4's M1 to M4; the worked solutions of its front points are
     written by the taught methods and step-checked as they are written.
  5. The set (M5, note 95): admitted candidates that perform the same skills (the DAG nodes of their operations)
     ask for the same thought, so one is kept per set of skills: the one opening in the fewest lessons on the DAG (note 95 P1, note 116 B5),
     then the rarest best (M3), then the earliest design and draw.

Writes puzzles/<id>.json per chosen puzzle (givens, stored worked solutions with the intended one first, metrics
and box, curated front, ε, the commits' languages, sorts, layout, measures), puzzles/designs.json (every design's
tally through the filter), and interfaces/src/grade4/puzzles.test.routes.json (per puzzle, a solution no stored
worked solution takes, for the game's test). interfaces/src/grade4/puzzles.ts poses each puzzle with compileItem
on the grade 4 record's own templates, so a puzzle's moves are the lessons' components.
"""
import itertools, json, multiprocessing, pathlib, random, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
ROOT = PROC.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(PROC))
sys.path.insert(0, str(ROOT / "procedure"))
import teacher
import record as RC
import chart as CH
import productions as P
import construct as C

# The draws are seeded so the stage reproduces its output.
SEED = 116
# Draws per generated design: the generator as a tool for finding a design's good numbers (design.md A7), every
# draw by the design's one fixed rule.
CANDIDATES = 300
# How many distinct solutions are traced to find the rules a puzzle's moves must cover (step 5 of main).
COVER_SAMPLE = 400

_RESULTS = {}
OPS = {"+": "add", "−": "sub", "×": "mul", "÷": "div"}
# The DAG node whose taught method each operation is (M4 compares with its gate item).
SKILL = {"+": ["add_multi"], "−": ["sub_multi"], "×": ["mul_1digit", "mul_2by2"], "÷": ["div_1digit"]}
WORD = {"+": "add", "−": "take away", "×": "multiply by", "÷": "divide by"}


def front(points):
    """The non-dominated points (every metric lower is better)."""
    pts = sorted(points)
    out = []
    for p in pts:
        if not any(all(a <= b for a, b in zip(q, p)) for q in out):
            out.append(p)
    return sorted(out)


def apply(op, a, b):
    """The operation as the course's skills perform it, or None outside them: − keeps a whole-number result; ×
    takes the course's shapes (a number of up to four digits by one digit, two digits by two digits); ÷ divides
    by one digit card of at least 2 and gives (quotient, remainder)."""
    if op == "+":
        return a + b
    if op == "−":
        return a - b if a > b else None
    if op == "×":
        if b < 2 or a < 2:
            return None
        if b < 10 and a < 10_000:
            return a * b
        if 10 <= a < 100 and 10 <= b < 100:
            return a * b
        return None
    if op == "÷":
        return divmod(a, b) if 2 <= b <= 9 and a >= 10 else None


class Design:
    def __init__(self, ops, n, digits, target, metrics):
        self.ops, self.n, self.digits, self.target, self.metrics = ops, n, digits, target, metrics
        self.structure = f"{''.join(OPS[o][0] for o in ops)}-{n}c-{digits}d-{target}"
        self.id = f"{self.structure}-{'+'.join(metrics)}"
        self.skills = sorted({s for o in ops for s in SKILL[o]})

    def prompt(self, g):
        one = {"+": "add them", "−": "take the smaller from the larger", "×": "multiply them"}
        two = {"+": "add the second to the first", "−": "take the second from the first", "×": "multiply the first by the second"}
        then = {"+": "add the third", "−": "take away the third", "×": "multiply by the third"}
        if self.ops == ("÷",):
            body = "Make a number from some of the cards and divide it by one other card"
        elif len(self.ops) == 1:
            body = f"Make two numbers from the cards and {one[self.ops[0]]}"
        else:
            body = f"Make three numbers from the cards: {two[self.ops[0]]}, then {then[self.ops[1]]}"
        keep = {"cards": "as few cards", "largest": "numbers as small", "left": "as little left over"}
        extra = " and ".join(keep[m] for m in self.metrics)
        return f"{body}. Get the answer as close to {g['target']:,} as you can, with {extra} as you can, using each card once."

    # --- the solutions: every way to make the numbers from the cards and combine them
    def arrangements(self, cards):
        """(numbers, card indices of each) for every way to make len(ops) + 1 numbers from distinct cards, each
        of at most `digits` digits with no leading 0; for ÷, the divisor is one card."""
        k, n = len(self.ops) + 1, len(cards)

        def go(i, used, nums, idxs):
            if i == k:
                yield tuple(nums), tuple(idxs)
                return
            most = 1 if (self.ops == ("÷",) and i == 1) else self.digits
            for L in range(1, most + 1):
                for perm in itertools.permutations([j for j in range(n) if j not in used], L):
                    if L > 1 and cards[perm[0]] == 0:
                        continue
                    v = int("".join(str(cards[j]) for j in perm))
                    yield from go(i + 1, used | set(perm), nums + [v], idxs + [perm])
        yield from go(0, frozenset(), [], [])

    def results(self, cards):
        """[(numbers, card indices, result)] for every arrangement that gives one; computed once per structure and
        cards, since designs that differ only in their scores share their candidates."""
        key = (self.ops, self.digits, tuple(cards))
        if key not in _RESULTS:
            _RESULTS.clear() if len(_RESULTS) > 64 else None
            _RESULTS[key] = [(nums, idxs, v) for nums, idxs in self.arrangements(cards)
                             if (v := self.result(nums)) is not None]
        return _RESULTS[key]

    def result(self, nums):
        v = nums[0]
        for op, b in zip(self.ops, nums[1:]):
            if v is None:
                return None
            v = apply(op, v, b)
            if op == "÷":
                return v
        return v

    def scores(self, g, nums, idxs, v):
        q, rem = v if self.ops == ("÷",) else (v, None)
        out = [abs(q - g["target"])]
        for m in self.metrics:
            out.append({"cards": sum(len(x) for x in idxs), "largest": max(nums), "left": rem}[m])
        return tuple(out)

    def box(self, g):
        """The reference (worst counted) and ideal points, metrics in order: a result more than a tenth of the
        target away counts nothing (note 116 §4b); every card count, every number the digits allow and every
        remainder a digit divisor leaves count."""
        names = {"cards": "cards used", "largest": "largest number made", "left": "left over"}
        out = [{"id": "distance", "name": "away from the target", "worst": g["target"] // 10 + 1, "ideal": 0}]
        for m in self.metrics:
            worst = {"cards": self.n + 1, "largest": 10 ** self.digits, "left": 9}[m]
            ideal = {"cards": 1 + len(self.ops), "largest": 0, "left": 0}[m]
            out.append({"id": m, "name": names[m], "worst": worst, "ideal": ideal})
        return out

    def solutions(self, g):
        cards = [g[f"c{i + 1}"] for i in range(self.n)]
        return [(self.scores(g, nums, idxs, v), nums, idxs) for nums, idxs, v in self.results(cards)]

    def draw(self, r):
        """Cards drawn evenly from 0 to 9; the target by the design's rule. None when no arrangement gives a
        result (the draw is counted and passed over)."""
        cards = [r.randint(0, 9) for _ in range(self.n)]
        g = {f"c{i + 1}": d for i, d in enumerate(cards)}
        res = [(sum(len(x) for x in idxs), v[0] if isinstance(v, tuple) else v) for _, idxs, v in self.results(cards)]
        res = [(k, v) for k, v in res if v > 0]
        if not res:
            return None
        if self.target == "all":
            most = max(k for k, _ in res)
            t = r.choice(sorted({v for k, v in res if k == most}))
        elif self.target == "some":
            t = r.choice(sorted({v for _, v in res}))
        else:
            vs = [v for _, v in res]
            t = r.randint(min(vs), max(vs))
        return {**g, "target": t}

    # --- the worked solution: the taught methods on one solution
    def solve(self, g, nums, idxs):
        t = teacher.Trace(dict(g))
        refs = []
        for k, ix in enumerate(idxs):
            x = teacher.compose(t, [t.g(f"c{i + 1}") for i in ix], ["the first", "the second", "the third"][k] + " number made from the cards")
            if self.ops != ("÷",) or k == 0:
                t.charts.pop(x.ref, None)   # written into the chart before the column work, as a lesson's given numbers are
            refs.append(x)
        v = refs[0]
        for op, b in zip(self.ops, refs[1:]):
            if op == "+":
                v = teacher.add_any(t, v, b)
            elif op == "−":
                v = teacher.sub_any(t, v, b)
            elif op == "×":
                v = teacher.multiply(t, v, b)
            else:
                q, rem = teacher.divide(t, v, b)
                teacher.ans(t, [q, rem], f"{v.value:,} ÷ {b.value} is {q.value:,} with {rem.value} left over")
                return t
        t.step("ans.state", [v], f"the answer is {v.value:,}")
        t.answer = [f"step:{t.steps[-1]['id']}"]
        return t


def designs():
    out = []
    chains = [(o,) for o in OPS] + [(a, b) for a in "+−×" for b in "+−×"]
    for ops in chains:
        for n in (4, 5, 6, 7):
            if n < len(ops) + 1 + (1 if ops != ("÷",) else 0) or (len(ops) == 2 and n > 6):
                continue
            for digits in (2, 3, 4):
                for target in ("all", "some", "span"):
                    for metrics in (("cards",), ("largest",), ("cards", "largest")) + ((("left",), ("cards", "left")) if ops == ("÷",) else ()):
                        out.append(Design(ops, n, digits, target, metrics))
    return out


def opening_of(units, dag):
    """When the puzzle opens, by the player's progress through the DAG (design.md Part D item 3; decision
    2026-11-30 "A monument opens when the units its puzzle's moves use are learned"): its monument opens once the
    node introducing each of its units is learned, and a node is learned only after its prerequisites, so no
    player opens it in fewer lessons than the nodes those nodes need, themselves included. That count is the
    puzzle's opening, the same for every player; no simulated player enters (Anthony, 2026-12-02 00:25)."""
    intro = {n["newUnit"]: n["id"] for n in dag["nodes"]}
    pre = {n["id"]: n["prereqs"] for n in dag["nodes"]}
    need, todo = set(), [intro[u] for u in units]
    while todo:
        x = todo.pop()
        if x not in need:
            need.add(x)
            todo.extend(pre[x])
    return len(need)


def gate_commits(skills, dag, items):
    """The most commits a gate item of the skills the design performs takes (M4): the DAG nodes whose taught
    methods its operations are, so the puzzle is compared with the skill problems it contains."""
    nodes = {n["id"]: n for n in dag["nodes"]}
    return max(len(items[g]["script"]) for k in skills for g in nodes[k]["gate"] if g in items)


def measure(D, g, dag, items, base, tally):
    """M1 to M4 on one candidate (note 116 §4); the admitted candidate's record, or None."""
    worst = [m["worst"] for m in D.box(g)]
    sols = [s for s in D.solutions(g) if all(x < w for x, w in zip(s[0], worst))]
    if len(sols) < 2:                                   # M1, open-ended
        return None
    tally["M1"] += 1
    pts = {}
    for s in sols:
        pts.setdefault(s[0], []).append(s)
    nd = front(pts)
    if len(nd) < 2:                                     # M2, the metrics trade off
        return None
    tally["M2"] += 1
    share = sum(len(pts[p]) for p in nd) / len(sols)
    if share >= 0.02:                                   # M3, the best is rare (G14's precedent; its 2% is open)
        return None
    tally["M3"] += 1
    traces = {}
    try:
        for p in nd:
            traces[p] = min((D.solve(g, *x[1:]) for x in pts[p][:8]), key=lambda t: len(t.steps))
    except ValueError:                                  # a step outside its production's inputs: not the course's
        tally["refused"] = tally.get("refused", 0) + 1
        return None
    work = sum(len(t.steps) for t in traces.values())
    gc = gate_commits(D.skills, dag, items)
    if work <= gc:                                      # M4, more involved than the skill problems it contains
        return None
    tally["M4"] += 1
    units = {s["rule"] for t in traces.values() for s in t.steps} - base
    return {"design": D, "givens": g, "box": D.box(g), "front": nd, "pts": pts, "solutions": len(sols), "share": share,
            "work": work, "gate": gc, "traces": traces, "units": units, "opens": opening_of(units, dag),
            "skills": frozenset(D.skills)}


def write(pick, n_admitted, dag, base, out_dir, routes, pid):
    D, g = pick["design"], pick["givens"]
    best = min(pick["front"])            # the nearest front point: the intended solution shown by the guide
    # The puzzle offers every rule some solution needs (compileItem offers the rules of the stored solutions): the
    # stored solutions are the intended one and, greedily, ones adding rules, over every solution in the box and
    # a seeded sample of the rest (one per distinct tuple of numbers: the method depends only on the values)
    allsol = D.solutions(g)
    worst = [m["worst"] for m in pick["box"]]
    inbox = [s for s in allsol if all(x < w for x, w in zip(s[0], worst))]
    rest = list({s[1]: s for s in allsol if s not in inbox}.values())
    random.Random(f"{SEED}-{pid}-cover").shuffle(rest)
    pool = list({s[1]: s for s in inbox}.values()) + rest[:COVER_SAMPLE]
    every = []
    for s in pool:
        try:
            every.append(D.solve(g, *s[1:]))
        except ValueError:
            pass
    stored = [pick["traces"][best]]
    have = {s["rule"] for s in stored[0].steps}
    need = have.union(*({s["rule"] for s in t.steps} for t in every))
    while have < need:
        t = max(every, key=lambda t: (len({s["rule"] for s in t.steps} - have), -len(t.steps)))
        stored.append(t)
        have |= {s["rule"] for s in t.steps}
    units = need - base
    rec_t = json.loads((PROC / "translation.json").read_text())
    R = {k: {x for lo, hi in v for x in range(lo, hi + 1)} for k, v in rec_t["results"].items()}
    types = {k: t for k, t in rec_t["types"].items() if t.get("template")}
    prob = {"id": f"puzzle:{pid}", "family": f"puzzle:{pid}", "givens": g,
            "traces": [{"method": "taught", "answer": t.answer[0], "steps": t.steps} for t in stored]}
    occ = RC.contexts_of([prob])
    missing = sorted(k for k in occ if k not in types)
    if missing:
        return f"the record selects no template for {', '.join(missing)}"
    # the layout: the place-value chart, derived from the stored solutions by the subject's chart module as a
    # lesson family's is (note 79 §2.2; note 101 Rules K and C″)
    steps = [t.steps for t in stored]
    ct = CH.Tally()
    ct.add(steps)
    d = ct.derive()
    chart, rows = RC._chart_record(d)
    layout = {"layout_id": "chart", "chart": chart, "rows": rows, "keys": d["keys"], "tray": RC.TRAY,
              "places": [{k: list(v) for k, v in pl.items()} for pl in CH.place_of(steps, d["keys"])],
              "written": [[st["id"] for st in ts if st["rule"] == CH.SPLIT] for ts in steps]}
    try:
        commits = RC.commits(occ, types, R, {**rec_t["families"], prob["family"]: layout}).get(prob["id"], {})
    except SystemExit as e:
        return str(e)
    values = {json.dumps(v) for v in g.values()} | {json.dumps(s["result"]) for t in stored for s in t.steps}
    bounds = pick["box"]
    eps = min(1 / (m["worst"] - m["ideal"]) for m in bounds)      # note 85 §1: one unit on the box's longest side
    rec = {"id": pid, "family": f"puzzle:{pid}", "design": D.id, "ops": [OPS[o] for o in D.ops], "metric_ids": ["distance", *D.metrics],
           "prompt": D.prompt(g), "givens": g,
           "traces": [{"method": "taught" if i == 0 else f"another solution {i}", "answer": t.answer[0], "steps": t.steps} for i, t in enumerate(stored)],
           "metrics": bounds, "curated": [list(p) for p in pick["front"]], "epsilon": eps,
           "commits": commits, "sorts": {v: C.sorts_of(P, json.loads(v)) for v in sorted(values)},
           "units": sorted(units), "opens": opening_of(units, dag), "skills": sorted(pick["skills"]), "layout": layout,
           "measures": {"admitted_with_these_skills": n_admitted, "solutions": pick["solutions"], "front": len(pick["front"]),
                        "share_on_front": round(pick["share"], 5), "front_work_commits": pick["work"], "gate_commits": pick["gate"]}}
    (out_dir / f"{pid}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    # a solution no stored worked solution takes, off the front, for the game's test that any valid route solves
    # the puzzle and is scored by what it made (interfaces/src/grade4/puzzles.test.ts)
    taken = {tuple(json.dumps(st["inputs"]) for st in t.steps if st["rule"] == "pv.compose")[:1] for t in stored}
    for s in inbox:
        if s[0] in pick["front"]:
            continue
        try:
            t = D.solve(g, *s[1:])
        except ValueError:
            continue
        if tuple(json.dumps(st["inputs"]) for st in t.steps if st["rule"] == "pv.compose")[:1] not in taken:
            routes[pid] = {"scores": list(s[0]), "steps": t.steps}
            break
    return None


def _generate(skills):
    """Designs performing these skills, in a seeded random order, each drawn CANDIDATES times and filtered, until
    one has a passing instance: (the designs' tallies, the passing instances)."""
    dag = json.loads((ROOT / "content/grade4/dag.json").read_text())
    items = json.loads((ROOT / "interfaces/src/grade4/items.json").read_text())["items"]
    base = set(dag["base"]) | set(dag.get("local") or [])   # local steps are no units (note 137)
    mine = [D for D in designs() if D.skills == skills]
    random.Random(f"{SEED}-designs-{'+'.join(skills)}").shuffle(mine)
    report, admitted = [], []
    for D in mine:
        r = random.Random(f"{SEED}-{D.id}")
        tally = {"design": D.id, "drawn": 0, "M1": 0, "M2": 0, "M3": 0, "M4": 0}
        for _ in range(CANDIDATES):
            g = D.draw(r)
            tally["drawn"] += 1
            if g is not None and (a := measure(D, g, dag, items, base, tally)):
                admitted.append(a)
        report.append(tally)
        if admitted:
            break
    return report, admitted


def main():
    dag = json.loads((ROOT / "content/grade4/dag.json").read_text())
    items = json.loads((ROOT / "interfaces/src/grade4/items.json").read_text())["items"]
    base = set(dag["base"]) | set(dag.get("local") or [])   # local steps are no units (note 137)
    out_dir = PROC / "puzzles"
    out_dir.mkdir(exist_ok=True)
    for p in out_dir.glob("*.json"):
        p.unlink()
    # The count (note 116 §5): one puzzle per set of skills the kit's operations perform (M5), every one of them
    # within note 95 P2's non-coin conditions; the coin conditions wait on ask 126.
    space = designs()
    sets = sorted({frozenset(D.skills) for D in space}, key=sorted)
    count = len(sets)
    # Generate designs in a seeded random order, per set of skills, until one passes, with no cap (Anthony,
    # 2026-12-03 01:38); a set whose designs all fail is a gap in the design space. The sets run in parallel.
    with multiprocessing.Pool(len(sets)) as pool:
        runs = pool.map(_generate, [sorted(k) for k in sets])
    report = [t for rep, _ in runs for t in rep]
    admitted = [a for _, adm in runs for a in adm]
    for k, a in enumerate(admitted):
        a["order"] = k
    generate = len(report)
    # M5: one puzzle per set of skills its front's solutions use
    by = {}
    for a in admitted:
        by.setdefault(a["skills"], []).append(a)
    routes, chosen = {}, []
    for skills, group in sorted(by.items(), key=lambda kv: min((a["opens"], a["share"], a["order"]) for a in kv[1])):
        for pick in sorted(group, key=lambda a: (a["opens"], a["share"], a["order"])):
            pid = "-".join(OPS[o] for o in pick["design"].ops) + f"-{len(chosen) + 1}"
            why = write(pick, len(group), dag, base, out_dir, routes, pid)
            if why is None:
                chosen.append((pid, pick))
                break
            print("passed over", pick["design"].id, why)
    (out_dir / "designs.json").write_text(json.dumps({"count": count, "generated": generate, "designs": report, "admitted": len(admitted),
                                                       "skill_sets": len(by), "chosen": [p for p, _ in chosen]}, indent=1) + "\n")
    (ROOT / "interfaces/src/grade4/puzzles.test.routes.json").write_text(json.dumps(routes, indent=1, ensure_ascii=False) + "\n")
    tot = {k: sum(t[k] for t in report) for k in ("drawn", "M1", "M2", "M3", "M4")}
    print(len(report), "designs", tot, "admitted", len(admitted), "skill sets", len(by))
    for pid, a in chosen:
        print(pid, a["design"].id, "opens after", a["opens"], "front", a["front"], "share", round(a["share"], 4),
              "work", a["work"], "gate", a["gate"], "skills", sorted(a["skills"]))


if __name__ == "__main__":
    main()
