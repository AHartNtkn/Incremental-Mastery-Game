#!/usr/bin/env python3
"""Reproduce the computations of theory review 16 of note 111 (round 8, reader B).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-16-check.py [commit]

Reads git objects only (default commit 6d87bb7c: notes 111 and 109 at the end of round 8).
Implements round 8's cases 1 to 7 on finite tables (no infinite family). A table maps each
option to {reading: tuple of coordinate values}; a reading is (f, m): f a region of the open
facts, m a value of a measured input (one value when there is none). Exclusions are per region:
feas[o] is the set of regions where option o meets every constraint row (default: all).
  - On a set of readings, an option is feasible when it is feasible at each of them; the options
    feasible on only part of them are the "partly feasible" ones; "holds against" is that each of
    those, on the readings where it is feasible, is dominated by or tied with X.
  - An answer (a set of regions, all m) has an act when case 2 or 3 applies on it.
  - Splits: every bipartition of the regions; a split passes when both cells have an act; the
    passing splits' outcomes are compared reading by reading as options are.
  - Case 4 ("matters"): some value of the input and some nonempty set of regions give, through
    the cases, a different (case, act) from the same regions over the input's range. The run over
    the range uses cases 1-3 and 5-7 (item 3 shows why "these cases" cannot include case 4).
Prints:
  0. every table of reviews 5 to 14 under round 8, beside what the note states;
  1. exhaustive searches: case counts; case 5's two acts differ; positions of case 7 (both
     branches) and case 6 in which every region has an act, so that follow-up asks reach the
     region acts (finding B2); case 7's second branch with a common-refinement cell that has no
     act; case 1 at one region blocking a landing (finding B3);
  2. invariance: splitting a region into two regions with the same table never changes the case;
  3. case 4's self-reference: the two readings of "through these cases";
  4. the quotes the findings rest on.
"""
import itertools, collections, random, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "6d87bb7c"


def show(path, c=C):
    return subprocess.run(["git", "show", f"{c}:{path}"], capture_output=True, text=True).stdout


def find(text, pat, width=300):
    m = re.search(pat, text, re.S)
    print("    NOT FOUND: " + pat if not m else "    ..." + text[m.start():m.end() + width].replace("\n", " ") + "...")


def ge(a, b):
    return all(p >= q for p, q in zip(a, b))


def at(x, y):
    a, b = ge(x, y), ge(y, x)
    return "eq" if a and b else "x" if a else "y" if b else "to"


def kind_vals(xs, ys):
    s = {at(x, y) for x, y in zip(xs, ys)}
    if "to" in s:
        return "to"
    if "x" in s and "y" in s:
        return "unsep"
    return "xdom" if "x" in s else "ydom" if "y" in s else "tie"


