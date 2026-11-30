#!/usr/bin/env python3
"""Reproduce the computations of theory review 17 of note 111 (round 9, reader A).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-17-check.py [commit]

Reads git objects only for the quotes (default commit 448f944a: notes 111 and 109 at the end of
round 9). Implements round 9's leaves, plans and cases 1 to 7 on finite tables, independently of
the author's implementation (none is stored) and of reviews 15 and 16's scripts (only their
table data are copied).

Model. A table maps each option to {reading: tuple}; a reading is (f, m): f a region of the open
facts, m a value of a measured input (one value when there is none). feas[o] is the set of regions
where o meets every constraint row (default all).
  - Admissible on a set Q: at each reading of Q, o meets every row or no option does.
  - Pair kinds among admissible options: Pareto on the coordinates at each reading of Q.
  - Leaf(Q), as "Leaves" states: an act ('best': one undominated admissible class with one member;
    'cand': S out and C(S) one class), or holding of kind objective / input / infeasible; a held
    leaf that fits none of the three kinds is reported as 'none'.
  - Plans: every tree whose internal nodes are asks (any bipartition of Q's regions) or, where m is
    measurable, a measurement (one branch per value of m), and whose leaves are Leaf(cell). The
    outcome is the act at each reading (S where the leaf holds). Steps: asks and measurements on
    the longest branch.
  - Acts at a reading are compared feasibility first (one that meets every row is ahead of one that
    fails; two that fail are equal), then Pareto ("Exclusions").
  - Undominated outcomes, merged when equal, are the classes. "Landing X everywhere" (X admissible
    on all readings) is added as a plan with no step when its outcome is a class's (Cases, second
    paragraph).
  - Case: 1 if no option meets the rows at any reading; with one class, the fewest-step plans of
    it (a measurement first before an ask) give case 2 (root leaf 'best'), 3 (root leaf 'cand',
    or landing X), 4 (measurement first), 5 (ask first), 6 (root holds, objective), 7 (root holds,
    input); more than one class gives 6. Where the fewest-step plans give different cases the
    position is reported as ambiguous with every case they give.
Prints:
  0. every table of reviews 5 to 16 under round 9, beside what note 111 states;
  1. B1: holding against landing S, and against landing another tied member (cases 3 and 6/7);
  2. B2: held leaves of no kind, at the root and in the rows of a case-5 plan; searches;
  3. B3: the not-determined row with S out (the same position, the same ask);
  4. checks that hold: case-5 rows are the rule's own; the finest plan; several classes exist;
  5. the quotes the findings rest on.
"""
import itertools, collections, random, re, subprocess, sys
from functools import lru_cache

C = sys.argv[1] if len(sys.argv) > 1 else "448f944a"


def show(path, c=C):
    return subprocess.run(["git", "show", f"{c}:{path}"], capture_output=True, text=True, check=True).stdout


def pareto(a, b):
    ga = all(p >= q for p, q in zip(a, b))
    gb = all(q >= p for p, q in zip(a, b))
    return "eq" if ga and gb else "x" if ga else "y" if gb else "to"


def kind_over(cmps):
    s = set(cmps)
    if "to" in s:
        return "to"
    if "x" in s and "y" in s:
        return "unsep"
    return "xdom" if "x" in s else "ydom" if "y" in s else "tie"


