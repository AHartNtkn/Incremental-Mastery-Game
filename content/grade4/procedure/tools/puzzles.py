"""Grade 4's monument puzzles (note 116; note 76 Prop. 8 and §5; note 95).

    python3 content/grade4/procedure/tools/puzzles.py

The procedure Anthony gave (2026-11-26, verbatim 910): after the DAG and its interfaces, make many candidate
puzzles, measure them, and keep the best and most distinct. Here, for each family:

  1. draw candidates (a seeded random draw of the family's givens);
  2. enumerate every solution of each candidate exactly and take its Pareto front inside the metrics' box;
  3. admit a candidate when it passes note 116 §4's M1 to M4, computed from that enumeration and from the
     worked solutions of its front points, written by the family's taught method (tools/teacher.py) and
     step-checked as they are written;
  4. choose the family's puzzle: the admitted candidate opening earliest, in the fewest lessons any player
     needs before its monument can open (note 95 P1, read on the DAG: design.md Part D item 3), ties to the
     one whose best is rarest (M3). Two puzzles of one family use the same skills, so M5 keeps
     one per family.

Writes puzzles/<family>.json: the puzzle's givens, its worked solution (the intended solution, never the only
route: decision 2026-12-01 "Items are playgrounds"), its metrics and box, the curated front, ε, the sorts of
its values, its layout (the place-value chart, derived from its stored solutions by tools/chart.py as a lesson
family's is) and the measures; and, per puzzle, a route no stored solution takes, for the game's test.
interfaces/src/grade4/puzzles.ts poses it with compileItem on the grade 4
record's own templates, so a puzzle's moves are the lessons' components (interfaces-in-anthonys-words §8).
"""
import itertools, json, math, pathlib, random, sys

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

# The family's draw is seeded so the stage reproduces its output.
SEED = 116
CANDIDATES = 300


def front(points):
    """The non-dominated points (every metric lower is better)."""
    return sorted(p for p in points if not any(q != p and all(a <= b for a, b in zip(q, p)) for q in points))


# ------------------------------------------------------------------ the card families
# Digit cards and a target. The player makes numbers from the cards, each card once, and combines them with one
# operation of the course; the result should land as near the target as they can. Every arrangement is a
# solution, and a nearer result takes more cards, so nearness trades against cards by construction (note 116
# §4a: "reach a target" boards make the metrics move together; boards where the player builds the operands do
# not). Each operation is its own family, because its best solutions use its own skills (M5).

def _numbers(idx, cards, most):
    """Every number made from some of the cards (indices into `cards`), at most `most` of them, highest place
    first, no leading 0: (value, the card indices in order)."""
    for k in range(1, most + 1):
        for perm in itertools.permutations(idx, k):
            if k > 1 and cards[perm[0]] == 0:
                continue
            yield int("".join(str(cards[i]) for i in perm)), perm