class Table:
    def __init__(self, vals, feas=None, S="S", measurable=False):
        self.T = vals                      # option -> {reading: tuple}
        self.R = list(next(iter(vals.values())).keys())
        self.regions = sorted({r[0] for r in self.R})
        self.ms = sorted({r[1] for r in self.R})
        self.feas = {o: set(self.regions) for o in vals}
        if feas:
            for o, rg in feas.items():
                self.feas[o] = set(rg)
        self.S = S
        self.measurable = measurable

    def kind(self, x, y, rs):
        return kind_vals([self.T[x][r] for r in rs], [self.T[y][r] for r in rs])

    def base(self, rs):
        regs = {r[0] for r in rs}
        full = [o for o in self.T if regs <= self.feas[o]]
        part = [o for o in self.T if o not in full and regs & self.feas[o]]
        dom = {y for y in full for x in full if x != y and self.kind(x, y, rs) == "xdom"}
        classes = []
        for k in full:
            if k in dom:
                continue
            for c in classes:
                if self.kind(c[0], k, rs) == "tie":
                    c.append(k)
                    break
            else:
                classes.append([k])
        S = self.S
        s_exc = S not in full
        s_out = s_exc or S in dom
        if s_exc:
            cs = classes
        elif s_out:
            cs = [c for c in classes if self.kind(c[0], S, rs) == "xdom"]
        else:
            cs = []
        return dict(full=full, part=part, classes=classes, s_out=s_out, cs=cs)

    def holds(self, X, rs, part):
        for y in part:
            sub = [r for r in rs if r[0] in self.feas[y]]
            if self.kind(X, y, sub) not in ("xdom", "tie"):
                return False
        return True

    def act(self, rs):
        """Case 1, 2 or 3 on these readings: ('1', None), ('2', (X,)), ('3', class) or None."""
        if not any(r[0] in self.feas[o] for o in self.T for r in rs):
            return ("1", None)
        b = self.base(rs)
        cl = b["classes"]
        if len(cl) == 1 and len(cl[0]) == 1 and self.holds(cl[0][0], rs, b["part"]):
            return ("2", tuple(cl[0]))
        if b["s_out"] and len(b["cs"]) == 1 and all(self.holds(x, rs, b["part"]) for x in b["cs"][0]):
            return ("3", tuple(b["cs"][0]))
        return None

    def rd(self, regs, m=None):
        return [r for r in self.R if r[0] in regs and (m is None or r[1] == m)]

    def six_region(self, reg):
        rs = self.rd({reg})
        a = self.act(rs)
        if a:
            return False
        b = self.base(rs)
        cl = b["classes"]
        if not b["s_out"]:
            return any(self.kind(p[0], q[0], rs) == "to" for p, q in itertools.combinations(cl, 2)) or (
                len(cl) == 1 and len(cl[0]) > 1)
        return any(self.kind(p[0], q[0], rs) == "to" for p, q in itertools.combinations(b["cs"], 2))

    def splits(self, regs):
        regs = sorted(regs)
        first, rest = regs[0], regs[1:]
        out = []
        for n in range(len(rest)):
            for sub in itertools.combinations(rest, n):
                a = (first,) + sub
                b = tuple(v for v in regs if v not in a)
                out.append((a, b))
        return out

    def run(self, regs=None, m=None, with4=True):
        """The case on the readings of regs (all regions if None) at input value m (all if None)."""
        regs = set(self.regions if regs is None else regs)
        if m is not None:
            sub = Table({o: {r: v for r, v in d.items() if r[1] == m} for o, d in self.T.items()}, self.feas, self.S)
            return sub.run(regs, None, with4=False)
        rs = self.rd(regs)
        a = self.act(rs)
        if a:
            return dict(case=a[0], act=a[1])
        if with4 and m is None and self.measurable and len(self.ms) > 1 and self.matters(regs):
            return dict(case="4")
        passing = []
        for sp in (self.splits(regs) if len(regs) > 1 else []):
            acts = [self.act(self.rd(set(side))) for side in sp]
            if all(x and x[0] in ("2", "3") for x in acts):
                passing.append((sp, acts))
        if passing:
            outs = []
            for sp, acts in passing:
                o = {}
                for side, x in zip(sp, acts):
                    for r in self.rd(set(side)):
                        o[r] = self.T[x[1][0]][r]
                outs.append(o)
            # classes of outcomes
            idx = list(range(len(outs)))
            k = lambda i, j: kind_vals([outs[i][r] for r in rs], [outs[j][r] for r in rs])
            dom = {j for i in idx for j in idx if i != j and k(i, j) == "xdom"}
            cls = []
            for i in idx:
                if i in dom:
                    continue
                for c in cls:
                    if k(c[0], i) == "tie":
                        c.append(i)
                        break
                else:
                    cls.append([i])
            res = dict(passing=passing, outs=outs, ocls=cls)
            if len(cls) == 1:
                i = cls[0][0]
                res.update(case="5", built=passing[i])
                return res
            if any(k(p[0], q[0]) == "to" for p, q in itertools.combinations(cls, 2)):
                res.update(case="6", why="asks traded off")
                return res
            res.update(case="7", why="asks unseparated")
            return res
        if any(self.six_region(g) for g in regs):
            return dict(case="6", why="region")
        return dict(case="7", why="no split")

    def key(self, res):
        if res["case"] in ("2", "3"):
            return (res["case"], frozenset(res["act"]))
        if res["case"] == "5":
            sp, acts = res["built"]
            return ("5", tuple(sorted((tuple(sorted(s)), frozenset(a[1])) for s, a in zip(sp, acts))))
        return (res["case"],)

    def matters(self, regs, self_ref=False):
        regs = sorted(regs)
        for n in range(1, len(regs) + 1):
            for G in itertools.combinations(regs, n):
                over = ("4",) if (self_ref and set(G) == set(regs)) else self.key(self.run(set(G), None, with4=False))
                for m in self.ms:
                    if self.key(self.run(set(G), m, with4=False)) != over:
                        return True
        return False


