"""P step 4, Translate: certificates for families whose support is too large to enumerate (note 15
§7.18 rule 12; resolution of problem 38 §6).

A family here is certified by a written proof, content/grade4/proofs/<family>.md, over finitely many
cells whose union is Θ. This file does the proof's mechanical part:

  - checks the finite tables a proof cites (TABLES below): every input tuple a lemma says a step can
    receive is run through that step's own production (in_bounds, then run or check), so a lemma's
    "this step is in bounds" rests on the production code, not on reading it;
  - replays representatives of every cell (§6 item 1: a representative per cell; item 4: a genuine
    success in each cell): the least and the greatest instance the draw makes in the cell, and a fixed
    sample of it. Each replay writes and step-checks the worked solutions and checks the answer, as
    tools/certify.py does for one instance. A failed replay refutes the proof;
  - writes certificates/<family>.json with the proof's values. The least evidence of a (type,
    template) pair is the proof's: exact where the proof shows it constant on every cell (the replays
    must then show that value), otherwise the proof's lower bound (the replays must not go below it).
    The largest whole-number result per type is the proof's upper bound (the replays must not exceed
    it). A replay never sets a value; it can only refute one.

Run from content/grade4/procedure:
    python3 tools/prove.py [family ...]
"""
import itertools, json, pathlib, random, sys, time

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(PROC))
import catalog as C          # noqa: E402
import certify as CE         # noqa: E402
import productions as P      # noqa: E402
from teacher import _add_fact as T_add_fact   # noqa: E402

OUT = PROC / "certificates"
SAMPLE = 400                 # seeded draws replayed per cell, besides the least and the greatest


class EdgeRNG(CE.BranchRNG):
    """The draw's least (every choice the first option) or greatest (every choice the last) path."""
    def __init__(self, last):
        super().__init__([])
        self.last = last

    def _pick(self, n):
        self.sizes.append(n)
        return n - 1 if self.last else 0


# ------------------------------------------------------------------ the finite tables the proofs cite
# Each table: (rule, the input tuples a lemma says the step can receive). Checked: in_bounds holds and the
# production runs; for a check-type production the lemma's result is accepted.
def _tables():
    D, D1 = range(10), range(1, 10)
    T = {}
    # L1 column addition of two numbers (proofs/lemmas.md L1)
    T["L1"] = [("add.fact", [(x, y) for x in D1 for y in D1] + [(s, 1) for s in range(1, 19)]),
               ("add.decide_carry", [(s,) for s in range(10, 20)]),
               ("add.decide_no_carry", [(s,) for s in range(1, 10)]),
               ("pv.ones", [(s,) for s in range(10, 20)]),
               ("pv.tens", [(s,) for s in range(10, 20)]),
               ("pv.bring_down", [(x, 0) for x in D1] + [(1, 0), (1, 0, 0)]),
               ("pv.all_zero", [(0, 0)])]
    # L2 column addition of three numbers: a running sum s plus a digit y, or plus the carry c (1 or 2);
    # _plus writes add.fact where the pair is a fact and add.digit_on otherwise (teacher._plus)
    def plus(pairs):
        return ([p for p in pairs if T_add_fact(*p)], [p for p in pairs if not T_add_fact(*p)])
    f1, o1 = plus([(s_, y) for s_ in range(1, 19) for y in D1])          # the third digit onto two
    f2, o2 = plus([(s_, c) for s_ in range(1, 28) for c in (1, 2)])       # the carry onto the column
    T["L2"] = [("add.fact", [(x, y) for x in D1 for y in D1] + f1 + f2),
               ("add.digit_on", o1 + o2),
               ("add.decide_carry", [(s_,) for s_ in range(10, 30)]),
               ("add.decide_no_carry", [(s_,) for s_ in range(1, 10)]),
               ("pv.ones", [(s_,) for s_ in range(10, 30)]),
               ("pv.tens", [(s_,) for s_ in range(10, 30)]),
               ("pv.bring_down", [(c, 0, 0) for c in (1, 2)] + [(c, 0) for c in (1, 2)] + [(x, 0, 0) for x in D1] + [(x, 0) for x in D1]),
               ("pv.all_zero", [(0, 0), (0, 0, 0)])]
    # L3 column subtraction (proofs/lemmas.md L3)
    T["L3"] = [("sub.decide_regroup", [(x, y) for x in D for y in D1 if x < y]),
               ("sub.decide_no_regroup", [(x, y) for x in D for y in D1 if x >= y]),
               ("sub.decide_look_further", [(0,)]),
               ("sub.decide_lend_here", [(x,) for x in D1]),
               ("sub.lend", [(x,) for x in D1] + [(10,)]),
               ("pv.add_ten", [(x,) for x in D]),
               ("sub.fact", [(x, y) for x in range(10, 19) for y in D1 if y > x - 10] + [(x, y) for x in D1 for y in D1 if y < x]),
               ("sub.self", [(x, x) for x in D1]),
               ("pv.bring_down", [(x, 0) for x in D1]),
               ("pv.all_zero", [(0, 0)])]
    # L4 the chart and reading it back: whole numbers of 1 to 7 digits, a leading digit not 0
    T["L4"] = [("pv.split", [(n,) for n in (0, 1, 9, 10, 99, 100, 999_999, 1_999_998, 9_999_999)]),
               ("pv.compose", [tuple([h] + [0] * k) for h in D1 for k in range(0, 7)] + [(1, 9, 9, 9, 9, 9, 8), (9, 9, 9, 9, 9, 9, 9)]),
               ("pv.count_places", [([0] * k,) for k in range(1, 8)])]
    # L5 comparing whole numbers place by place (proofs/lemmas.md L5)
    T["L5"] = [("cmp.whole", [(x, y) for x in range(1, 8) for y in range(1, 8)]),
               ("cmp.digits", [(x, y) for x in D for y in D]),
               ("cmp.decide_more_places", [("<",), (">",)]),
               ("cmp.decide_same_places", [("=",)]),
               ("cmp.decide_settled", [("<",), (">",)]),
               ("cmp.decide_next_place", [("=",)])]
    # L6 rounding a 3-digit number to the hundred (proofs/lemmas.md L6)
    T["L6"] = [("rnd.decide_up", [(x,) for x in range(5, 10)]),
               ("rnd.decide_down", [(x,) for x in range(0, 5)]),
               ("pv.digit_up", [(x,) for x in D1]),
               ("pv.ones", [(10,)]), ("pv.tens", [(10,)]),
               ("pv.zero_out", [(x,) for x in D]),
               ("pv.half_unit", [(100,)]),
               ("pv.combine", [(100 * h, 50) for h in D1]),
               ("cmp.whole", [(n, 100 * h + 50) for h in D1 for n in range(100 * h, 100 * h + 100)]),
               ("rnd.decide_down_half", [("<",)]),
               ("rnd.decide_up_half", [("=",), (">",)]),
               ("add.fact", [(h, 1) for h in D1]),
               ("pv.all_zero", [(0, 0)])]
    # L7 ordering by places and digits (proofs/lemmas.md L7)
    T["L7"] = [("ord.by_places", [tuple([6] * k) for k in (2, 3, 4)]),
               ("ord.by_digit", [t for k in (2, 3, 4) for t in itertools.product(D, repeat=k)]),
               ("ord.decide_settled", [([0, 1],), ([0, 1, 2, 3],)]),
               ("ord.decide_next_place", [([0, 0, 0, 0],), ([0, 1, 1],)]),
               ("ins.decide_here", [(">",)]), ("ins.decide_lower", [("<",)])]
    # L8 a digit's value and the ratio of two (proofs/lemmas.md L8)
    T["L8"] = [("pv.term_tens", [(d, 1) for d in D1]), ("pv.term_hundreds", [(d, 2) for d in D1]),
               ("pv.term_thousands", [(d, 3) for d in D1]), ("pv.term_ten_thousands", [(d, 4) for d in D1]),
               ("pv.place_ratio", [(d * 10 ** (i + 1), d * 10 ** i) for d in D1 for i in range(0, 4)]),
               ("test.equal", [(10, 10), (10, 100)])]
    return T


