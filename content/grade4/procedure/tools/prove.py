"""P step 4, Translate: certificates for families whose support is too large to enumerate (note 15
§7.18 rule 12; resolution of problem 38 §6).

A family here is certified by a written proof, content/grade4/proofs/<family>.md, over finitely many
cells whose union is Θ. This file does the proof's mechanical part:

  - checks the finite tables a proof cites (TABLES below): every input tuple a lemma says a step can
    receive is run through that step's own production (in_bounds, then run or check), so a lemma's
    "this step is in bounds" rests on the production code, not on reading it;
  - replays representatives of every cell (§6 item 1: a representative per cell; item 4: a genuine
    success in each cell): the draw's first and last choice paths in the cell, and a fixed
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
import chart as CH           # noqa: E402
import productions as P      # noqa: E402
import translate as TR       # noqa: E402
from teacher import _add_fact as T_add_fact, disjoint as TC_disjoint   # noqa: E402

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
               ("add.decide_carry", [(s,) for s in range(1, 10)]),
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
               ("add.decide_carry", [(s_,) for s_ in range(1, 10)]),
               ("pv.ones", [(s_,) for s_ in range(10, 30)]),
               ("pv.tens", [(s_,) for s_ in range(10, 30)]),
               ("pv.bring_down", [(c, 0, 0, 0) for c in (1, 2)] + [(c, 0, 0) for c in (1, 2)] + [(c, 0) for c in (1, 2)]
                + [(x, 0, 0) for x in D1] + [(x, 0) for x in D1]),
               ("pv.all_zero", [(0, 0), (0, 0, 0)])]
    # L3 column subtraction (proofs/lemmas.md L3)
    T["L3"] = [("sub.decide_no_regroup", [(x, y) for x in D for y in D1 if x < y]),
               ("sub.decide_no_regroup", [(x, y) for x in D for y in D1 if x >= y]),
               ("sub.decide_lend_here", [(0,)]),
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
               ("cmp.decide_more_places", [("=",)]),
               ("cmp.decide_next_place", [("<",), (">",)]),
               ("cmp.decide_next_place", [("=",)])]
    # L6 rounding a 3-digit number to the hundred (proofs/lemmas.md L6)
    T["L6"] = [("rnd.decide_down", [(x,) for x in range(5, 10)]),
               ("rnd.decide_down", [(x,) for x in range(0, 5)]),
               ("pv.digit_up", [(x,) for x in D1]),
               ("pv.ones", [(10,)]), ("pv.tens", [(10,)]),
               ("pv.zero_out", [(x,) for x in D]),
               ("pv.half_unit", [(100,)]),
               ("pv.combine", [(100 * h, 50) for h in D1]),
               ("cmp.whole", [(n, 100 * h + 50) for h in D1 for n in range(100 * h, 100 * h + 100)]),
               ("rnd.decide_down_half", [("<",)]),
               ("rnd.decide_down_half", [("=",), (">",)]),
               ("add.fact", [(h, 1) for h in D1]),
               ("pv.all_zero", [(0, 0)])]
    # L7 ordering by places and digits (proofs/lemmas.md L7)
    T["L7"] = [("ord.by_places", [tuple([6] * k) for k in (2, 3, 4)]),
               ("ord.by_digit", [t for k in (2, 3, 4) for t in itertools.product(D, repeat=k)]),
               ("ord.decide_next_place", [(list(r),) for k in (2, 3, 4) for r in itertools.permutations(range(k))]),
               ("ord.decide_next_place", [(r,) for k in (2, 3, 4) for r in map(list, itertools.product(range(k), repeat=k))
                                          if len(set(r)) < k and set(r) == set(range(len(set(r))))]),
               ("ord.next", [(1, 2, [0, 1]), (1, 2, 3, [0, 1, 2]), (5, 6, 7, 8, [0, 0, 0, 0], [3, 2, 1, 0])]),
               ("ord.place", [(1, 2, "<"), (3, 2, ">"), (1, 2, 5, "<", "<"), (3, 2, 5, "<", ">"), (6, 2, 5, ">"),
                             (1, 2, 5, 7, "<", "<", "<"), (3, 2, 5, 7, "<", "<", ">"), (6, 2, 5, 7, "<", ">")]),
               ("ins.decide_here", [(">",)]), ("ins.decide_here", [("<",)])]
    # L8 a digit's value and the ratio of two (proofs/lemmas.md L8)
    T["L8"] = [("pv.term_tens", [(d, 1) for d in D1]), ("pv.term_hundreds", [(d, 2) for d in D1]),
               ("pv.term_thousands", [(d, 3) for d in D1]), ("pv.term_ten_thousands", [(d, 4) for d in D1]),
               ("pv.place_ratio", [(d * 10 ** (i + 1), d * 10 ** i) for d in D1 for i in range(0, 4)]),
               ("test.equal", [(10, 10), (10, 100)])]
    # L9 the nearest option (proofs/closest_left.md, proofs/dec_closest.md)
    T["L9"] = [("cmp.whole", [(0, 0), (0, 1000), (1000, 0), (1000, 1000), (950, 0), (100, 899)]),
               ("dist.decide_from_candidate", [(">",), ("<",), ("=",)]),
               ("cmp.decide_keep", [("<",)]), ("cmp.decide_keep", [(">",), ("=",)]),
               ("frac.cmp_like", [(a, 100, b, 100) for a in (0, 1, 98, 99) for b in (0, 1, 98, 99)]),
               ("dec.read", [(f"0.{v:02d}",) for v in range(1, 100)]),
               ("sub.self", [(x, x) for x in (1, 100, 899, 1000)]),
               ("pv.combine", [(a, b) for a in range(50, 500) for b in range(50, 500) if a + b <= 899 and TC_disjoint([a, b])])]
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


# ------------------------------------------------------------------ which cell a sampled problem is in
# Each returns the cell (the draw's arguments) whose support contains the instance, or None. The test is the
# draw's own definition read off the givens; the sampled problem must then be exactly what the draw writes
# for those numbers (cls.finish), so a told story must match word for word.
def _nd(x):
    return len(str(x)) if isinstance(x, int) and x > 0 else None


def _in_add_multi(g):
    a, b = g["a"], g["b"]
    if _nd(a) in range(3, 7) and _nd(b) in range(3, 7):
        return {"a_digits": _nd(a), "b_digits": _nd(b)}, {"a": a, "b": b}


def _in_sub_multi(g):
    a, b = g["a"], g["b"]
    if not (isinstance(a, int) and isinstance(b, int) and a > b):
        return None
    for x, y in ((a, b), (b, a)):
        if _nd(x) in range(4, 7) and _nd(y) in range(3, 6):
            return {"a_digits": _nd(x), "b_digits": _nd(y)}, {"a": a, "b": b}


def _in_estimate_total(g):
    ns = g["nums"]
    if g.get("unit") == 100 and len(ns) in (2, 3) and all(isinstance(n, int) and 100 <= n <= 999 for n in ns):
        return {"terms": len(ns)}, {"nums": ns, "unit": 100}


def _in_order_whole(g):
    xs = [g[k] for k in "abcd"]
    if len(set(xs)) != 4 or any(_nd(x) != 6 for x in xs):
        return None
    for base in xs:
        rest = sorted(x - base for x in xs if x != base)
        ok = (any(d in [i * 1000 for i in range(1, 10)] for d in rest) and any(d in [j * 10 for j in range(1, 10)] for d in rest)
              and any(d in [-k * 10000 for k in range(1, 10)] for d in rest))
        if ok and sorted(rest) == sorted(set(rest)):
            return {"digits": 6}, dict(g)


def _in_digit_ratio(g):
    a, b, d = g["a"], g["b"], g["digit"]
    if not (isinstance(d, int) and 1 <= d <= 9 and _nd(a) == _nd(b) and _nd(a) in (4, 5)):
        return None
    sa, sb = str(a)[::-1], str(b)[::-1]
    if sa.count(str(d)) == 1 and sb.count(str(d)) == 1 and sb.index(str(d)) == sa.index(str(d)) + 1:
        return {"digits": _nd(a)}, {"a": a, "b": b, "digit": d}


def _in_dec_closest(g):
    try:
        xs = [int(v.partition(".")[2]) for v in [g["x"], *g["cands"]]]
    except (AttributeError, ValueError, KeyError):
        return None
    if len(xs) == 4 and len(set(xs)) == 4 and all(1 <= v <= 99 for v in xs) and len({abs(v - xs[0]) for v in xs[1:]}) == 3:
        return {}, {"x": f"0.{xs[0]:02d}", "cands": [f"0.{v:02d}" for v in xs[1:]]}


def _in_closest_left(g):
    gl, d1, d2, cs = g["goal"], g["done1"], g["done2"], g["cands"]
    if not (300 <= gl <= 999 and 50 <= d1 <= gl // 2 and 50 <= d2 <= gl // 2 and gl - d1 - d2 >= 100):
        return None
    x = gl - d1 - d2
    near = (x + 25) // 50 * 50
    if cs not in [[max(0, near - 50 * j) + 50 * i for i in range(4)] for j in range(4)]:
        return None
    ds = sorted(abs(c - x) for c in cs)
    if ds[0] < ds[1]:
        return {}, {"goal": gl, "done1": d1, "done2": d2, "cands": cs}


def _in_digit_ratio_test(g):
    m = _in_digit_ratio(g)
    if m and g.get("ratio") in (10, 100):
        return m[0], {**m[1], "ratio": g["ratio"]}



def _in_compare_whole_test(g):
    a, b = g["a"], g["b"]
    if _nd(a) in range(4, 7) and _nd(a) == _nd(b) and a != b and g["op"] in ("<", ">"):
        return {"digits": _nd(a)}, dict(g)


_NAMES = None


def _in_words_compare_test(g):
    global _NAMES
    if _NAMES is None:
        _NAMES = {P._words(n): n for n in range(10_000, 100_000)}
    n, b = _NAMES.get(g["words"]), g["b"]
    if n is not None and _nd(b) == 5 and n != b and g["op"] in ("<", ">"):
        return {}, dict(g)


def _rng(a, b):
    return set(range(a, b + 1))


def _mult(k, a, b):
    """The multiples of k from a to b."""
    return set(range(a, b + 1, k))


PROOFS = {
    # exact: constant on every cell (the replays must equal it); bound: the proof's lower bound
    # largest: the proof's upper bound on a whole-number result
    "add_multi": {
        "cells": lambda: _grid_cells("add_multi"),
        "member": _in_add_multi,
        "types": ['add.decide_carry', 'add.fact', 'copy', 'pv.all_zero', 'pv.bring_down', 'pv.compose', 'pv.ones', 'pv.split', 'pv.tens'],
        "bound": {"copy|slot-fill": 0.5},
        "largest": {"add.fact": 19, "pv.ones": 9, "pv.tens": 1, "pv.bring_down": 9, "pv.all_zero": 0, "pv.compose": 1_999_998,
                    "copy": 9},
        # note 78 §7.1: the results per type (proofs/add_multi.md, "Results and chart")
        "results": {"add.fact": _rng(2, 19), "copy": _rng(0, 9), "pv.all_zero": {0}, "pv.bring_down": _rng(1, 9), "pv.compose": _rng(200, 1_999_998), "pv.ones": _rng(0, 9), "pv.tens": {1}},
        # note 79 §2.2: the chart the proof states (proofs/add_multi.md, "Results and chart")
        "chart": {"given_rows": 2, "columns": 7, "rows": {"0|add.fact|0": "working", "0|pv.all_zero|0": "answer", "0|pv.bring_down|0": "answer", "0|pv.ones|0": "answer", "1|add.fact|0": "working", "1|add.fact|1": "working", "1|pv.all_zero|0": "answer", "1|pv.bring_down|0": "answer", "1|pv.ones|0": "answer", "1|pv.tens|0": "carry", "2|add.fact|0": "working", "2|add.fact|1": "working", "2|pv.all_zero|0": "answer", "2|pv.bring_down|0": "answer", "2|pv.ones|0": "answer", "2|pv.tens|0": "carry", "3|add.fact|0": "working", "3|add.fact|1": "working", "3|copy|0": "answer", "3|pv.all_zero|0": "answer", "3|pv.bring_down|0": "answer", "3|pv.ones|0": "answer", "3|pv.tens|0": "carry", "4|add.fact|0": "working", "4|add.fact|1": "working", "4|copy|0": "answer", "4|pv.all_zero|0": "answer", "4|pv.bring_down|0": "answer", "4|pv.ones|0": "answer", "4|pv.tens|0": "carry", "5|add.fact|0": "working", "5|add.fact|1": "working", "5|copy|0": "answer", "5|pv.ones|0": "answer", "5|pv.tens|0": "carry", "6|copy|0": "answer", "6|pv.tens|0": "carry"}, "cells": {"0|answer": 1, "0|working": 1, "1|answer": 1, "1|carry": 1, "1|working": 2, "2|answer": 1, "2|carry": 1, "2|working": 2, "3|answer": 1, "3|carry": 1, "3|working": 2, "4|answer": 1, "4|carry": 1, "4|working": 2, "5|answer": 1, "5|carry": 1, "5|working": 2, "6|answer": 1, "6|carry": 1}},
    },
    "sub_multi": {
        "cells": lambda: _grid_cells("sub_multi"),
        "member": _in_sub_multi,
        "types": ['ans.state', 'copy', 'pv.add_ten', 'pv.all_zero', 'pv.bring_down', 'pv.compose', 'pv.split', 'sub.decide_lend_here', 'sub.decide_no_regroup', 'sub.fact', 'sub.lend', 'sub.self'],
        "bound": {"copy|slot-fill": 0.5},
        "largest": {"sub.fact": 9, "sub.self": 0, "sub.lend": 9, "pv.add_ten": 19, "pv.bring_down": 9, "pv.all_zero": 0, "pv.compose": 999_998,
                    "copy": 9, "ans.state": 999_998},
        # note 78 §7.1: the results per type (proofs/sub_multi.md, "Results and chart")
        "results": {"ans.state": _rng(0, 999_998), "copy": _rng(0, 9), "pv.add_ten": _rng(10, 18), "pv.all_zero": {0}, "pv.bring_down": _rng(1, 9), "pv.compose": _rng(0, 999_998), "sub.fact": _rng(1, 9), "sub.lend": _rng(0, 9), "sub.self": {0}},
        # note 79 §2.2: the chart the proof states (proofs/sub_multi.md, "Results and chart")
        "chart": {"given_rows": 2, "columns": 6, "rows": {"0|ans.state|0": "working", "0|pv.add_ten|0": "regroup", "0|pv.all_zero|0": "answer", "0|pv.bring_down|0": "answer", "0|sub.fact|0": "working", "0|sub.self|0": "answer", "1|pv.add_ten|0": "regroup", "1|pv.all_zero|0": "answer", "1|pv.bring_down|0": "answer", "1|sub.fact|0": "answer", "1|sub.lend|0": "regroup", "1|sub.self|0": "working", "2|pv.add_ten|0": "regroup", "2|pv.all_zero|0": "answer", "2|pv.bring_down|0": "answer", "2|sub.fact|0": "answer", "2|sub.lend|0": "regroup", "2|sub.self|0": "working", "3|copy|0": "answer", "3|pv.add_ten|0": "regroup", "3|pv.all_zero|0": "working", "3|pv.bring_down|0": "answer", "3|sub.fact|0": "answer", "3|sub.lend|0": "regroup", "3|sub.self|0": "working", "4|copy|0": "answer", "4|pv.add_ten|0": "regroup", "4|sub.fact|0": "answer", "4|sub.lend|0": "regroup", "4|sub.self|0": "working", "5|copy|0": "answer", "5|sub.lend|0": "regroup"}, "cells": {"0|answer": 1, "0|regroup": 1, "0|working": 2, "1|answer": 1, "1|regroup": 2, "1|working": 1, "2|answer": 1, "2|regroup": 2, "2|working": 1, "3|answer": 1, "3|regroup": 2, "3|working": 1, "4|answer": 1, "4|regroup": 2, "4|working": 1, "5|answer": 1, "5|regroup": 1}},
    },
    "estimate_total": {
        "cells": lambda: _grid_cells("estimate_total"),
        "member": _in_estimate_total,
        "types": ['add.decide_carry', 'add.digit_on', 'add.fact', 'cmp.whole', 'copy', 'pv.all_zero', 'pv.bring_down', 'pv.combine', 'pv.compose', 'pv.digit_up', 'pv.half_unit', 'pv.ones', 'pv.split', 'pv.tens', 'pv.zero_out', 'rel.join', 'rnd.decide_down', 'rnd.decide_down_half', 'rnd.meth_digit', 'rnd.meth_halfway'],
        "bound": {"copy|slot-fill": 0.5},
        "largest": {"add.fact": 19, "add.digit_on": 27, "pv.ones": 9, "pv.tens": 2, "pv.bring_down": 9, "pv.all_zero": 0,
                    "pv.digit_up": 10, "pv.zero_out": 0, "pv.half_unit": 50, "pv.combine": 3000, "pv.compose": 3000,
                    "copy": 9},
        # note 78 §7.1: the results per type (proofs/estimate_total.md, "Results and chart")
        "results": {"add.digit_on": _rng(20, 27), "add.fact": _rng(2, 19), "copy": _rng(0, 9), "pv.all_zero": {0}, "pv.bring_down": _rng(1, 9), "pv.combine": _mult(50, 100, 3000), "pv.compose": _mult(100, 100, 3000), "pv.digit_up": _rng(1, 10), "pv.half_unit": {50}, "pv.ones": _rng(0, 9), "pv.tens": {1, 2}, "pv.zero_out": {0}},
        # note 79 §2.2: the chart the proof states (proofs/estimate_total.md, "Results and chart")
        "chart": {"keys": "instance", "given_rows": 7, "columns": 4, "rows": {"0|pv.all_zero|0": "answer", "0|pv.all_zero|1": "answer", "0|pv.all_zero|2": "answer", "0|pv.all_zero|3": "answer", "0|pv.all_zero|4": "answer", "0|pv.all_zero|5": "answer", "0|pv.all_zero|6": "answer", "0|pv.all_zero|7": "answer", "0|pv.all_zero|8": "answer", "0|pv.all_zero|9": "answer", "0|pv.all_zero|10": "answer", "0|pv.zero_out|0": "answer", "0|pv.zero_out|1": "answer", "0|pv.zero_out|2": "answer", "1|pv.all_zero|0": "answer", "1|pv.all_zero|1": "answer", "1|pv.all_zero|2": "answer", "1|pv.all_zero|3": "answer", "1|pv.all_zero|4": "answer", "1|pv.all_zero|5": "answer", "1|pv.all_zero|6": "answer", "1|pv.all_zero|7": "answer", "1|pv.all_zero|8": "answer", "1|pv.all_zero|9": "answer", "1|pv.all_zero|10": "answer", "1|pv.zero_out|0": "answer", "1|pv.zero_out|1": "answer", "1|pv.zero_out|2": "answer", "2|add.digit_on|0": "working", "2|add.digit_on|1": "working", "2|add.digit_on|2": "working", "2|add.digit_on|3": "working", "2|add.digit_on|4": "working", "2|add.digit_on|5": "working", "2|add.digit_on|6": "working", "2|add.digit_on|7": "working", "2|add.fact|0": "working", "2|add.fact|1": "working", "2|add.fact|2": "working", "2|add.fact|3": "working", "2|add.fact|4": "working", "2|add.fact|5": "working", "2|add.fact|6": "working", "2|add.fact|7": "working", "2|add.fact|8": "working", "2|add.fact|9": "working", "2|add.fact|10": "working", "2|add.fact|11": "working", "2|add.fact|12": "working", "2|add.fact|13": "working", "2|add.fact|14": "working", "2|add.fact|15": "working", "2|add.fact|16": "working", "2|add.fact|17": "working", "2|add.fact|18": "working", "2|copy|0": "answer", "2|copy|1": "answer", "2|copy|2": "answer", "2|pv.all_zero|0": "answer", "2|pv.all_zero|1": "answer", "2|pv.all_zero|2": "answer", "2|pv.all_zero|3": "answer", "2|pv.all_zero|4": "answer", "2|pv.all_zero|5": "answer", "2|pv.all_zero|6": "answer", "2|pv.all_zero|7": "answer", "2|pv.bring_down|0": "answer", "2|pv.bring_down|1": "answer", "2|pv.bring_down|2": "answer", "2|pv.bring_down|3": "answer", "2|pv.bring_down|4": "answer", "2|pv.bring_down|5": "answer", "2|pv.bring_down|6": "answer", "2|pv.bring_down|7": "answer", "2|pv.digit_up|0": "working", "2|pv.digit_up|1": "working", "2|pv.digit_up|2": "working", "2|pv.ones|0": "answer", "2|pv.ones|1": "answer", "2|pv.ones|2": "answer", "2|pv.ones|3": "answer", "2|pv.ones|4": "answer", "2|pv.ones|5": "answer", "2|pv.ones|6": "answer", "2|pv.ones|7": "answer", "2|pv.ones|8": "answer", "2|pv.ones|9": "answer", "3|add.fact|0": "working", "3|add.fact|1": "answer", "3|add.fact|2": "working", "3|add.fact|3": "answer", "3|add.fact|4": "working", "3|add.fact|5": "answer", "3|add.fact|6": "working", "3|add.fact|7": "answer", "3|add.fact|8": "working", "3|add.fact|9": "answer", "3|add.fact|10": "working", "3|add.fact|11": "answer", "3|add.fact|12": "working", "3|add.fact|13": "answer", "3|add.fact|14": "working", "3|add.fact|15": "answer", "3|copy|0": "answer", "3|copy|1": "answer", "3|copy|2": "answer", "3|copy|3": "answer", "3|copy|4": "answer", "3|copy|5": "answer", "3|copy|6": "answer", "3|copy|7": "answer", "3|copy|8": "answer", "3|pv.tens|0": "carry", "3|pv.tens|1": "carry", "3|pv.tens|2": "carry", "3|pv.tens|3": "carry", "3|pv.tens|4": "carry", "3|pv.tens|5": "carry", "3|pv.tens|6": "carry", "3|pv.tens|7": "carry", "3|pv.tens|8": "carry", "3|pv.tens|9": "carry"}, "cells": {"0|answer": 7, "1|answer": 7, "2|answer": 7, "2|working": 5, "3|answer": 4, "3|carry": 3, "3|working": 1}},
    },
    "compare_whole_test": {
        "cells": lambda: _grid_cells("compare_whole_test"),
        "member": _in_compare_whole_test,
        "types": ['cmp.decide_next_place', 'cmp.decide_more_places', 'cmp.digits', 'cmp.whole', 'pv.count_places', 'pv.split', 'test.relation'],
        "bound": {},
        "largest": {"pv.count_places": 6},
        # note 78 §7.1: the results per type (proofs/compare_whole_test.md, "Results and chart")
        "results": {"pv.count_places": _rng(4, 6)},
        # note 79 §2.2: the chart the proof states (proofs/compare_whole_test.md, "Results and chart")
        "chart": {"given_rows": 2, "columns": 6, "rows": {}, "cells": {}},
    },
    "words_compare_test": {
        "cells": lambda: _grid_cells("words_compare_test"),
        "member": _in_words_compare_test,
        "types": ['cmp.decide_next_place', 'cmp.decide_more_places', 'cmp.digits', 'cmp.whole', 'name.periods', 'name.read', 'pv.combine', 'pv.count_places', 'pv.split', 'pv.term_thousands', 'test.relation'],
        # "ten thousand" has one gap between its words, so its gap-drop has no wrong response (e = 0, the
        # least over Θ); the second witness is the longest name
        "witnesses": [{"words": "ten thousand", "op": "<", "b": 10001}, {"words": "ninety-nine thousand, nine hundred ninety-nine", "op": ">", "b": 99998}],
        "attained": {"name.periods|gap-drop": 0.0, "name.periods|word-field": 0.5},
        "bound": {},
        "largest": {"pv.count_places": 5, "name.read": 999, "pv.term_thousands": 99_000, "pv.combine": 99_999},
        # note 78 §7.1: the results per type (proofs/words_compare_test.md, "Results and chart")
        "results": {"name.read": _rng(1, 999), "pv.combine": _rng(10_000, 99_999), "pv.count_places": {5}, "pv.term_thousands": _mult(1000, 10_000, 99_000)},
        # note 79 §2.2: the chart the proof states (proofs/words_compare_test.md, "Results and chart")
        "chart": {"given_rows": 2, "columns": 5, "rows": {}, "cells": {}},
    },
    "order_whole": {
        "cells": lambda: _grid_cells("order_whole"),
        "member": _in_order_whole,
        "types": ['ans.state', 'cmp.decide_next_place', 'cmp.decide_more_places', 'cmp.digits', 'cmp.whole', 'ins.decide_here', 'ord.by_digit', 'ord.by_places', 'ord.decide_next_place', 'ord.meth_insert', 'ord.meth_line_up', 'ord.next', 'ord.place', 'pv.count_places', 'pv.split'],
        "bound": {"ord.by_digit|number-field": 0.99},
        "largest": {"pv.count_places": 6, "ord.next": 999_999, "ord.place": 3},
        # note 78 §7.1: the results per type (proofs/order_whole.md, "Results and chart")
        "results": {"ord.next": _rng(100_000, 999_999), "ord.place": _rng(0, 3), "pv.count_places": {6}},
        # note 79 §2.2: the chart the proof states (proofs/order_whole.md, "Results and chart")
        "chart": {"given_rows": 4, "columns": 6, "rows": {}, "cells": {}},
    },
    "dec_closest": {
        "cells": lambda: _grid_cells("dec_closest"),
        "member": _in_dec_closest,
        "types": ['ans.state', 'cmp.decide_keep', 'copy', 'dec.read', 'dist.decide_from_candidate', 'frac.cmp_like', 'pv.add_ten', 'pv.all_zero', 'pv.bring_down', 'pv.compose', 'pv.split', 'sub.decide_lend_here', 'sub.decide_no_regroup', 'sub.fact', 'sub.lend', 'sub.self'],
        "witnesses": [{"x": "0.50", "cands": ["0.10", "0.20", "0.31"]}],
        "bound": {"copy|slot-fill": 0.5, "pv.split|chart-field": 0.9},
        "largest": {"sub.fact": 18, "sub.self": 0, "sub.lend": 9, "pv.add_ten": 19, "pv.bring_down": 9, "pv.all_zero": 0,
                    "pv.compose": 98, "copy": 9},
        # note 78 §7.1: the results per type (proofs/dec_closest.md, "Results and chart")
        "results": {"copy": _rng(0, 9), "pv.add_ten": _rng(10, 18), "pv.all_zero": {0}, "pv.bring_down": _rng(1, 9), "pv.compose": _rng(0, 98), "sub.fact": _rng(1, 18), "sub.lend": _rng(0, 9), "sub.self": {0}},
        # note 79 §2.2: the chart the proof states (proofs/dec_closest.md, "Results and chart")
        "chart": {"given_rows": 6, "columns": 2, "rows": {"0|pv.add_ten|0": "regroup", "0|pv.add_ten|1": "regroup", "0|pv.add_ten|2": "regroup", "0|pv.all_zero|0": "answer", "0|pv.all_zero|1": "answer", "0|pv.bring_down|0": "working", "0|pv.bring_down|1": "working", "0|pv.bring_down|2": "working", "0|sub.fact|0": "working", "0|sub.fact|1": "working", "0|sub.fact|2": "working", "0|sub.self|0": "answer", "0|sub.self|1": "answer", "1|copy|0": "answer", "1|copy|1": "answer", "1|copy|2": "answer", "1|sub.fact|0": "answer", "1|sub.fact|1": "answer", "1|sub.fact|2": "answer", "1|sub.lend|0": "regroup", "1|sub.lend|1": "regroup", "1|sub.lend|2": "regroup", "1|sub.self|0": "working", "1|sub.self|1": "working", "1|sub.self|2": "working"}, "cells": {"0|answer": 2, "0|regroup": 3, "0|working": 3, "1|answer": 3, "1|regroup": 3, "1|working": 3}},
    },
    "closest_left": {
        "cells": lambda: _grid_cells("closest_left"),
        "member": _in_closest_left,

        "types": ['add.decide_carry', 'add.fact', 'ans.state', 'cmp.decide_keep', 'cmp.decide_more_places', 'cmp.whole', 'copy', 'dist.decide_from_candidate', 'meth.add_known_first', 'meth.subtract_each', 'pv.add_ten', 'pv.all_zero', 'pv.bring_down', 'pv.combine', 'pv.compose', 'pv.count_places', 'pv.ones', 'pv.split', 'pv.tens', 'rel.missing_part', 'sub.decide_lend_here', 'sub.decide_no_regroup', 'sub.fact', 'sub.lend', 'sub.self'],
        "witnesses": [{"goal": 999, "done1": 50, "done2": 50, "cands": [900, 950, 1000, 1050]}, {"goal": 500, "done1": 100, "done2": 100, "cands": [200, 250, 300, 350]}],
        "bound": {"copy|slot-fill": 0.5, "pv.split|chart-field": 0.9},
        "largest": {"add.fact": 19, "pv.ones": 9, "pv.tens": 1, "pv.bring_down": 9, "pv.all_zero": 0, "sub.fact": 9, "sub.self": 0,
                    "sub.lend": 9, "pv.add_ten": 19, "copy": 9, "pv.count_places": 4, "pv.combine": 899, "pv.compose": 999,
                    "ans.state": 1050},
        # note 78 §7.1: the results per type (proofs/closest_left.md, "Results and chart")
        "results": {"add.fact": _rng(2, 19), "ans.state": _mult(50, 0, 1050), "copy": _rng(0, 9), "pv.add_ten": _rng(10, 18), "pv.all_zero": {0}, "pv.bring_down": _rng(1, 9), "pv.combine": _rng(0, 899), "pv.compose": _rng(0, 999), "pv.count_places": _rng(1, 4), "pv.ones": _rng(0, 9), "pv.tens": {1}, "sub.fact": _rng(1, 9), "sub.lend": _rng(0, 9), "sub.self": {0}},
        # note 79 §2.2: the chart the proof states (proofs/closest_left.md, "Results and chart")
        "chart": {"given_rows": 9, "columns": 4, "rows": {"0|add.fact|0": "working", "0|pv.add_ten|0": "regroup", "0|pv.add_ten|1": "regroup", "0|pv.add_ten|2": "regroup", "0|pv.add_ten|3": "regroup", "0|pv.add_ten|4": "regroup", "0|pv.add_ten|5": "regroup", "0|pv.all_zero|0": "working", "0|pv.all_zero|1": "answer", "0|pv.all_zero|2": "answer", "0|pv.all_zero|3": "answer", "0|pv.all_zero|4": "answer", "0|pv.all_zero|5": "answer", "0|pv.bring_down|0": "working", "0|pv.bring_down|1": "working", "0|pv.bring_down|2": "working", "0|pv.bring_down|3": "working", "0|pv.bring_down|4": "working", "0|pv.ones|0": "answer", "0|sub.fact|0": "working", "0|sub.fact|1": "working", "0|sub.fact|2": "working", "0|sub.fact|3": "answer", "0|sub.fact|4": "answer", "0|sub.fact|5": "answer", "0|sub.self|0": "working", "1|add.fact|0": "working", "1|add.fact|1": "working", "1|copy|0": "answer", "1|pv.add_ten|0": "regroup", "1|pv.add_ten|1": "regroup", "1|pv.add_ten|2": "regroup", "1|pv.add_ten|3": "regroup", "1|pv.add_ten|4": "regroup", "1|pv.add_ten|5": "regroup", "1|pv.all_zero|0": "working", "1|pv.all_zero|1": "working", "1|pv.all_zero|2": "working", "1|pv.bring_down|0": "working", "1|pv.bring_down|1": "answer", "1|pv.bring_down|2": "answer", "1|pv.bring_down|3": "answer", "1|pv.ones|0": "answer", "1|pv.tens|0": "carry", "1|sub.fact|0": "working", "1|sub.fact|1": "answer", "1|sub.fact|2": "answer", "1|sub.fact|3": "answer", "1|sub.fact|4": "answer", "1|sub.fact|5": "answer", "1|sub.lend|0": "regroup", "1|sub.lend|1": "regroup", "1|sub.lend|2": "regroup", "1|sub.lend|3": "regroup", "1|sub.lend|4": "regroup", "1|sub.lend|5": "regroup", "1|sub.self|0": "working", "1|sub.self|1": "working", "1|sub.self|2": "working", "2|add.fact|0": "working", "2|add.fact|1": "answer", "2|copy|0": "working", "2|copy|1": "answer", "2|copy|2": "answer", "2|copy|3": "answer", "2|pv.add_ten|0": "regroup", "2|pv.add_ten|1": "regroup", "2|pv.tens|0": "carry", "2|sub.fact|0": "working", "2|sub.fact|1": "answer", "2|sub.fact|2": "answer", "2|sub.fact|3": "answer", "2|sub.lend|0": "regroup", "2|sub.lend|1": "regroup", "2|sub.lend|2": "regroup", "2|sub.lend|3": "regroup", "2|sub.lend|4": "regroup", "2|sub.lend|5": "regroup", "2|sub.self|0": "working", "2|sub.self|1": "working", "2|sub.self|2": "working", "2|sub.self|3": "working", "3|sub.lend|0": "regroup", "3|sub.lend|1": "regroup"}, "cells": {"0|answer": 5, "0|regroup": 6, "0|working": 6, "1|answer": 5, "1|carry": 1, "1|regroup": 12, "1|working": 7, "2|answer": 3, "2|carry": 1, "2|regroup": 7, "2|working": 6, "3|regroup": 2}},
    },
    "digit_ratio": {
        "cells": lambda: _grid_cells("digit_ratio"),
        "member": _in_digit_ratio,
        "types": ['pv.place_of', 'pv.place_ratio', 'pv.split', 'pv.term_hundreds', 'pv.term_ten_thousands', 'pv.term_tens', 'pv.term_thousands'],
        "bound": {},
        "largest": {"pv.place_ratio": 10, "pv.place_of": 4, "pv.term_tens": 90, "pv.term_hundreds": 900,
                    "pv.term_thousands": 9000, "pv.term_ten_thousands": 90_000},
        # note 78 §7.1: the results per type (proofs/digit_ratio.md, "Results and chart")
        "results": {"pv.place_of": _rng(0, 4), "pv.place_ratio": {10}, "pv.term_hundreds": _mult(100, 100, 900), "pv.term_ten_thousands": _mult(10_000, 10_000, 90_000), "pv.term_tens": _mult(10, 10, 90), "pv.term_thousands": _mult(1000, 1000, 9000)},
        # note 79 §2.2: the chart the proof states (proofs/digit_ratio.md, "Results and chart")
        "chart": {"given_rows": 2, "columns": 5, "rows": {}, "cells": {}},
    },
    "digit_ratio_test": {
        "cells": lambda: _grid_cells("digit_ratio_test"),
        "member": _in_digit_ratio_test,
        "types": ['pv.place_of', 'pv.place_ratio', 'pv.split', 'pv.term_hundreds', 'pv.term_ten_thousands', 'pv.term_tens', 'pv.term_thousands', 'test.equal'],
        "bound": {},
        "largest": {"pv.place_ratio": 10, "pv.place_of": 4, "pv.term_tens": 90, "pv.term_hundreds": 900,
                    "pv.term_thousands": 9000, "pv.term_ten_thousands": 90_000},
        # note 78 §7.1: the results per type (proofs/digit_ratio_test.md, "Results and chart")
        "results": {"pv.place_of": _rng(0, 4), "pv.place_ratio": {10}, "pv.term_hundreds": _mult(100, 100, 900), "pv.term_ten_thousands": _mult(10_000, 10_000, 90_000), "pv.term_tens": _mult(10, 10, 90), "pv.term_thousands": _mult(1000, 1000, 9000)},
        # note 79 §2.2: the chart the proof states (proofs/digit_ratio_test.md, "Results and chart")
        "chart": {"given_rows": 2, "columns": 5, "rows": {}, "cells": {}},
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
    proof = PROC.parent / "proofs" / f"{fid}.md"
    if not proof.exists():
        raise SystemExit(f"{fid}: no proof at {proof}")
    cls = C.FAMILIES[fid]
    cells, fails, least, top, seen, n = [], [], {}, {}, set(), 0
    bad_results = set()
    resp, chk_in, tally, bad_chart, inel, tpls, unbound = {}, {}, CH.Tally(), set(), {}, {}, {}
    sc = spec.get("chart") or {"given_rows": 0, "columns": 0, "rows": {}, "cells": {}}
    stated_rows, stated_cells = sc["rows"], sc["cells"]
    kind = sc.get("keys", "trace")              # note 101 Rule K: the proof states its family's kind of keys
    # the sampled problems and the proof's own witnesses: each must be an instance of a cell, and is replayed there
    bank, covered, placed = CE.bank_of(fid), 0, []
    for f in sorted((PROC / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        if q.get("family") != fid:
            continue
        m = spec["member"](CE.instance(q))
        if not m or CE.key(cls.finish(m[1])) != CE.key(CE.instance(q)):
            fails.append({"why": f"the sampled problem {q['id']} is not an instance of Θ: no cell contains it"})
            continue
        covered += 1
        placed.append((m[0], CE.instance(q)))
    for raw in spec.get("witnesses", []):
        g = cls.finish(raw)
        m = spec["member"](g)
        if not m:
            fails.append({"why": f"the proof's witness {raw} is not an instance of Θ"})
            continue
        placed.append((m[0], g))
    for i, kw in enumerate(spec["cells"]()):
        reps = representatives(fid, kw)
        if not reps:
            fails.append({"cell": kw, "why": "no instance: the cell is not inhabited"})
            continue
        mine = [g for c, g in placed if c == kw]
        for g in reps + mine:
            n += 1
            ok, why, le, tp, more = CE.run_instance(fid, g)
            if not ok:
                fails.append({"cell": kw, "givens": g, "why": why})
                continue
            for (rule, tpl), e in le.items():
                least.setdefault(f"{rule}|{tpl}", {}).setdefault(i, set()).add(round(e, 9))
                seen.add(rule)
            for (rule, tpl), e in more["least_unbound"].items():
                unbound.setdefault(f"{rule}|{tpl}", {}).setdefault(i, set()).add(round(e, 9))
            for k, v in more["responses"].items():
                resp.setdefault(k, set()).update(v)
            for k, v in more["check_inputs"].items():
                chk_in.setdefault(k, set()).update(v)
            for k, v in more["ineligible"].items():
                inel.setdefault(k, {"reason": v, "givens": g})
            for r, v in more["templates"].items():
                tpls[r] = tpls[r] & v if r in tpls else set(v)
            # note 79 §2.2: the proof states each key's row and the cells per column and row; a replay
            # refuses a product under a key the proof does not state, or more cells than it states
            # (under the proof's kind of keys; its cells by note 101's Rule C″ on the proof's rows)
            o = more["chart"].derive(kind)
            if o:
                tally.merge(more["chart"])
                for k in o["rows"]:
                    if k not in stated_rows:
                        bad_chart.add(f"{k}: a product under a key the proof does not state")
                for st in more["chart"].structs:
                    rws = {kk: stated_rows.get(CH.key_str(kk), "?") for t in CH.Tally._per(st, kind) for _, kk, _ in t}
                    n_, two = more["chart"].cells(kind, rws, st)
                    if two:
                        bad_chart.add("a commit whose worked solutions give it two rows (note 101 Rule C″)")
                    for (c, r), v in n_.items():
                        ck = f"{c}|{r}"
                        if v > stated_cells.get(ck, 0):
                            bad_chart.add(f"{ck}: {v} cells by Rule C″, more than the proof's {stated_cells.get(ck, 0)}")
                if o["given_rows"] > sc["given_rows"] or o["columns"] > sc["columns"]:
                    bad_chart.add(f"{o['given_rows']} given rows and {o['columns']} columns, beyond the proof's")
            for rule, v in tp.items():
                top[rule] = max(top.get(rule, max(v)), max(v))
                for x in v:
                    if x not in spec.get("results", {}).get(rule, ()):
                        bad_results.add((rule, x))
        cells.append({"id": f"cell {i + 1}", "box": kw, "representative": reps[0], "replays": len(reps) + len(mine)})
    # the step types: exactly those the proof names (a type it does not name is a gap in the proof; a type
    # it names but no replay shows has no witnessed value)
    for r in sorted(seen - set(spec["types"])):
        fails.append({"why": f"{r}: a step type the proof does not name"})
    for r in sorted(set(spec["types"]) - seen):
        fails.append({"why": f"{r}: no replay shows this step type; the proof needs a witness for it"})
    # the proof's values; a replay may only refute them
    ev = {}
    for key, per in sorted(least.items()):
        lo = min(min(v) for v in per.values())
        if key in spec.get("attained", {}):
            # exact over Θ: the proof shows no instance goes below the value and names a witness that reaches it
            b = spec["attained"][key]
            # under a ports pick's binding count (note 104 §6) the proof's least is the one without the count,
            # which the witness attains, and e is at least it (proofs/README.md lemma)
            bound = TR.CONVENTIONS["laws"][key.split("|", 1)[1]]["pick"]["binds"] == "ports" and key in unbound
            lo_u = min(min(v) for v in unbound[key].values()) if bound else lo
            if lo < b - 1e-9 or lo_u < b - 1e-9:
                fails.append({"why": f"{key}: a replay gives e = {min(lo, lo_u)}, below the proof's least {b}"})
            elif lo_u > b + 1e-9:
                fails.append({"why": f"{key}: no replay attains the proof's least {b} (least seen {lo_u}); the proof needs a witness"})
            ev[key] = {"value": CE.floor6(b), "kind": ("lower bound: the least without the binding count, attained by a witness "
                                                       "(proofs/README.md lemma)") if bound else "exact: the least over Θ, attained by a witness"}
        elif key in spec["bound"]:
            b = spec["bound"][key]
            if b < 0.5:
                fails.append({"why": f"{key}: a bound below 0.5 does not leave the selection unchanged (proofs/README.md)"})
            if lo < b - 1e-9:
                fails.append({"why": f"{key}: a replay gives e = {lo}, below the proof's bound {b}"})
            ev[key] = {"value": b, "kind": "exact: the bound, attained by a replay" if abs(lo - b) < 1e-9 else "lower bound"}
        elif TR.CONVENTIONS["laws"][key.split("|", 1)[1]]["pick"]["binds"] == "ports" and key in unbound:
            # a ports pick counts its bindings (note 104 §6), so e varies with the display. The proof shows the
            # least without the binding count fixed by its cell, with m constant over Θ, and by the lemma of
            # proofs/README.md ("The binding count only raises e") e is at least that: a lower bound
            ub = unbound[key]
            for i, v in ub.items():
                if len(v) > 1:
                    fails.append({"why": f"{key}: its least e without the binding count differs within cell {i + 1} ({sorted(v)}), so the proof must bound it"})
            b = min(min(v) for v in ub.values())
            if b < 0.5:
                fails.append({"why": f"{key}: a bound below 0.5 does not leave the selection unchanged (proofs/README.md)"})
            if lo < b - 1e-9:
                fails.append({"why": f"{key}: a replay gives e = {lo}, below the unbound least {b} the lemma bounds it by"})
            ev[key] = {"value": CE.floor6(b), "kind": "lower bound: the least without the binding count (proofs/README.md lemma)"}
        else:
            # exact: the proof shows each instance's least fixed by its cell; the replays of a cell must agree
            for i, v in per.items():
                if len(v) > 1:
                    fails.append({"why": f"{key}: its least e differs within cell {i + 1} ({sorted(v)}), so the proof must bound it"})
            ev[key] = {"value": CE.floor6(lo), "kind": "exact"}
    # R_T: the proof declares each type's whole-number results; a replay may only refute them (note 78 §7.1)
    if tally.structs and tally.keys_kind() != kind:
        bad_chart.add(f"the proof states {kind} keys, but Rule K over its replays gives {tally.keys_kind()} keys (note 101)")
    for k in sorted(tally.occ[kind]):
        st, ks = stated_rows.get(CH.key_str(k)), CH.key_str(k)
        if st == "answer" and tally.read[kind][k] < tally.occ[kind][k]:
            bad_chart.add(f"{ks}: stated in the answer row, but a replay's pv.compose does not read it")
        elif st is not None and st != "answer" and st != CH.FIXED_ROW.get(k[1], "working"):
            bad_chart.add(f"{ks}: stated in the {st} row, which chart.py's rows do not give it")
    for why in sorted(bad_chart):
        fails.append({"why": "chart: " + why})
    for rule, x in sorted(bad_results):
        fails.append({"why": f"{rule}: a replay gives {x}, a result the proof does not declare"})
    for rule in sorted(set(spec["largest"]) - set(spec.get("results", {}))):
        fails.append({"why": f"{rule}: the proof bounds its results but does not declare them (results)"})
    for rule, v in top.items():
        b = spec["largest"].get(rule)
        if b is None:
            fails.append({"why": f"{rule}: a whole-number result the proof does not bound"})
        elif v > b:
            fails.append({"why": f"{rule}: a replay gives {v}, above the proof's bound {b}"})
    rec = {"family": fid, "theta": "the draw's support over " + (", ".join(CE.grid(C.FAMILIES[fid])[0]) or "its default arguments"),
           "method": "proof", "proof": f"proofs/{fid}.md", "cells": cells, "instances": n, "bank": {"problems": len(bank), "covered": covered}, "failures": len(fails),
           "failed": fails[:20],
           "least_evidence": {k: v["value"] for k, v in ev.items()},
           "evidence_kind": {k: v["kind"] for k, v in ev.items()},
           "largest_result": dict(sorted(spec["largest"].items())),
           "results": {k: CE.runs(v) for k, v in sorted(spec.get("results", {}).items())},
           "responses": {f"{r}|{t}": sorted(v) for (r, t), v in sorted(resp.items())},
           "check_inputs": {k: [json.loads(x) for x in sorted(v)] for k, v in sorted(chk_in.items())},
           # as tools/certify.py writes them, over the replays (each cell's representatives and the bank's
           # instances): the pick law's failures (note 104 §6 step 5) and each type's templates that can commit
           # it at every replay (rule 7(d)). A replay is not all of the cell, so these are over the replays only
           "ineligible": dict(sorted(inel.items())),
           "templates": {r: sorted(v) for r, v in sorted(tpls.items())},
           # the proof's stated chart (note 79 §2.2), checked by the replays above
           "chart": ({"keys": kind, "given_rows": sc["given_rows"], "columns": sc["columns"], "rows": dict(sorted(sc["rows"].items())),
                      "cells": dict(sorted(sc["cells"].items()))} if sc["rows"] or sc["given_rows"] else None)}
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
        t0 = time.time()         # printed, never stored (the certificate is a function of its inputs)
        rec = prove(fid)
        print(f"{fid:20} {len(rec['cells'])} cells  {rec['instances']} replays  {rec['failures']} failed  {time.time() - t0:.1f}s")
        for f in rec["failed"]:
            print("   ", f)


if __name__ == "__main__":
    main(sys.argv[1:])