class Table:
    STRICT_LAND = False   # True: landing X counts only where a tree plan of the class ends with X on every branch
    LENIENT_INPUT = False  # True: input kind wherever Q has more than one value of m

    def __init__(self, vals, feas=None, S="S", measurable=False):
        self.T = vals
        self.opts = list(vals)
        self.R = sorted(next(iter(vals.values())).keys())
        self.regions = sorted({r[0] for r in self.R})
        self.ms = sorted({r[1] for r in self.R})
        self.feas = {o: set(self.regions) for o in vals}
        for o, rg in (feas or {}).items():
            self.feas[o] = set(rg)
        self.S = S
        self.measurable = measurable
        self.memo = {}

    def ok(self, o, r):
        return r[0] in self.feas[o]

    def any_ok(self, r):
        return any(self.ok(o, r) for o in self.opts)

    def kind(self, x, y, Q):
        return kind_over([pareto(self.T[x][r], self.T[y][r]) for r in Q])

    # ---- Leaves ------------------------------------------------------------------------------
    def leaf(self, Q):
        Q = tuple(sorted(Q))
        if not any(self.any_ok(r) for r in Q):
            return ("hold", "infeasible")
        adm = [o for o in self.opts if all(self.ok(o, r) or not self.any_ok(r) for r in Q)]
        dom = {y for y in adm for x in adm if x != y and self.kind(x, y, Q) == "xdom"}
        classes = []
        for o in adm:
            if o in dom:
                continue
            for c in classes:
                if self.kind(c[0], o, Q) == "tie":
                    c.append(o)
                    break
            else:
                classes.append([o])
        S = self.S
        s_in = S in adm and S not in dom
        if len(classes) == 1 and len(classes[0]) == 1:
            return ("best", classes[0][0])
        if not s_in:
            cs = [c for c in classes if self.kind(c[0], S, Q) == "xdom"] if S in adm else classes
            if len(cs) == 1:
                return ("cand", cs[0][0], tuple(cs[0]))
            pool = cs
        else:
            pool = classes
        traded = any(self.kind(a[0], b[0], Q) == "to" for a, b in itertools.combinations(pool, 2))
        if traded:
            return ("hold", "objective")
        if s_in and any(S in c and len(c) > 1 for c in classes):
            return ("hold", "objective")
        if len(pool) >= 2 and (len({r[0] for r in Q}) == 1 or (self.LENIENT_INPUT and len({r[1] for r in Q}) > 1)):
            return ("hold", "input")
        return ("hold", "none")

    def act_of(self, lf):
        return self.S if lf[0] == "hold" else lf[1]

    # ---- comparing acts at a reading (feasibility first, then Pareto) --------------------------
    def cmp_at(self, a, b, r):
        fa, fb = self.ok(a, r), self.ok(b, r)
        if fa != fb:
            return "x" if fa else "y"
        if not fa:
            return "eq"
        return pareto(self.T[a][r], self.T[b][r])

    def cmp_out(self, A, B):
        return kind_over([self.cmp_at(A[r], B[r], r) for r in self.R if r in A])

    # ---- plans -------------------------------------------------------------------------------
    def splits(self, Q):
        regs = sorted({r[0] for r in Q})
        out = []
        for k in range(1, len(regs)):
            for a in itertools.combinations(regs, k):
                if regs[0] not in a:
                    continue
                A = tuple(r for r in Q if r[0] in a)
                B = tuple(r for r in Q if r[0] not in a)
                out.append(("ask", (A, B)))
        ms = sorted({r[1] for r in Q})
        if self.measurable and len(ms) > 1:
            out.append(("meas", tuple(tuple(r for r in Q if r[1] == m) for m in ms)))
        return out

    def plans(self, Q):
        """{outcome (frozenset of (reading, act)): (steps, first, tree)} keeping, per outcome,
        the fewest steps and, among them, a measurement first."""
        Q = tuple(sorted(Q))
        if Q in self.memo:
            return self.memo[Q]
        res = {}

        def put(out, steps, first, tree):
            cur = res.get(out)
            key = (steps, 0 if first in ("leaf",) else 1 if first == "meas" else 2)
            if cur is None or key < (cur[0], 0 if cur[1] == "leaf" else 1 if cur[1] == "meas" else 2):
                res[out] = (steps, first, tree)

        lf = self.leaf(Q)
        put(frozenset((r, self.act_of(lf)) for r in Q), 0, "leaf", ("leaf", Q, lf))
        for typ, cells in self.splits(Q):
            subs = [self.plans(c) for c in cells]
            for combo in itertools.product(*[list(s.items()) for s in subs]):
                out = frozenset().union(*[o for o, _ in combo])
                steps = 1 + max(v[0] for _, v in combo)
                put(out, steps, typ, (typ, cells, [v[2] for _, v in combo]))
        self.memo[Q] = res
        return res

    def run(self, Q=None):
        Q = tuple(sorted(Q or self.R))
        if not any(self.any_ok(r) for r in Q):
            return dict(case="1")
        P = self.plans(Q)
        outs = list(P)
        und = [o for o in outs if not any(self.cmp_out(dict(p), dict(o)) == "xdom" for p in outs if p != o)]
        classes = []
        for o in und:
            for c in classes:
                if self.cmp_out(dict(c[0]), dict(o)) == "tie":
                    c.append(o)
                    break
            else:
                classes.append([o])
        if len(classes) > 1:
            return dict(case="6", why="several classes", classes=classes, P=P)
        cl = classes[0]
        cands = []  # (steps, firstrank, label, tree)
        for o in cl:
            st, first, tree = P[o]
            cands.append((st, first, tree))
        # landing X everywhere, when its outcome is the class's
        rep = dict(cl[0])
        def leaves(tree):
            if tree[0] == "leaf":
                return [tree[2]]
            return [l for s in tree[2] for l in leaves(s)]
        ends = set()
        for o in cl:
            lv = leaves(P[o][2])
            if all(l[0] != "hold" for l in lv) and len({l[1] for l in lv}) == 1:
                ends.add(lv[0][1])
        for x in self.opts:
            if self.STRICT_LAND and x not in ends:
                continue
            if all(self.ok(x, r) or not self.any_ok(r) for r in Q):
                ox = {r: x for r in Q}
                if self.cmp_out(ox, rep) == "tie":
                    cands.append((0, "land", ("land", x)))
        m = min(c[0] for c in cands)
        best = [c for c in cands if c[0] == m]
        if any(c[1] == "meas" for c in best):
            best = [c for c in best if c[1] in ("meas", "leaf", "land")]
        cases = set()
        for st, first, tree in best:
            if first == "land":
                cases.add(("3", tree[1]))
            elif first == "meas":
                cases.add(("4", None))
            elif first == "ask":
                cases.add(("5", None))
            else:
                lf = tree[2]
                if lf[0] == "best":
                    cases.add(("2", lf[1]))
                elif lf[0] == "cand":
                    cases.add(("3", lf[2]))
                elif lf[1] == "objective":
                    cases.add(("6", None))
                elif lf[1] == "input":
                    cases.add(("7", None))
                else:
                    cases.add(("GAP:" + lf[1], None))
        # case 2 and case 3 landing the same X are reported as "2" (both land X; case 3 also restarts)
        cs = sorted({c for c, _ in cases})
        lands2 = {a for c, a in cases if c == "2"}
        if "2" in cs and "3" in cs and all((a if isinstance(a, str) else None) in lands2 or (not isinstance(a, str) and set(a) & lands2) for c, a in cases if c == "3"):
            cs = [c for c in cs if c != "3"]
        res = dict(case="/".join(cs), cases=cases, best=best, P=P, cl=cl)
        if len(cs) > 1:
            res["ambiguous"] = True
        return res