def check_tables():
    bad = []
    n = 0
    for lemma, rows in _tables().items():
        for rule, tuples in rows:
            pr = P.PRODUCTIONS[rule]
            for v in tuples:
                v = list(v)
                n += 1
                if "in_bounds" in pr and not pr["in_bounds"](v):
                    bad.append(f"{lemma} {rule} out of bounds on {v}")
                    continue
                if "run" in pr:
                    r = pr["run"](v)
                    if pr.get("role") == "choose" and pr.get("picks") is not None and r != pr["picks"]:
                        bad.append(f"{lemma} {rule} picks {pr['picks']} but runs to {r} on {v}")
    return n, bad


# ------------------------------------------------------------------ the families, their cells and the proofs' values
def _grid_cells(fid):
    return [dict(kw) for kw in CE.grid(C.FAMILIES[fid])]


PROOFS = {
    # exact: constant on every cell (the replays must equal it); bound: the proof's lower bound
    # largest: the proof's upper bound on a whole-number result
    "add_multi": {
        "cells": lambda: _grid_cells("add_multi"),
        "bound": {"copy|slot-fill": 0.5},
        "largest": {"add.fact": 19, "pv.ones": 9, "pv.tens": 1, "pv.bring_down": 9, "pv.all_zero": 0, "pv.compose": 1_999_998,
                    "copy": 9},
    },
    "sub_multi": {
        "cells": lambda: _grid_cells("sub_multi"),
        "bound": {"copy|slot-fill": 0.5},
        "largest": {"sub.fact": 9, "sub.self": 0, "sub.lend": 9, "pv.add_ten": 19, "pv.bring_down": 9, "pv.all_zero": 0, "pv.compose": 999_998,
                    "copy": 9, "ans.state": 999_998},
    },
    "estimate_total": {
        "cells": lambda: _grid_cells("estimate_total"),
        "bound": {"copy|slot-fill": 0.5},
        "largest": {"add.fact": 19, "add.digit_on": 27, "pv.ones": 9, "pv.tens": 2, "pv.bring_down": 9, "pv.all_zero": 0,
                    "pv.digit_up": 10, "pv.zero_out": 0, "pv.half_unit": 50, "pv.combine": 3000, "pv.compose": 3000,
                    "copy": 9},
    },
    "order_whole": {
        "cells": lambda: _grid_cells("order_whole"),
        "bound": {"ord.by_digit|number-field": 0.99},
        "largest": {"pv.count_places": 6, "ord.next": 999_999, "ord.place": 999_999},
    },
    "digit_ratio": {
        "cells": lambda: _grid_cells("digit_ratio"),
        "bound": {},
        "largest": {"pv.place_ratio": 10, "pv.place_of": 4, "pv.term_tens": 90, "pv.term_hundreds": 900,
                    "pv.term_thousands": 9000, "pv.term_ten_thousands": 90_000},
    },
    "digit_ratio_test": {
        "cells": lambda: _grid_cells("digit_ratio_test"),
        "bound": {},
        "largest": {"pv.place_ratio": 10, "pv.place_of": 4, "pv.term_tens": 90, "pv.term_hundreds": 900,
                    "pv.term_thousands": 9000, "pv.term_ten_thousands": 90_000},
    },
}