def regionacts(tb):
    return {g: tb.act(tb.rd({g})) for g in tb.regions}


def t(d, R):
    return {k: dict(zip(R, v)) for k, v in d.items()}


F2 = [(0, 0), (1, 0)]
F3 = [(0, 0), (1, 0), (2, 0)]
F4 = [(0, 0), (1, 0), (2, 0), (3, 0)]
P4 = [(1, 1), (1, 2), (2, 1), (2, 2)]


def show_res(res):
    s = "case " + res["case"]
    if "why" in res:
        s += " (" + res["why"] + ")"
    if res["case"] in ("2", "3"):
        s += " " + str(res["act"])
    if res["case"] == "5":
        sp, acts = res["built"]
        s += f" built {sp} -> {[a[1] for a in acts]}; passing {[(p, [a[1] for a in ac]) for p, ac in res['passing']]}"
    if res["case"] in ("6", "7") and "passing" in res:
        s += f"; passing {[(p, [a[1] for a in ac]) for p, ac in res['passing']]}"
    return s


print("0. Tables of reviews 5 to 14 under round 8 (\"note:\" is what note 111 states, where it states one)")
EXC = lambda *o: {x: set() for x in o}
tabs = [
    ("r5 2a", Table(t({"S": [(0,), (0,)], "A": [(2,), (1,)], "B": [(1,), (2,)], "D": [(3,), (-1,)]}, F2)), "5"),
    ("r5 2b", Table(t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, -1), (3, -1)]}, F2)), None),
    ("r6 B1 restart (S = X, Y)", Table(t({"S": [(2, 0)], "Y": [(0, 2)]}, [(0, 0)])), None),
    ("r6 B2 (S excluded, three classes)", Table(t({"S": [(9,)] * 3, "A": [(3,), (2,), (1,)], "B": [(1,), (3,), (2,)], "D": [(2,), (1,), (3,)]}, F3), EXC("S")), None),
    ("r6 B3 all excluded", Table(t({"S": [(0, 0)], "X": [(2, 0)], "Y": [(0, 2)]}, [(0, 0)]), EXC("S", "X", "Y")), None),
    ("r7 T1", Table(t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(2, 2), (4, -1)]}, F2)), None),
    ("r7 T2", Table(t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 4), (-1, -1)], "E": [(5, 0), (-1, -1)]}, F2)), "6"),
    ("r8 2a", Table(t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2)), None),
    ("r8 2b", Table(t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 3), (3, -1)]}, F2)), "5"),
    ("r9 N1 (S out), m measurable", Table(t({"S": [(0,)] * 4, "A": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4), measurable=True), "4"),
    ("r9 N1 (S out), m not measurable", Table(t({"S": [(0,)] * 4, "A": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4)), "7"),
    ("r9 N2 (S dominated)", Table(t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, F2)), "5"),
    ("r9 N2 (S excluded)", Table(t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, F2), EXC("S")), "6"),
    ("r10 U1 (S in)", Table(t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2)), "5"),
    ("r10 U2 (S in)", Table(t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(1.5, 1.5), (2, 2)]}, F2)), "5"),
    ("r10 B1 correlated, m measurable", Table(t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)]), measurable=True), "4"),
    ("r10 B1 correlated, m not measurable", Table(t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)])), None),
    ("n105 r20 S, D, E", Table(t({"S": [(1, 0)], "D": [(2, 1)], "E": [(0, 3)]}, [(0, 0)])), "3"),
    ("n105 r20 restart (D as S)", Table(t({"S": [(2, 1)], "E": [(0, 3)]}, [(0, 0)])), "6"),
    ("r11 V1 (S in)", Table(t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 0), (3, 1.5)]}, F2)), "6"),
    ("r11 X1 (S dominated)", Table(t({"S": [(1, 1)] * 2, "A": [(3, 3), (2, 2)], "B": [(2, 2), (3, 3)], "D": [(4, 2), (0, 0)]}, F2)), "6"),
    ("r11 W1 (S in)", Table(t({"S": [(3,), (3,), (0,)], "B": [(2,), (1,), (5,)], "D": [(1,), (2,), (5,)]}, F3)), "5"),
    ("r11 B2 (m not measurable)", Table(t({"S": [(1,), (0,), (0,), (0,)], "A": [(0,), (0,), (0,), (1,)]}, [(0, 0), (0, 1), (1, 0), (1, 1)])), "5"),
    ("r12 B1 S-in example", Table(t({"S": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)], "D": [(1, 0), (1, 0)], "A": [(-1, -1), (-1, -1)]}, F2)), None),
    ("r12 W1 (S in)", Table(t({"S": [(1,), (1,)], "B": [(2,), (0,)], "D": [(0,), (2,)]}, F2)), "5"),
    ("r12 W2 (S dominated)", Table(t({"S": [(1,), (1,)], "X": [(3,), (1,)], "Y": [(0,), (3,)], "Z": [(1,), (2,)]}, F2)), "5"),
    ("r12 W3 (S in)", Table(t({"S": [(1,), (1,), (1,)], "B": [(2,), (0,), (1,)], "D": [(2,), (1,), (0,)]}, F3)), "5"),
    ("r13 B1 example", Table(t({"S": [(0,), (1,), (1,)], "B": [(1,), (1,), (0,)], "D": [(2,), (0,), (0,)]}, F3)), "5"),
    ("r13 B1 asks 'traded off'", Table(t({"S": [(0, 1), (1, 1), (0, 1)], "A": [(0, 0), (1, 2), (1, 1)], "B": [(1, 1), (2, 2), (0, 0)], "D": [(1, 2), (0, 0), (0, 0)]}, F3)), "7"),
    ("r13 B3 (f = f1)", Table(t({"S": [(1,), (0,), (1,)], "B": [(0,), (2,), (0,)]}, F3)), "5"),
    ("r13 B3 (P and Q)", Table(t({"S": [(1,)] * 4, "B": [(2,), (0,), (0,), (0,)]}, F4)), "5"),
    ("r13 B6 (A feasible where P)", Table(t({"S": [(0,), (0,)], "A": [(1,), (1,)]}, F2), {"A": {0}}), "5"),
    ("r13 E2 (case 3 tied, restart)", Table(t({"S": [(1,), (1,)], "X": [(2,), (2,)], "Y": [(2,), (2,)], "Z": [(3,), (0,)], "W": [(0,), (3,)]}, F2)), None),
    ("r14 Q1", Table(t({"S": [(0,), (1,), (0,)], "A": [(2,), (0,), (-1,)], "K": [(1,), (1.5,), (-1,)], "B": [(-1,), (2,), (2,)]}, F3)), "5"),
    ("r14 B4 split example", Table(t({"S": [(0,), (0,), (0,)], "A": [(0,), (0,), (0,)], "B": [(0,), (1,), (0,)], "D": [(1,), (0,), (1,)]}, F3)), "5"),
]
for name, tb, want in tabs:
    res = tb.run()
    flag = "" if want is None else ("  [note: " + want + (", agrees]" if res["case"] == want else ", DIFFERS]"))
    print(f"  {name}: {show_res(res)}{flag}")