class Cards:
    """Make two numbers from the cards and combine them; get the result near the target. Metrics: how far the
    result is from the target, how many cards are used, and for division what is left over."""
    op = None
    word = None
    sizes = (5, 6)    # how many cards are dealt

    @classmethod
    def prompt(cls, g):
        return f"Make two numbers from the cards and {cls.word}. Get the answer as close to {g['target']:,} as you can, using each card once."

    @classmethod
    def draw(cls, r):
        """Cards, and for the target the result of one arrangement that uses every card: only all the cards
        reach it exactly, and fewer cards come only near it, so the metrics conflict on every candidate rather
        than on those a typed target range happens to suit. None when no arrangement uses every card."""
        cards = [r.randint(0, 9) for _ in range(r.choice(cls.sizes))]
        full = sorted({cls.value(a, b) for a, pa, b, pb in cls.pairs(cards) if len(pa) + len(pb) == len(cards)} - {None})
        if not full:
            return None
        return {**{f"c{i + 1}": d for i, d in enumerate(cards)}, "target": r.choice(full)}

    @staticmethod
    def cards(g):
        return [g[k] for k in sorted((k for k in g if k.startswith("c")), key=lambda k: int(k[1:]))]

    @classmethod
    def box(cls, g):
        """The reference (worst counted) and ideal points, metrics in order. A result more than a tenth of the
        target away counts nothing; one card more than there are counts nothing, so every solution counts on
        cards; the fewest cards any solution uses is 2."""
        n = len(cls.cards(g))
        return [{"id": "distance", "name": "away from the target", "worst": g["target"] // 10 + 1, "ideal": 0},
                {"id": "cards", "name": "cards used", "worst": n + 1, "ideal": 2}]

    @classmethod
    def pairs(cls, cards):
        """The operand pairs the family's skills combine: (a, a's cards, b, b's cards)."""
        idx = range(len(cards))
        for a, pa in _numbers(idx, cards, 4):
            rest = [i for i in idx if i not in pa]
            for b, pb in _numbers(rest, cards, 4):
                yield a, pa, b, pb

    @classmethod
    def solutions(cls, g):
        """Every solution: (scores, a's card indices in order, b's card indices in order)."""
        out = []
        for a, pa, b, pb in cls.pairs(cls.cards(g)):
            v = cls.value(a, b)
            if v is not None:
                out.append(((abs(v - g["target"]), len(pa) + len(pb)), pa, pb))
        return out

    @classmethod
    def solve(cls, g, pa, pb):
        """The taught method on one solution: read each number off the cards, combine them, state the result."""
        t = teacher.Trace(dict(g))
        a = teacher.compose(t, [t.g(f"c{i + 1}") for i in pa], "the first number made from the cards")
        b = teacher.compose(t, [t.g(f"c{i + 1}") for i in pb], "the second number made from the cards")
        # the cards are on the table, not in the chart: each number made from them is written into the chart
        # (pv.split) before the column work, as a lesson's given numbers are (note 79 §2)
        t.charts.pop(a.ref, None)
        t.charts.pop(b.ref, None)
        r = cls.combine(t, a, b)
        t.step("ans.state", [r], f"the answer is {r.value:,}")
        t.answer = [f"step:{t.steps[-1]['id']}"]
        return t


class Sum(Cards):
    id, op, word, sizes, skills = "sum", "add", "add them", (6, 7), ["add_multi"]
    value = staticmethod(lambda a, b: a + b if a >= b else None)    # a + b and b + a are one solution
    combine = staticmethod(lambda t, a, b: teacher.add_any(t, a, b))


class Difference(Cards):
    id, op, word, skills = "difference", "sub", "take the smaller from the larger", ["sub_multi"]
    value = staticmethod(lambda a, b: a - b if a > b else None)
    combine = staticmethod(lambda t, a, b: teacher.sub_any(t, a, b))


class Product(Cards):
    """The two shapes the course multiplies: up to four digits by one digit, and two digits by two digits."""
    id, op, word, sizes, skills = "product", "mul", "multiply them", (4, 5), ["mul_1digit", "mul_2by2"]

    @staticmethod
    def value(a, b):
        if a < 10 or b < 2:
            return None
        if b < 10 or (a < 100 and 10 <= b < 100 and a >= b):
            return a * b
        return None
    combine = staticmethod(lambda t, a, b: teacher.multiply(t, a, b))


class Share(Cards):
    """Make a number from some cards and divide it by one other card; the quotient near the target. A divisor
    that leaves nothing over is rarely the one that lands nearest, so what is left over is a third metric
    pulling against the other two."""
    id, op, sizes, skills = "share", "div", (5, 6, 7), ["div_1digit"]

    @staticmethod
    def draw(r):
        cards = [r.randint(0, 9) for _ in range(r.choice([5, 6, 7]))]
        return {**{f"c{i + 1}": d for i, d in enumerate(cards)}, "target": r.randint(100, 2000)}

    @staticmethod
    def prompt(g):
        return f"Make a number from some of the cards and divide it by one other card. Get the answer as close to {g['target']:,} as you can, using each card once."

    @classmethod
    def box(cls, g):
        """As Cards.box; a remainder of 9 (above any a digit divisor leaves) counts nothing, and the fewest cards
        is 3 (a two-digit number and its divisor)."""
        return [*({**m, "ideal": 3} if m["id"] == "cards" else m for m in Cards.box(g)),
                {"id": "left", "name": "left over", "worst": 9, "ideal": 0}]

    @classmethod
    def solutions(cls, g):
        cards = cls.cards(g)
        out = []
        for a, pa in _numbers(range(len(cards)), cards, len(cards) - 1):
            if len(pa) < 2:
                continue
            for j in range(len(cards)):
                if j in pa or cards[j] < 2:
                    continue
                q, rem = divmod(a, cards[j])
                out.append(((abs(q - g["target"]), len(pa) + 1, rem), pa, (j,)))
        return out

    @classmethod
    def solve(cls, g, pa, pb):
        t = teacher.Trace(dict(g))
        j = pb[0]
        a = teacher.compose(t, [t.g(f"c{i + 1}") for i in pa], "the number made from the cards")
        t.charts.pop(a.ref, None)     # written into the chart before the division, as in Cards.solve
        q, rem = teacher.divide(t, a, t.g(f"c{j + 1}"))
        teacher.ans(t, [q, rem], f"{a.value:,} ÷ {t.givens[f'c{j + 1}']} is {q.value:,} with {rem.value} left over")
        return t


FAMILIES = [Sum, Difference, Product, Share]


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


def gate_commits(F, dag, items):
    """The most commits a gate item of the family's own skills takes (M4): the DAG nodes whose taught method
    the family's operation is (the family's `skills`), so the puzzle is compared with the skill problem it
    contains. A skill is read from the DAG, never from which units a candidate happens to use: a node whose
    components the puzzle uses all but one of (column addition without a column of zeros) is still the skill
    the puzzle performs, and comparing by full containment found none and admitted every candidate."""
    nodes = {n["id"]: n for n in dag["nodes"]}
    best = 0
    for k in F.skills:
        if k not in nodes:
            sys.exit(f"family {F.id}: its skill {k} is not a node of the DAG")
        for g in nodes[k]["gate"]:
            if g in items:
                best = max(best, len(items[g]["script"]))
    return best


def main():
    dag = json.loads((ROOT / "content/grade4/dag.json").read_text())
    items = json.loads((ROOT / "interfaces/src/grade4/items.json").read_text())["items"]
    base = set(dag["base"])
    out_dir = PROC / "puzzles"
    out_dir.mkdir(exist_ok=True)
    for p in out_dir.glob("*.json"):
        p.unlink()
    routes = {}
    for F in FAMILIES:
        r = random.Random(f"{SEED}-{F.id}")
        admitted = []
        tally = {"drawn": 0, "M1": 0, "M2": 0, "M3": 0, "M4": 0}
        for _ in range(CANDIDATES):
            g = F.draw(r)
            tally["drawn"] += 1
            if g is None:
                continue
            box = F.box(g)
            worst = [m["worst"] for m in box]
            sols = [s for s in F.solutions(g) if all(x < w for x, w in zip(s[0], worst))]
            # M1, open-ended: more than one solution reaches the goal
            if len(sols) < 2:
                continue
            tally["M1"] += 1
            pts = {}
            for s in sols:
                pts.setdefault(s[0], []).append(s)
            nd = front(pts)
            # M2, the metrics trade off: a front of at least two points
            if len(nd) < 2:
                continue
            tally["M2"] += 1
            # M3, a trick to find: the front is a small share of all solutions (the guess-rate test read for
            # puzzles; G14's bound for items, note 116 §5 "Thresholds")
            share = sum(len(pts[p]) for p in nd) / len(sols)
            if share >= 0.02:
                continue
            tally["M3"] += 1
            # the worked solution of the front point with the fewest commits, and of the nearest one
            traces = {p: F.solve(g, *pts[p][0][1:]) for p in nd}
            shortest = min(len(t.steps) for t in traces.values())
            # the work the puzzle's full bonus asks for: one solution at every curated front point (B_p reaches
            # B̄_p only at the curated gap, game/src/core/puzzles.ts), each by its shortest worked solution
            work = sum(min(len(F.solve(g, *x[1:]).steps) for x in pts[p][:8]) for p in nd)
            units = {s["rule"] for t in traces.values() for s in t.steps} - base
            # M4, more involved than a skill problem (note 116 §4): the work the full bonus asks for takes more
            # commits than the gate item of the skill it performs. Not the shortest front solution alone: the
            # trade-off M2 asks for puts a cheap solution at one end of every front, so that reading refuses
            # every puzzle M2 admits, as the run of 2026-12-03 found (sum: 3 admitted by M3, 0 by M4)
            gc = gate_commits(F, dag, items)
            if work <= gc:
                continue
            tally["M4"] += 1
            admitted.append({"givens": g, "box": box, "front": nd, "solutions": len(sols), "share": share,
                             "shortest": shortest, "work": work, "gate": gc, "traces": traces, "units": sorted(units),
                             "opens": opening_of(units, dag)})
        if not admitted:
            # a family is admitted when its candidates pass M1 to M4 (note 116 §5): this one is not
            print(F.id, tally, "no candidate passes M1 to M4: the family is not admitted")
            continue
        pick = min(admitted, key=lambda x: (x["opens"], x["share"]))
        best = min(pick["front"])     # the nearest front point: the intended solution shown by the guide
        # The puzzle offers every rule some solution needs, so no solution is refused for want of a move: the
        # stored solutions are the intended one and, greedily, ones that add rules until every solution's rules
        # are covered (compileItem offers the rules of the stored solutions)
        g = pick["givens"]
        # one trace per distinct pair of operand values: the method, so the rules, depend only on the values
        every = list({tuple(g[f"c{i + 1}"] for i in s[1]) + (None,) + tuple(g[f"c{i + 1}"] for i in s[2]): s for s in F.solutions(g)}.values())
        every = [F.solve(g, *s[1:]) for s in every]
        need = set().union(*({s["rule"] for s in t.steps} for t in every))
        stored = [pick["traces"][best]]
        have = {s["rule"] for s in stored[0].steps}
        while have < need:
            t = max(every, key=lambda t: (len({s["rule"] for s in t.steps} - have), -len(t.steps)))
            stored.append(t)
            have |= {s["rule"] for s in t.steps}
        for t in stored:
            if t.answer != [f"step:{t.steps[-1]['id']}"]:
                sys.exit(f"{F.id}: the trace does not end with the answer")
        pick["units"] = sorted(need - base)
        pick["opens"] = opening_of(need - base, dag)
        # each commit's template language, by the record's own function (tools/record.py commits), as the
        # instances stage writes it for stored instances
        rec_t = json.loads((PROC / "translation.json").read_text())
        R = {k: {x for lo, hi in v for x in range(lo, hi + 1)} for k, v in rec_t["results"].items()}
        types = {k: t for k, t in rec_t["types"].items() if t.get("template")}
        prob = {"id": f"puzzle:{F.id}", "family": f"puzzle:{F.id}", "givens": g,
                "traces": [{"method": "taught", "answer": t.answer[0], "steps": t.steps} for t in stored]}
        occ = RC.contexts_of([prob])
        missing = sorted(k for k in occ if k not in types)
        if missing:
            sys.exit(f"{F.id}: the record selects no template for {', '.join(missing)}")
        # the layout: a puzzle whose solutions write numbers into the place-value chart (pv.split) is laid out on
        # one, derived from its stored solutions by the subject's chart module as a lesson family's is (note 79
        # §2.2; note 101 Rules K and C″); otherwise its pieces lie on the rack
        steps = [t.steps for t in stored]
        layout = {"layout_id": "rack"}
        if any(st["rule"] == CH.SPLIT for ts in steps for st in ts):
            ct = CH.Tally()
            ct.add(steps)
            d = ct.derive()
            chart, rows = RC._chart_record(d)
            layout = {"layout_id": "chart", "chart": chart, "rows": rows, "keys": d["keys"], "tray": RC.TRAY,
                      "places": [{k: list(v) for k, v in pl.items()} for pl in CH.place_of(steps, d["keys"])],
                      "written": [[st["id"] for st in ts if st["rule"] == CH.SPLIT] for ts in steps]}
        commits = RC.commits(occ, types, R, {**rec_t["families"], prob["family"]: layout}).get(prob["id"], {})
        values = {json.dumps(v) for v in g.values()} | {json.dumps(s["result"]) for t in stored for s in t.steps}
        # ε of note 85 §1: the gap of the finest step a solution can show, one unit on the box's longest side
        bounds = pick["box"]
        eps = min(1 / (m["worst"] - m["ideal"]) for m in bounds)
        rec = {"id": F.id, "family": f"puzzle:{F.id}", "op": F.op, "prompt": F.prompt(pick["givens"]), "givens": pick["givens"],
               "traces": [{"method": "taught" if i == 0 else f"another solution {i}", "answer": t.answer[0], "steps": t.steps} for i, t in enumerate(stored)],
               "metrics": bounds, "curated": [list(p) for p in pick["front"]], "epsilon": eps,
               "commits": commits, "sorts": {v: C.sorts_of(P, json.loads(v)) for v in sorted(values)},
               "units": pick["units"], "opens": pick["opens"], "layout": layout,
               "measures": {"candidates": tally, "admitted": len(admitted), "solutions": pick["solutions"],
                            "front": len(pick["front"]), "share_on_front": round(pick["share"], 5),
                            "shortest_commits": pick["shortest"], "front_work_commits": pick["work"], "gate_commits": pick["gate"]}}
        (out_dir / f"{F.id}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
        # a solution no stored worked solution takes, off the front, for the game's test that any valid route
        # solves the puzzle and is scored by what it made (interfaces/src/grade4/puzzles.test.ts)
        firsts = {json.dumps([st["rule"], st["inputs"]]) for t in stored for st in t.steps[:2]}
        other = next(x for x in F.solutions(g) if all(a < w for a, w in zip(x[0], [m["worst"] for m in bounds]))
                     and x[0] not in pick["front"] and len(x[1]) > 1 and json.dumps(["pv.compose", [f"given:c{i + 1}" for i in x[1]]]) not in firsts)
        routes[F.id] = {"scores": list(other[0]), "steps": F.solve(g, *other[1:]).steps}
        print(F.id, tally, "admitted", len(admitted), "chosen opens after", pick["opens"], "lessons", "front", pick["front"],
              "share", round(pick["share"], 4), "front work", pick["work"], "vs gate", pick["gate"])
    (ROOT / "interfaces/src/grade4/puzzles.test.routes.json").write_text(json.dumps(routes, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