def t(d, R):
    return {k: dict(zip(R, v)) for k, v in d.items()}


F2 = [(0, 0), (1, 0)]
F3 = [(0, 0), (1, 0), (2, 0)]
F4 = [(0, 0), (1, 0), (2, 0), (3, 0)]
P4 = [(1, 1), (1, 2), (2, 1), (2, 2)]
EXC = lambda *o: {x: set() for x in o}


def tree_str(tb, tree):
    if tree[0] == "land":
        return f"land {tree[1]} everywhere"
    if tree[0] == "leaf":
        lf = tree[2]
        regs = sorted({r[0] for r in tree[1]})
        ms = sorted({r[1] for r in tree[1]})
        where = f"f{regs}" + (f" m{ms}" if len(tb.ms) > 1 else "")
        if lf[0] == "hold":
            return f"{where}: hold({lf[1]})"
        return f"{where}: {lf[1] if lf[0] == 'best' else 'one of ' + str(list(lf[2]))}"
    return f"{tree[0]}[" + "; ".join(tree_str(tb, s) for s in tree[2]) + "]"


def show_res(tb, res):
    s = "case " + res["case"]
    if res["case"] == "1":
        return s
    if res.get("why"):
        s += " (" + res["why"] + ": " + " | ".join(
            str(sorted((r[0], a) for r, a in c[0])) for c in res["classes"]) + ")"
        return s
    s += " via " + " || ".join(tree_str(tb, c[2]) for c in res["best"])
    return s