tb = tabs[9][1]
for m in tb.ms:
    print(f"  N1 at m = {m}: {show_res(tb.run(None, m))}")
tb = tabs[15][1]
for m in tb.ms:
    print(f"  r10 correlated at m = {m}: {show_res(tb.run(None, m))}")
# restart of r13 E2 with X landed as S
X = tabs[32][1].T
print("  r13 E2 restart (X as S):", show_res(Table({"S": X["X"], "Y": X["Y"], "Z": X["Z"], "W": X["W"]}).run()))

print("\n1. Searches")


def search(name, gen, n_regions):
    cnt = collections.Counter()
    ex = {}
    total = 0
    for tb in gen():
        total += 1
        res = tb.run()
        c = res["case"] + ("/" + res["why"] if "why" in res else "")
        cnt[c] += 1
        ra = regionacts(tb)
        all_acts = all(a and a[0] in ("2", "3") for a in ra.values())
        if res["case"] == "5":
            sp, acts = res["built"]
            if set(acts[0][1]) == set(acts[1][1]):
                cnt["5 with one act on both cells"] += 1
        if res["case"] in ("6", "7") and all_acts:
            k = f"{c}: every region has an act (follow-up asks reach them)"
            cnt[k] += 1
            ex.setdefault(k, tb)
            # does the fully refined plan dominate holding and every passing ask?
            full = {r: tb.T[ra[r[0]][1][0]][r] for r in tb.R}
            if "outs" in res:
                if all(all(ge(full[r], o[r]) for r in tb.R) for o in res["outs"]):
                    cnt[f"{c}: region-act plan at least as good as every passing ask"] += 1
        if res.get("why") == "asks unseparated":
            # common refinement of passing splits
            parts = {}
            for g in tb.regions:
                parts.setdefault(tuple(g in sp[0] for sp, _ in res["passing"]), set()).add(g)
            bad = [p for p in parts.values() if not (tb.act(tb.rd(p)) and tb.act(tb.rd(p))[0] in "23")]
            if bad:
                cnt["7/asks unseparated: a common-refinement cell has no act"] += 1
                ex.setdefault("7r", tb)
        if res["case"] == "7" and any(a and a[0] == "1" for a in ra.values()):
            cnt["7 with a region at case 1"] += 1
            # some option feasible wherever any option is, and best there?
            regs_ok = [g for g in tb.regions if ra[g] and ra[g][0] != "1"]
            for o in tb.T:
                if set(regs_ok) <= tb.feas[o] and all(ra[g][1] == (o,) for g in regs_ok):
                    cnt["7 with a region at case 1: one option is the act at every region that has a feasible option"] += 1
                    ex.setdefault("c1", tb)
                    break
    print(f"\n  {name}: {total} positions")
    for k in sorted(cnt):
        print(f"    {k}: {cnt[k]}")
    for k, tb in ex.items():
        print(f"    e.g. [{k}]", {o: [tb.T[o][r] for r in tb.R] for o in tb.T}, "feasible at", {o: sorted(f) for o, f in tb.feas.items() if f != set(tb.regions)})