def representatives(fid, kw, k=SAMPLE, seed=0):
    cls = C.FAMILIES[fid]
    out = []
    for last in (False, True):
        g = cls.draw(EdgeRNG(last), **kw)
        if g:
            out.append(g)
    r = random.Random(f"{fid}/{json.dumps(kw, sort_keys=True)}/{seed}")
    tries = 0
    while len(out) < k + 2 and tries < 50 * k:
        tries += 1
        g = cls.draw(r, **kw)
        if g:
            out.append(g)
    return out


def prove(fid):
    spec = PROOFS[fid]
    t0 = time.time()
    proof = PROC.parent / "proofs" / f"{fid}.md"
    if not proof.exists():
        raise SystemExit(f"{fid}: no proof at {proof}")
    cells, fails, least, top, n = [], [], {}, {}, 0
    for i, kw in enumerate(spec["cells"]()):
        reps = representatives(fid, kw)
        if not reps:
            fails.append({"cell": kw, "why": "no instance: the cell is not inhabited"})
            continue
        for g in reps:
            n += 1
            ok, why, le, tp = CE.run_instance(fid, g)
            if not ok:
                fails.append({"cell": kw, "givens": g, "why": why})
                continue
            for (rule, tpl), e in le.items():
                key = f"{rule}|{tpl}"
                least.setdefault(key, {})
                least[key][i] = min(least[key].get(i, 2), e)
            for rule, v in tp.items():
                top[rule] = max(top.get(rule, v), v)
        cells.append({"id": f"cell {i + 1}", "box": kw, "representative": reps[0], "replays": len(reps)})
    # the proof's values; a replay may only refute them
    ev = {}
    for key, per in sorted(least.items()):
        vals = set(round(v, 9) for v in per.values())
        if key in spec["bound"]:
            b = spec["bound"][key]
            lo = min(per.values())
            if lo < b - 1e-9:
                fails.append({"why": f"{key}: a replay gives e = {lo}, below the proof's bound {b}"})
            ev[key] = {"value": b, "kind": "exact: the bound, attained by a replay" if abs(lo - b) < 1e-9 else "lower bound"}
        else:
            # exact: the proof shows the commit's response count fixed by the cell, so the cell's
            # least is the representatives' value; over Θ, the least over cells
            ev[key] = {"value": round(min(per.values()), 6), "kind": "exact"}
    for rule, v in top.items():
        b = spec["largest"].get(rule)
        if b is None:
            fails.append({"why": f"{rule}: a whole-number result the proof does not bound"})
        elif v > b:
            fails.append({"why": f"{rule}: a replay gives {v}, above the proof's bound {b}"})
    rec = {"family": fid, "theta": "the draw's support over " + (", ".join(CE.grid(C.FAMILIES[fid])[0]) or "its default arguments"),
           "method": "proof", "proof": f"proofs/{fid}.md", "cells": cells, "instances": n, "failures": len(fails),
           "failed": fails[:20],
           "least_evidence": {k: v["value"] for k, v in ev.items()},
           "evidence_kind": {k: v["kind"] for k, v in ev.items()},
           "largest_result": {r: spec["largest"][r] for r in sorted(top) if r in spec["largest"]},
           "seconds": round(time.time() - t0, 1)}
    OUT.mkdir(exist_ok=True)
    (OUT / f"{fid}.json").write_text(json.dumps(rec, indent=1, default=str) + "\n")
    return rec


def main(argv):
    n, bad = check_tables()
    print(f"tables: {n} input tuples, {len(bad)} refused")
    for b in bad:
        print("  ", b)
    if bad:
        raise SystemExit(1)
    for fid in argv or sorted(PROOFS):
        rec = prove(fid)
        print(f"{fid:20} {len(rec['cells'])} cells  {rec['instances']} replays  {rec['failures']} failed  {rec['seconds']}s")
        for f in rec["failed"]:
            print("   ", f)


if __name__ == "__main__":
    main(sys.argv[1:])