if __name__ == "__main__":
    print("0. Tables of reviews 5 to 16 under round 9 (note: what note 111 states)")
    tabs = [
        ("r5 2a", Table(t({"S": [(0,), (0,)], "A": [(2,), (1,)], "B": [(1,), (2,)], "D": [(3,), (-1,)]}, F2)), "5"),
        ("r5 2b", Table(t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, -1), (3, -1)]}, F2)), None),
        ("r6 B1 restart (S = X, Y)", Table(t({"S": [(2, 0)], "Y": [(0, 2)]}, [(0, 0)])), None),
        ("r6 B2 (S excluded)", Table(t({"S": [(9,)] * 3, "A": [(3,), (2,), (1,)], "B": [(1,), (3,), (2,)], "D": [(2,), (1,), (3,)]}, F3), EXC("S")), "5"),
        ("r6 B2 (S = 0 feasible, review 16's reading)", Table(t({"S": [(0,)] * 3, "A": [(3,), (2,), (1,)], "B": [(1,), (3,), (2,)], "D": [(2,), (1,), (3,)]}, F3)), "5"),
        ("r6 B3 all excluded", Table(t({"S": [(0, 0)], "X": [(2, 0)], "Y": [(0, 2)]}, [(0, 0)]), EXC("S", "X", "Y")), None),
        ("r7 T1", Table(t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(2, 2), (4, -1)]}, F2)), None),
        ("r7 T2", Table(t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 4), (-1, -1)], "E": [(5, 0), (-1, -1)]}, F2)), "5"),
        ("r8 2a", Table(t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2)), None),
        ("r8 2b", Table(t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 3), (3, -1)]}, F2)), "5"),
        ("r9 N1, m measurable", Table(t({"S": [(0,)] * 4, "A": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4), measurable=True), "4"),
        ("r9 N1, m not measurable", Table(t({"S": [(0,)] * 4, "A": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4)), "7"),
        ("r9 N2 (S dominated)", Table(t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, F2)), "5"),
        ("r9 N2 (S excluded)", Table(t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, F2), EXC("S")), "6"),
        ("r10 U1 (S in)", Table(t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2)), "5"),
        ("r10 U2 (S in)", Table(t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(1.5, 1.5), (2, 2)]}, F2)), "5"),
        ("r10 correlated, m measurable", Table(t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)]), measurable=True), "4"),
        ("r10 correlated, m not measurable", Table(t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)])), None),
        ("n105 r20 S, D, E", Table(t({"S": [(1, 0)], "D": [(2, 1)], "E": [(0, 3)]}, [(0, 0)])), "3"),
        ("n105 r20 restart (D as S)", Table(t({"S": [(2, 1)], "E": [(0, 3)]}, [(0, 0)])), "6"),
        ("r11 V1 (S in)", Table(t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 0), (3, 1.5)]}, F2)), "6"),
        ("r11 X1 (S dominated)", Table(t({"S": [(1, 1)] * 2, "A": [(3, 3), (2, 2)], "B": [(2, 2), (3, 3)], "D": [(4, 2), (0, 0)]}, F2)), "5"),
        ("r11 W1 (S in)", Table(t({"S": [(3,), (3,), (0,)], "B": [(2,), (1,), (5,)], "D": [(1,), (2,), (5,)]}, F3)), "5"),
        ("r11 B2 (m not measurable)", Table(t({"S": [(1,), (0,), (0,), (0,)], "A": [(0,), (0,), (0,), (1,)]}, [(0, 0), (0, 1), (1, 0), (1, 1)])), None),
        ("r12 B1 S-in example", Table(t({"S": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)], "D": [(1, 0), (1, 0)], "A": [(-1, -1), (-1, -1)]}, F2)), "6"),
        ("r12 W1 (S in)", Table(t({"S": [(1,), (1,)], "B": [(2,), (0,)], "D": [(0,), (2,)]}, F2)), "5"),
        ("r12 W2 (S dominated)", Table(t({"S": [(1,), (1,)], "X": [(3,), (1,)], "Y": [(0,), (3,)], "Z": [(1,), (2,)]}, F2)), "5"),
        ("r12 W3 (S in)", Table(t({"S": [(1,), (1,), (1,)], "B": [(2,), (0,), (1,)], "D": [(2,), (1,), (0,)]}, F3)), "5"),
        ("r13 B1 example", Table(t({"S": [(0,), (1,), (1,)], "B": [(1,), (1,), (0,)], "D": [(2,), (0,), (0,)]}, F3)), "5"),
        ("r13 asks traded off", Table(t({"S": [(0, 1), (1, 1), (0, 1)], "A": [(0, 0), (1, 2), (1, 1)], "B": [(1, 1), (2, 2), (0, 0)], "D": [(1, 2), (0, 0), (0, 0)]}, F3)), "5"),
        ("r13 B3 (f = f1)", Table(t({"S": [(1,), (0,), (1,)], "B": [(0,), (2,), (0,)]}, F3)), "5"),
        ("r13 B3 (P and Q)", Table(t({"S": [(1,)] * 4, "B": [(2,), (0,), (0,), (0,)]}, F4)), "5"),
        ("r13 B6 (A feasible where P)", Table(t({"S": [(0,), (0,)], "A": [(1,), (1,)]}, F2), {"A": {0}}), "5"),
        ("r13 E2 (case 3 tied, restart)", Table(t({"S": [(1,), (1,)], "X": [(2,), (2,)], "Y": [(2,), (2,)], "Z": [(3,), (0,)], "W": [(0,), (3,)]}, F2)), None),
        ("r14 Q1", Table(t({"S": [(0,), (1,), (0,)], "A": [(2,), (0,), (-1,)], "K": [(1,), (1.5,), (-1,)], "B": [(-1,), (2,), (2,)]}, F3)), "5"),
        ("r14 B4 split example", Table(t({"S": [(0,), (0,), (0,)], "A": [(0,), (0,), (0,)], "B": [(0,), (1,), (0,)], "D": [(1,), (0,), (1,)]}, F3)), "5"),
        ("r15 B1 example (S in)", Table(t({"S": [(1, 0), (1, 0)], "E": [(0, 1), (2, 2)]}, F2)), "5"),
        ("r15 B1 case-7 example", Table(t({"S": [(0,), (0,), (1,)], "B": [(0,), (1,), (0,)], "D": [(1,), (0,), (0,)]}, F3)), "5"),
        ("r15 B1 second-branch example", Table(t({"S": [(1, 1), (1, 2), (0, 0)], "A": [(2, 2), (2, 1), (2, 2)], "B": [(0, 0), (1, 2), (0, 2)], "D": [(2, 1), (1, 2), (0, 0)]}, F3), {"D": {0, 1}}), None),
        ("r15 B2 quantity, regions q<1.5, q=1.5, q>1.5 (S = 1.5, A = q)", Table(t({"S": [(1.5,)] * 3, "A": [(1,), (1.5,), (2,)]}, F3)), "5"),
        ("r16 B3 (S excluded, X feasible at f0 only)", Table(t({"S": [(0,), (0,)], "X": [(1,), (1,)]}, F2), {"S": set(), "X": {0}}), "3"),
        ("r16 B1 quantity (X = q on [0,2], Y = 1): q<1, q=1, q>1", Table(t({"S": [(1,)] * 3, "X": [(0.5,), (1,), (1.5,)]}, F3)), None),
    ]
    for name, tb, want in tabs:
        res = tb.run()
        flag = "" if want is None else ("  [note: " + want + (", agrees]" if res["case"] == want else ", DIFFERS]"))
        print(f"  {name}: {show_res(tb, res)}{flag}")
    X = tabs[33][1].T
    tb = Table({"S": X["X"], "Y": X["Y"], "Z": X["Z"], "W": X["W"]})
    print("  r13 E2 restart (X as S):", show_res(tb, tb.run()))

    print("\n   The same tables with holding preferred where landing S ties it (landing X only where a plan")
    print("   of the class ends with X on every branch) and a held leaf over several m read as input:")
    Table.STRICT_LAND, Table.LENIENT_INPUT = True, True
    for name, tb, want in tabs:
        tb.memo = {}
        res = tb.run()
        if want is not None and res["case"] != want:
            print(f"  {name}: {show_res(tb, res)}  [note: {want}, DIFFERS]")
    print("   (no line above: every stated case agrees under that reading)")
    Table.STRICT_LAND, Table.LENIENT_INPUT = False, False

    # ---------------------------------------------------------------------------------------------
    def leaves_of(tree):
        if tree[0] == "leaf":
            return [tree]
        if tree[0] == "land":
            return []
        return [l for s in tree[2] for l in leaves_of(s)]

    def finest(tb):
        Q = tuple(tb.R)
        cells = [tuple(r for r in Q if r[0] == g) for g in tb.regions]
        if tb.measurable:
            cells = [tuple(r for r in c if r[1] == m) for c in cells for m in tb.ms]
            cells = [c for c in cells if c]
        out = {}
        for c in cells:
            lf = tb.leaf(c)
            for r in c:
                out[r] = tb.act_of(lf)
        return out

    def search(name, gen):
        cnt = collections.Counter()
        ex = {}
        total = 0
        for tb in gen():
            total += 1
            res = tb.run()
            cnt["case " + res["case"]] += 1
            if res["case"] == "1":
                continue
            if res.get("ambiguous"):
                k = "ambiguous: " + res["case"]
                cnt[k] += 1
                ex.setdefault(k, tb)
                if any(c == "3" and a == tb.S for c, a in res["cases"]):
                    S_dom = tb.leaf(tuple(tb.R))
                    adm_S = all(tb.ok(tb.S, r) or not tb.any_ok(r) for r in tb.R)
                    k = "ambiguous with landing S everywhere among the fewest-step plans"
                    cnt[k] += 1
                    # is S dominated over all readings?
                    others = [o for o in tb.opts if o != tb.S and all(tb.ok(o, r) or not tb.any_ok(r) for r in tb.R)]
                    if adm_S and any(tb.kind(o, tb.S, tb.R) == "xdom" for o in others):
                        k = "  ... where S is dominated over all readings (case 3 would keep a dominated S)"
                        cnt[k] += 1
                        ex.setdefault(k, tb)
            if "GAP" in res["case"]:
                k = "a fewest-step plan is a held leaf of no kind at the root"
                cnt[k] += 1
                ex.setdefault(k, tb)
            if res["case"] == "5":
                for st, first, tree in res["best"]:
                    if first == "ask" and any(l[2][0] == "hold" and l[2][1] == "none" for l in leaves_of(tree)):
                        k = "case 5: a row of the plan holds with no kind (no route to name)"
                        cnt[k] += 1
                        ex.setdefault(k, tb)
                        break
                # rows against the rule run on each top-level cell
                st, first, tree = res["best"][0]
                if first == "ask":
                    for cell, sub in zip(tree[1], tree[2]):
                        sr = tb.run(cell)
                        if sub[0] == "leaf":
                            lf = sub[2]
                            want = {"best": {"2", "3"}, "cand": {"3"}}.get(lf[0], {"6", "7", "GAP:none"})
                        else:
                            want = {"5"} if sub[0] == "ask" else {"4"}
                        if not set(sr["case"].split("/")) & want:
                            cnt["case 5: a row differs from the rule run on its cell alone"] += 1
                            ex.setdefault("row", tb)
                    # with S in over all readings, the plan is at least as good as holding
                    adm_S = all(tb.ok(tb.S, r) or not tb.any_ok(r) for r in tb.R)
                    hold = {r: tb.S for r in tb.R}
                    out = dict(res["cl"][0])
                    if tb.cmp_out(out, hold) not in ("xdom",):
                        cnt["case 5: plan not ahead of holding"] += 1
            if res.get("why") == "several classes":
                k = "several classes (case 6's last branch)"
                cnt[k] += 1
                ex.setdefault(k, tb)
                fo = finest(tb)
                if any(tb.cmp_out(fo, dict(c[0])) == "tie" for c in res["classes"]):
                    cnt["several classes with the finest plan among them"] += 1
                if tb.measurable and len(tb.ms) > 1:
                    cnt["several classes, m measurable"] += 1
                if not any(f != set(tb.regions) for f in tb.feas.values()):
                    cnt["several classes with no exclusion"] += 1
            if len({tuple(sorted(o)) for o in (res.get("cl") or [])}) >= 1 and "cl" in res:
                fo = finest(tb)
                if tb.cmp_out(fo, dict(res["cl"][0])) != "tie":
                    cnt["finest plan not in the best class"] += 1
                    if tb.measurable and len(tb.ms) > 1 and not any(f == "meas" or "meas" in str(tree) for _, f, tree in res["best"]):
                        k = "one class, m measurable, the plan taken measures nothing, and measuring everything does worse somewhere"
                        cnt[k] += 1
                        ex.setdefault(k, tb)
            if len({st for st, _, _ in res.get("best", [])}) and len({str(tree) for _, f, tree in res.get("best", []) if f == "ask"}) > 1:
                cnt["case 5 with several fewest-step plans that send different asks"] += 1
        print(f"\n  {name}: {total} positions")
        for k in sorted(cnt):
            print(f"    {k}: {cnt[k]}")
        for k, tb in ex.items():
            print(f"    e.g. [{k}]", {o: [tb.T[o][r] for r in tb.R] for o in tb.T},
                  "meets the rows only at", {o: sorted(f) for o, f in tb.feas.items() if f != set(tb.regions)},
                  "m measurable" if tb.measurable else "")

    def genA():
        vals = [(v,) for v in range(3)]
        for combo in itertools.product(itertools.product(vals, repeat=3), repeat=3):
            T = {n: dict(zip(F3, c)) for n, c in zip("SBD", combo)}
            for exc in ((), ("S",)):
                yield Table(T, {o: set() for o in exc})

    def genB():
        vals = [(v,) for v in range(3)]
        pats = [set(), {0}, {1}, {0, 1}]
        for combo in itertools.product(itertools.product(vals, repeat=2), repeat=3):
            T = {n: dict(zip(F2, c)) for n, c in zip("SAB", combo)}
            for fs in itertools.product(pats, repeat=3):
                yield Table(T, dict(zip("SAB", fs)))

    def genC(n=20000, seed=17):
        rnd = random.Random(seed)
        for _ in range(n):
            k = rnd.choice([3, 4])
            T = {o: {r: (rnd.randint(0, 2), rnd.randint(0, 2)) for r in F3} for o in "SABDE"[:k]}
            feas = {o: {g for g in range(3) if rnd.random() < 0.85} for o in T}
            yield Table(T, feas)

    def genD(n=20000, seed=170):
        rnd = random.Random(seed)
        for _ in range(n):
            T = {o: {r: (rnd.randint(0, 2), rnd.randint(0, 2)) for r in P4} for o in "SAB"}
            feas = {o: {g for g in (1, 2) if rnd.random() < 0.9} for o in T}
            yield Table(T, feas, measurable=rnd.random() < 0.5)

    print("\n1-4. Searches (literal reading)")
    search("A: S, B, D; one coordinate 0..2; three regions; S meets the rows or not", genA)
    search("B: S, A, B; one coordinate 0..2; two regions; every per-region feasibility pattern", genB)
    search("C: random, 3 or 4 options, two coordinates 0..2, three regions, per-region exclusions", genC)
    search("D: random, S, A, B, two coordinates, two regions x two values of m, m measurable or not", genD)

    print("\n5. Worked examples for the findings")

    def mk(d, feas=None, R=F2, meas=False):
        return Table({o: dict(zip(R, v)) for o, v in d.items()}, feas, measurable=meas)

    def leafs(tb):
        return {g: tb.leaf(tuple(r for r in tb.R if r[0] == g)) for g in tb.regions}

    print("  B1. S tied with X everywhere (S = X = (1, 1); one reading): holding and landing either member")
    tb = mk({"S": [(1, 1)], "X": [(1, 1)]}, R=[(0, 0)])
    print("     ", show_res(tb, tb.run()))
    print("      restart with X as S (old S renamed Y):", show_res(tb, mk({"S": [(1, 1)], "Y": [(1, 1)]}, R=[(0, 0)]).run()))
    print("  B1. S dominated over all readings, best plans hold (r9 N1, m not measurable): case 3 keeps S")
    print("  B1. a case-5 row is a follow-up ask where the rule on that cell lands with no step:")
    tb = mk({'S': [(0, 2), (0, 0), (1, 1)], 'A': [(0, 0), (2, 1), (1, 1)], 'B': [(1, 2), (1, 1), (2, 0)]}, {'S': {2}}, F3)
    res = tb.run()
    print("     ", show_res(tb, res))
    st, first, tree = res["best"][0]
    for cell, sub in zip(tree[1], tree[2]):
        print("      row", sorted({r[0] for r in cell}), tree_str(tb, sub), "| the rule on that cell alone:", show_res(tb, tb.run(cell)))

    print("  B2. a held leaf of no kind (S in at the root; A meets the rows at f0 and f1 only):")
    tb = mk({'S': [(2, 2), (0, 0), (2, 2)], 'A': [(1, 1), (1, 1), (0, 2)], 'B': [(0, 0), (2, 0), (0, 1)]}, {'A': {0, 1}}, F3)
    print("     ", show_res(tb, tb.run()), "| region leaves:", leafs(tb))
    print("      as a branch: add f3 where B is best; the ask f3 against the rest has a row with no kind")
    tb = mk({'S': [(2, 2), (0, 0), (2, 2), (0, 0)], 'A': [(1, 1), (1, 1), (0, 2), (0, 0)], 'B': [(0, 0), (2, 0), (0, 1), (3, 3)]}, {'A': {0, 1, 3}}, F4)
    print("     ", show_res(tb, tb.run()))

    print("  B3. not determined with S out: the same position, the same ask")
    tb = mk({"S": [(0,), (0,)], "A": [(2,), (1,)], "B": [(1,), (2,)]})
    print("     ", show_res(tb, tb.run()), "| after 'not determined' nothing is known:", show_res(tb, tb.run()))

    print("  B4. knowing more is worse: S = (1, 1), (1, 1); A = (0, 0), (1, 2); B = (1, 1), (2, 1)")
    tb = mk({"S": [(1, 1), (1, 1)], "A": [(0, 0), (1, 2)], "B": [(1, 1), (2, 1)]})
    print("     ", show_res(tb, tb.run()), "| with f known:", leafs(tb))
    print("  B4. a measurable input left unmeasured; two best plans; measuring and asking both is dominated:")
    tb = mk({'S': [(2, 2), (0, 1), (1, 0), (1, 1)], 'A': [(2, 1), (0, 2), (1, 2), (1, 2)], 'B': [(0, 2), (2, 1), (2, 0), (1, 0)]}, None, P4, True)
    res = tb.run()
    print("     ", show_res(tb, res))
    for c in res["classes"]:
        print("       class", sorted((r, a) for r, a in c[0]), "by", [tree_str(tb, res["P"][x][2]) for x in c])
    print("       every reading known:", {r: tb.act_of(tb.leaf((r,))) for r in tb.R})

    print("  B5. four regions, one best option at each: the plan's first ask lands nothing on either cell")
    tb = mk({'S': [(1,)] * 4, 'A': [(3,), (0,), (0,), (0,)], 'B': [(0,), (3,), (0,), (0,)], 'C': [(0,), (0,), (3,), (0,)], 'D': [(0,), (0,), (0,), (3,)]}, None, F4)
    res = tb.run()
    print("     ", show_res(tb, res))

    print("\n6. Quotes (at %s)" % C)
    n111 = re.sub(r"\s+", " ", show("docs/theory/111-a4-comparison-exits-resolution.md"))
    n109 = re.sub(r"\s+", " ", show("docs/theory/109-held-status-quo-resolution.md"))
    n105 = re.sub(r"\s+", " ", show("docs/theory/105-usable-answers-resolution.md"))
    ra = re.sub(r"\s+", " ", show("docs/research-asks.md"))
    askpy = show("procedure/ask.py")
    quotes = [
        (n111, "landing an option everywhere counts as a plan with no step when its outcome is the class's"),
        (n111, "When X is S, S is kept, as the second exit records."),
        (n111, "Cases 1 to 7 are taken in order; the first whose condition holds applies."),
        (n111, "A held leaf is of one of three kinds."),
        (n111, "are unseparated across readings that differ only in a measured input"),
        (n111, "Each row is exactly what the rule gives with that answer known in advance."),
        (n111, "otherwise it lands nothing and leads to a follow-up ask on the same fact"),
        (n111, "A measurement is taken only where it is in the chosen plan, so an input that changes no outcome is not measured."),
        (n111, "A4 never chooses S when S is out"),
        (n111, "a plan of it with the fewest steps is taken"),
        (n111, "A plan's **steps** are the asks and measurements on its longest branch."),
        (n111, "\"The two cells' rows differ on exactly those components\""),
        (n111, "**`carrier-per-act`**: its options attain the same rank and tie: case 6 (one class, tied members)."),
        (n111, "Review 16's B3 table is case 3"),
        (n109, "no answer can be relied on to (note 111 §2, Why)"),
        (n109, "the restart switches nothing (note 111 case 3 needs S out)"),
        (n105, "Information is worth something only if some outcome changes the act"),
        (ra, "if A4's derivations make it likely that every answer lands in a no-decision row, do not send the ask"),
        (askpy, "so the unknown decides nothing. Do not send the ask"),
    ]
    for text, q in quotes:
        print(("   found: " if q in text else "   NOT FOUND: ") + q)