def gen1():
    vals = [(v,) for v in range(3)]
    for combo in itertools.product(itertools.product(vals, repeat=3), repeat=4):
        T = {n: dict(zip(F3, c)) for n, c in zip("SABD", combo)}
        for exc in ((), ("S",)):
            yield Table(T, {o: set() for o in exc})


def gen2():
    vals = [(v,) for v in range(3)]
    pats = [set(), {0}, {1}, {0, 1}]
    for combo in itertools.product(itertools.product(vals, repeat=2), repeat=3):
        T = {n: dict(zip(F2, c)) for n, c in zip("SAB", combo)}
        for fs in itertools.product(pats, repeat=3):
            yield Table(T, dict(zip("SAB", fs)))


def gen3(n=60000, seed=16):
    rnd = random.Random(seed)
    for _ in range(n):
        k = rnd.choice([3, 4])
        T = {o: {r: (rnd.randint(0, 2), rnd.randint(0, 2)) for r in F3} for o in "SABDE"[:k + 1]}
        feas = {o: {g for g in range(3) if rnd.random() < 0.85} for o in T}
        yield Table(T, feas)


search("S, A, B, D; one coordinate, values 0..2; three regions; S feasible or excluded (1,062,882)", gen1, 3)
search("S, A, B; one coordinate, values 0..2; two regions; every per-region feasibility pattern (46,656)", gen2, 2)
search("random: 4 or 5 options; two coordinates 0..2; three regions; per-region exclusions (60,000)", gen3, 3)

