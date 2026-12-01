"""Grade 4's monument puzzles (note 116; note 76 Prop. 8 and §5; note 95).

    python3 content/grade4/procedure/tools/puzzles.py

The procedure Anthony gave (2026-11-26, verbatim 910): after the DAG and its interfaces, make many candidate
puzzles, measure them, and keep the best and most distinct. Here, for each family:

  1. draw candidates (a seeded random draw of the family's givens);
  2. enumerate every solution of each candidate exactly and take its Pareto front inside the metrics' box;
  3. admit a candidate when it passes note 116 §4's M1 to M4, computed from that enumeration and from the
     worked solution of its shortest front point, written by the family's taught method (tools/teacher.py)
     and step-checked as it is written;
  4. choose the family's puzzle: the admitted candidate opening earliest on the reference path (note 95 P1),
     ties to the one whose best is rarest (M3). Two puzzles of one family use the same skills, so M5 keeps
     one per family.

Writes puzzles/<family>.json: the puzzle's givens, its worked solution (the intended solution, never the only
route: decision 2026-12-01 "Items are playgrounds"), its metrics and box, the curated front, ε, the sorts of
its values, and the measures. interfaces/src/grade4/puzzles.ts poses it with compileItem on the grade 4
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
import productions as P
import construct as C

# The family's draw is seeded so the stage reproduces its output.
SEED = 116
CANDIDATES = 300


def front(points):
    """The non-dominated points (every metric lower is better)."""
    return sorted(p for p in points if not any(q != p and all(a <= b for a, b in zip(q, p)) for q in points))


# ------------------------------------------------------------------ family: share it out
class Share:
    """Digit cards. Make a number from some of them and divide it by one other card, each card used once;
    bring the quotient as near the target as you can. Metrics: how far the quotient is from the target, how
    many cards are used, what is left over. A nearer quotient takes a longer number, and a divisor that
    leaves nothing over is rarely the one that lands nearest, so the three pull apart by construction."""
    id = "share"

    @staticmethod
    def prompt(g):
        return f"Make a number from some of the cards and divide it by one other card. Get the answer as close to {g['target']:,} as you can, using each card once."

    @staticmethod
    def draw(r):
        cards = [r.randint(0, 9) for _ in range(r.choice([5, 6, 7]))]
        return {**{f"c{i + 1}": d for i, d in enumerate(cards)}, "target": r.randint(100, 2000)}

    @staticmethod
    def cards(g):
        return [g[k] for k in sorted((k for k in g if k.startswith("c")), key=lambda k: int(k[1:]))]

    @staticmethod
    def box(g):
        """The reference (worst counted) and ideal points, metrics in order. A quotient more than a tenth of the
        target away counts nothing; one card more than there are, and a remainder of 9 (above any a digit
        divisor leaves), count nothing, so every solution counts on those two."""
        n = len(Share.cards(g))
        return [{"id": "distance", "name": "away from the target", "worst": g["target"] // 10 + 1, "ideal": 0},
                {"id": "cards", "name": "cards used", "worst": n + 1, "ideal": 3},
                {"id": "left", "name": "left over", "worst": 9, "ideal": 0}]

    @staticmethod
    def solutions(g):
        """Every solution: (scores, dividend card indices in order, divisor card index)."""
        cards = Share.cards(g)
        out = []
        for k in range(2, len(cards)):
            for idx in itertools.permutations(range(len(cards)), k):
                if cards[idx[0]] == 0:
                    continue
                a = int("".join(str(cards[i]) for i in idx))
                for j in range(len(cards)):
                    if j in idx or cards[j] < 2:
                        continue
                    q, rem = divmod(a, cards[j])
                    out.append(((abs(q - g["target"]), k + 1, rem), idx, j))
        return out

    @staticmethod
    def solve(g, idx, j):
        """The taught method on one solution: read the number off the cards, divide it place by place."""
        t = teacher.Trace(dict(g))
        a = teacher.compose(t, [t.g(f"c{i + 1}") for i in idx], "the number made from the cards")
        q, rem = teacher.divide(t, a, t.g(f"c{j + 1}"))
        teacher.ans(t, [q, rem], f"{a.value:,} ÷ {t.givens[f'c{j + 1}']} is {q.value:,} with {rem.value} left over")
        return t


FAMILIES = [Share]


def opening_of(units, dag, ref):
    """The return after the last node introducing one of the units is built (note 88 §4c)."""
    intro = {n["newUnit"]: n["id"] for n in dag["nodes"] if n.get("newUnit")}
    start = ref["starts"][0]
    at = dict(zip(start["order"], start["at"]))
    return 1 + max(at[intro[u]] for u in units)


def gate_commits(units, dag, items):
    """The most commits a gate item of a skill the puzzle uses takes: a composite node (no new unit of its
    own) all of whose components the puzzle uses (M4)."""
    best = 0
    for n in dag["nodes"]:
        if n.get("newUnit") or not set(n["components"]) <= units:
            continue
        for g in n["gate"]:
            if g in items:
                best = max(best, len(items[g]["script"]))
    return best


def main():
    dag = json.loads((ROOT / "content/grade4/dag.json").read_text())
    ref = json.loads((ROOT / "game/content/grade4/reference.json").read_text())
    items = json.loads((ROOT / "interfaces/src/grade4/items.json").read_text())["items"]
    base = set(dag["base"])
    out_dir = PROC / "puzzles"
    out_dir.mkdir(exist_ok=True)
    for p in out_dir.glob("*.json"):
        p.unlink()
    for F in FAMILIES:
        r = random.Random(f"{SEED}-{F.id}")
        admitted = []
        tally = {"drawn": 0, "M1": 0, "M2": 0, "M3": 0, "M4": 0}
        for _ in range(CANDIDATES):
            g = F.draw(r)
            tally["drawn"] += 1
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
            units = {s["rule"] for t in traces.values() for s in t.steps} - base
            # M4, more involved than a skill problem: the shortest front solution takes more commits than the
            # gate item of any skill it uses
            gc = gate_commits(units, dag, items)
            if shortest <= gc:
                continue
            tally["M4"] += 1
            admitted.append({"givens": g, "box": box, "front": nd, "solutions": len(sols), "share": share,
                             "shortest": shortest, "gate": gc, "traces": traces, "units": sorted(units),
                             "opens": opening_of(units, dag, ref)})
        if not admitted:
            sys.exit(f"family {F.id}: no candidate passes M1 to M4 ({tally})")
        pick = min(admitted, key=lambda x: (x["opens"], x["share"]))
        best = min(pick["front"])     # the nearest front point: the intended solution shown by the guide
        # The puzzle offers every rule some solution needs, so no solution is refused for want of a move: the
        # stored solutions are the intended one and, greedily, ones that add rules until every solution's rules
        # are covered (compileItem offers the rules of the stored solutions)
        g = pick["givens"]
        every = [F.solve(g, *s[1:]) for s in F.solutions(g)]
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
        pick["opens"] = opening_of(need - base, dag, ref)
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
        commits = RC.commits(occ, types, R, rec_t["families"]).get(prob["id"], {})
        values = {json.dumps(v) for v in g.values()} | {json.dumps(s["result"]) for t in stored for s in t.steps}
        # ε of note 85 §1: the gap of the finest step a solution can show, one unit on the box's longest side
        bounds = pick["box"]
        eps = min(1 / (m["worst"] - m["ideal"]) for m in bounds)
        rec = {"id": F.id, "family": f"puzzle:{F.id}", "prompt": F.prompt(pick["givens"]), "givens": pick["givens"],
               "traces": [{"method": "taught" if i == 0 else f"another solution {i}", "answer": t.answer[0], "steps": t.steps} for i, t in enumerate(stored)],
               "metrics": bounds, "curated": [list(p) for p in pick["front"]], "epsilon": eps,
               "commits": commits, "sorts": {v: C.sorts_of(P, json.loads(v)) for v in sorted(values)},
               "units": pick["units"], "opens": pick["opens"],
               "measures": {"candidates": tally, "admitted": len(admitted), "solutions": pick["solutions"],
                            "front": len(pick["front"]), "share_on_front": round(pick["share"], 5),
                            "shortest_commits": pick["shortest"], "gate_commits": pick["gate"]}}
        (out_dir / f"{F.id}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
        print(F.id, tally, "admitted", len(admitted), "chosen opens at return", pick["opens"], "front", pick["front"],
              "share", round(pick["share"], 4), "commits", pick["shortest"], "vs gate", pick["gate"])


if __name__ == "__main__":
    main()