print("\n  Worked examples")
r6b2 = Table(t({"S": [(0,)] * 3, "A": [(3,), (2,), (1,)], "B": [(1,), (3,), (2,)], "D": [(2,), (1,), (3,)]}, F3))
print("  r6 B2 with S feasible (0 everywhere):", show_res(r6b2.run()), "| region acts", regionacts(r6b2))
print("    on {f1, f2} alone:", show_res(r6b2.run({1, 2})))
c1 = Table(t({"S": [(0,), (0,)], "X": [(1,), (1,)]}, F2), {"S": set(), "X": {0}})
print("  S excluded at both regions, X feasible at f0 only:", show_res(c1.run()), "| region acts", regionacts(c1))
c1b = Table(t({"S": [(0,)], "X": [(1,)]}, [(0, 0)]), {"S": set()})
print("    the same table without f1:", show_res(c1b.run()))
r13 = tabs[28][1]
ra13 = regionacts(r13)
plan = [r13.T[ra13[r[0]][1][0]][r] for r in r13.R]
print("  r13 'asks traded off': region acts", ra13, "-> plan", plan, "; passing asks' outcomes",
      [[o[r] for r in r13.R] for o in r13.run()["outs"]])

print("\n2. Invariance: duplicating a region (same table) never changes the case")
rnd = random.Random(7)
diff = 0
for _ in range(20000):
    T = {o: {r: (rnd.randint(0, 2),) for r in F2} for o in "SABD"}
    feas = {o: {g for g in range(2) if rnd.random() < 0.8} for o in T}
    a = Table(T, feas).run()["case"]
    T3 = {o: {(0, 0): d[(0, 0)], (1, 0): d[(1, 0)], (2, 0): d[(1, 0)]} for o, d in T.items()}
    f3 = {o: f | ({2} if 1 in f else set()) for o, f in feas.items()}
    b = Table(T3, f3).run()["case"]
    diff += a != b
print(f"  20,000 random tables: {diff} change case")

print("\n3. Case 4's self-reference")
tb = Table(t({"S": [(0,), (0,), (0,), (0,)], "A": [(1,), (1,), (0,), (0,)], "B": [(0,), (0,), (1,), (1,)]}, P4), measurable=True)
print("  m moves nothing (A best at f1, B at f2, at each m):", show_res(tb.run()))
print("    'matters' with the over-range run read through cases 1-3, 5-7:", tb.matters(set(tb.regions)))
print("    'matters' with the over-range run of the full set read as case 4 itself:", tb.matters(set(tb.regions), self_ref=True))

print("\n4. Quotes")
n111 = show("docs/theory/111-a4-comparison-exits-resolution.md")
n105 = show("docs/theory/105-usable-answers-resolution.md")
ra = show("docs/research-asks.md")
ask = show("procedure/ask.py")
cl = show("CLAUDE.md")
find(n111, r"A4's artefact states the open facts' values as finitely many", 330)
find(n111, r"An \*\*answer\*\* is a set of regions", 380)
find(n111, r"It \*\*matters\*\* when", 300)
find(n111, r"7\. \*\*Held\.\*\* Otherwise", 900)
find(n111, r"1\. \*\*No feasible option\.\*\*", 200)
find(n111, r"2\. \*\*Second exit\.\*\* Among the options feasible over all readings", 200)
find(n111, r"`procedure/ask.py`'s A4 parser", 300)
find(n111, r"For each family and each option outside it", 200)
find(n111, r"on every nonempty set of regions", 260)
find(n111, r"runs the cases at each value of each measurable input", 120)
find(n111, r"one unknown, the open fact whose two-cell split", 80)
find(n111, r"5\. \*\*Third exit, built\.\*\*", 700)
find(n105, r"read beside R4 it holds", 120)
find(n105, r"The count of unseparated comparisons is the author's A4 list", 200)
find(n105, r"A draft failed for either is not sent", 300)
find(ask, r"U1 compares A4's unseparated pair", 60)
find(ask, r"each cell selects one of U1's compared options", 60)
find(ask, r"not determined \(a bound that straddles the cut", 80)
find(ra, r"\*\*The cut\.\*\* It is the value", 200)
find(cl, r"evaluate every option yourself first", 160)
find(show("procedure/tests/test_ask.py"), r"more than one unseparated comparison: A5's exit", 60)
