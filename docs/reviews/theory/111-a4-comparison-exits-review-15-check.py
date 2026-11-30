#!/usr/bin/env python3
"""Reproduce the computations and quotes of theory review 15 of note 111 (round 8, reader A).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-15-check.py [commit]

Reads git objects only (default commit 6d87bb7c: notes 111 and 109 at the end of round 8).
Implements round 8's cases on finite tables with no infinite family. A table maps each option
to {reading: tuple of coordinate values}; a reading is (f, m): f the region of the open facts
(each fact value is its own region unless stated), m a measured input (one value when there is
none). `feas` maps an option to the regions where it meets every constraint row (default: all).
  - Cases 2 and 3 are read over the options feasible on all the readings in question, with
    "holds against" for the options feasible on part of them.
  - An answer has an act when case 2 or 3 applies on its readings; a split is any bipartition
    of the regions; it passes when both cells have an act; outcomes are compared reading by
    reading (pair kinds), dominated outcomes dropped and equal ones merged.
  - Case 4's "matters" runs cases 1 to 3 and 5 to 7 on the readings of every set of regions at
    each value of the input and over its range, and compares the case and the act (for case 5,
    its outcome); case 4 itself is not run inside the test (the text read literally recurses).
Prints:
  0. every table of reviews 5 to 14 under round 8, with what the note says where it says it;
  1. exhaustive searches: the case counts, the claims of cases 5, 6 and 7, and B1 (an ask with
     one held cell beats holding where no split passes);
  2. B2: the case changes when the author states a region as two regions with the same table;
  3. B3: case 4's literal reading recurses; positions where measuring changes only the ask;
  4. case 7's second branch: whether the passing splits' common refinement has an act per cell;
  5. the quotes the findings rest on.
"""
import collections, itertools, random, re, subprocess, sys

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
    return "eq" if a and b else "X" if a else "Y" if b else "to"


def kindv(P, Q):
    """Pair kind of two value profiles (lists over the same readings)."""
    s = {at(p, q) for p, q in zip(P, Q)}
    if "to" in s:
        return "to"
    if "X" in s and "Y" in s:
        return "unsep"
    return "Xdom" if "X" in s else "Ydom" if "Y" in s else "tie"


def prof(T, x, rs):
    return [T[x][r] for r in rs]


def feasible(feas, x, r):
    return feas is None or x not in feas or r[0] in feas[x]


def base(T, rs, feas, S):
    """Cases 1 to 3 on the readings rs."""
    opts = list(T)
    anyf = [x for x in opts if any(feasible(feas, x, r) for r in rs)]
    if not anyf:
        return dict(case="1")
    fall = [x for x in opts if all(feasible(feas, x, r) for r in rs)]
    fpart = [x for x in anyf if x not in fall]
    dom = {y for y in fall for x in fall if x != y and kindv(prof(T, x, rs), prof(T, y, rs)) == "Xdom"}
    classes = []
    for k in [k for k in fall if k not in dom]:
        for c in classes:
            if kindv(prof(T, c[0], rs), prof(T, k, rs)) == "tie":
                c.append(k)
                break
        else:
            classes.append([k])
    s_out = S not in fall or S in dom
    if S not in fall:
        cs = classes
    elif S in dom:
        cs = [c for c in classes if kindv(prof(T, c[0], rs), prof(T, S, rs)) == "Xdom"]
    else:
        cs = []

    def holds(x):
        for y in fpart:
            for r in rs:
                if feasible(feas, y, r) and not ge(T[x][r], T[y][r]):
                    return False
        return True
    o = dict(classes=classes, S_out=s_out, C_S=cs, fall=fall, fpart=fpart)
    if len(classes) == 1 and len(classes[0]) == 1 and holds(classes[0][0]):
        o.update(case="2", act=tuple(classes[0]))
    elif s_out and len(cs) == 1 and holds(cs[0][0]):
        o.update(case="3", act=tuple(cs[0]))
    else:
        o["case"] = None
    return o


def six_pos(T, rs, feas, S):
    o = base(T, rs, feas, S)
    if o["case"]:
        return False
    cl = o["classes"]
    if not o["S_out"]:
        if len(cl) == 1 and len(cl[0]) > 1:
            return True
        return any(kindv(prof(T, a[0], rs), prof(T, b[0], rs)) == "to" for a, b in itertools.combinations(cl, 2))
    return any(kindv(prof(T, a[0], rs), prof(T, b[0], rs)) == "to" for a, b in itertools.combinations(o["C_S"], 2))


def regions(rs):
    return sorted({r[0] for r in rs})


def sub(rs, G):
    return [r for r in rs if r[0] in G]


def act(T, rs, feas, S):
    o = base(T, rs, feas, S)
    return o.get("act") if o["case"] in ("2", "3") else None


def splits(rs):
    fv = regions(rs)
    for k in range(1, len(fv)):
        for c in itertools.combinations(fv, k):
            if fv[0] in c:
                yield list(c), [v for v in fv if v not in c]


def analyse(T, rs=None, feas=None, S="S", measurable=True, matters_mode="outcome"):
    rs = rs if rs is not None else sorted(next(iter(T.values())))
    o = base(T, rs, feas, S)
    if o["case"] == "1":
        return dict(case="1")
    if o["case"]:
        return dict(case=o["case"], act=o["act"])
    if measurable and len({r[1] for r in rs}) > 1 and matters(T, rs, feas, S, matters_mode):
        return dict(case="4")
    passing = []
    for a, b in splits(rs):
        xa, xb = act(T, sub(rs, a), feas, S), act(T, sub(rs, b), feas, S)
        if xa and xb:
            pr = [T[(xa if r[0] in a else xb)[0]][r] for r in rs]
            passing.append(dict(cells=(tuple(a), tuple(b)), acts=(xa, xb), prof=pr))
    if passing:
        und = [p for p in passing if not any(kindv(q["prof"], p["prof"]) == "Xdom" for q in passing)]
        cls = []
        for p in und:
            for c in cls:
                if kindv(c[0]["prof"], p["prof"]) == "tie":
                    c.append(p)
                    break
            else:
                cls.append([p])
        if len(cls) == 1:
            p = cls[0][0]
            same = p["acts"][0] == p["acts"][1]
            return dict(case="5", built=p, same=same, passing=passing, outcome=tuple(p["prof"]))
        if any(kindv(a[0]["prof"], b[0]["prof"]) == "to" for a, b in itertools.combinations(cls, 2)):
            return dict(case="6", branch="asks", passing=passing, classes=cls)
        return dict(case="7", branch="asks", passing=passing, classes=cls)
    if any(six_pos(T, sub(rs, [v]), feas, S) for v in regions(rs)):
        return dict(case="6", branch="region")
    return dict(case="7", branch="none")


def key(res):
    """Case and act; for case 5, the act it lands on each region (an ask's outcome, read per region)."""
    if res["case"] == "5":
        b = res["built"]
        return ("5", tuple(sorted((v, x) for cell, x in zip(b["cells"], b["acts"]) for v in cell)))
    return (res["case"], res.get("act"))


def matters(T, rs, feas, S, mode):
    fv = regions(rs)
    ms = sorted({r[1] for r in rs})
    for k in range(1, len(fv) + 1):
        for G in itertools.combinations(fv, k):
            R = sub(rs, G)
            over = analyse(T, R, feas, S, measurable=False)
            for v in ms:
                Rv = [r for r in R if r[1] == v]
                if not Rv:
                    continue
                atv = analyse(T, Rv, feas, S, measurable=False)
                if mode == "outcome" and key(atv) != key(over):
                    return True
                if mode == "act" and (atv["case"], atv.get("act")) != (over["case"], over.get("act")):
                    return True
    return False


def t(d, R):
    return {k: dict(zip(R, v)) for k, v in d.items()}


def fmt(res):
    s = f"case {res['case']}"
    if res.get("act"):
        s += f" act {res['act']}"
    if res["case"] == "5":
        b = res["built"]
        s += f" built {b['cells'][0]}->{b['acts'][0]} | {b['cells'][1]}->{b['acts'][1]}"
    if res.get("branch"):
        s += f" ({res['branch']})"
    return s


F2 = [(0, 0), (1, 0)]
F3 = [(0, 0), (1, 0), (2, 0)]
P4 = [(1, 1), (1, 2), (2, 1), (2, 2)]
RP = [(0, 0), (0, 1), (1, 0), (1, 1)]

print("0. Tables of reviews 5 to 14 under round 8 (note: what note 111 or its review says)")
N2d = t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, F2)
PQ = [((0, 0), 0), ((0, 1), 0), ((1, 0), 0), ((1, 1), 0)]
tabs = [
    ("r5 2a", t({"S": [(0,), (0,)], "A": [(2,), (1,)], "B": [(1,), (2,)], "D": [(3,), (-1,)]}, F2), None, "S", True, "5 (D, B)"),
    ("r5 2b", t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, -1), (3, -1)]}, F2), None, "S", True, "-"),
    ("r6 B2 S excl, 3 classes", t({"S": [(9,)] * 3, "A": [(3,), (2,), (1,)], "B": [(1,), (3,), (2,)], "D": [(2,), (1,), (3,)]}, F3), {"S": []}, "S", True, "-"),
    ("r6 B1", {"S": {(0, 0): (0, 0)}, "X": {(0, 0): (2, 0)}, "Y": {(0, 0): (0, 2)}}, {"S": []}, "S", True, "-"),
    ("r6 B1 restart X as S", {"S": {(0, 0): (2, 0)}, "Y": {(0, 0): (0, 2)}}, None, "S", True, "-"),
    ("r6 B3 all excluded", {"S": {(0, 0): (0, 0)}, "X": {(0, 0): (2, 0)}, "Y": {(0, 0): (0, 2)}}, {"S": [], "X": [], "Y": []}, "S", True, "-"),
    ("r7 T1", t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(2, 2), (4, -1)]}, F2), None, "S", True, "-"),
    ("r7 T2", t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 4), (-1, -1)], "E": [(5, 0), (-1, -1)]}, F2), None, "S", True, "6"),
    ("r8 2a", t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2), None, "S", True, "-"),
    ("r8 2b", t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 3), (3, -1)]}, F2), None, "S", True, "5 (D, B)"),
    ("r9 N1 S dominated", t({"S": [(0,)] * 4, "A": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4), None, "S", True, "4"),
    ("r9 N1 unmeasurable", t({"S": [(0,)] * 4, "A": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4), None, "S", False, "7"),
    ("r9 N2 S dominated", N2d, None, "S", True, "5 (A, B)"),
    ("r9 N2 S excluded", N2d, {"S": []}, "S", True, "6"),
    ("r10 U1", t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2), None, "S", True, "5 (S, B)"),
    ("r10 U2", t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(1.5, 1.5), (2, 2)]}, F2), None, "S", True, "5 (S, B)"),
    ("r10 correlated", t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)]), None, "S", True, "4"),
    ("n105 r20 S, D, E", t({"S": [(1, 0)], "D": [(2, 1)], "E": [(0, 3)]}, [(0, 0)]), None, "S", True, "3"),
    ("n105 r20 restart", t({"S": [(2, 1)], "E": [(0, 3)], "S0": [(1, 0)]}, [(0, 0)]), None, "S", True, "6"),
    ("r11 V1", t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 0), (3, 1.5)]}, F2), None, "S", True, "6"),
    ("r11 X1", t({"S": [(1, 1)] * 2, "A": [(3, 3), (2, 2)], "B": [(2, 2), (3, 3)], "D": [(4, 2), (0, 0)]}, F2), None, "S", True, "6"),
    ("r11 W1", t({"S": [(3,), (3,), (0,)], "B": [(2,), (1,), (5,)], "D": [(1,), (2,), (5,)]}, F3), None, "S", True, "5 (S | {B,D})"),
    ("r11 B2 ex (unmeasurable)", t({"S": [(1,), (0,), (0,), (0,)], "A": [(0,), (0,), (0,), (1,)]}, RP), None, "S", False, "5"),
    ("r12 W1", t({"S": [(1,), (1,)], "B": [(2,), (0,)], "D": [(0,), (2,)]}, F2), None, "S", True, "5 (B, D)"),
    ("r12 W2", t({"S": [(1,), (1,)], "X": [(3,), (1,)], "Y": [(0,), (3,)], "Z": [(1,), (2,)]}, F2), None, "S", True, "5 (X, Y)"),
    ("r12 W3", t({"S": [(1,), (1,), (1,)], "B": [(2,), (0,), (1,)], "D": [(2,), (1,), (0,)]}, F3), None, "S", True, "5 ({B,D} | S)"),
    ("r12 B1 S-in", t({"S": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)], "D": [(1, 0), (1, 0)], "A": [(-1, -1), (-1, -1)]}, F2), None, "S", True, "-"),
    ("r13 B1 example", t({"S": [(0,), (1,), (1,)], "B": [(1,), (1,), (0,)], "D": [(2,), (0,), (0,)]}, F3), None, "S", True, "5 (D, then S)"),
    ("r13 B1 asks traded off", t({"S": [(0, 1), (1, 1), (0, 1)], "A": [(0, 0), (1, 2), (1, 1)], "B": [(1, 1), (2, 2), (0, 0)], "D": [(1, 2), (0, 0), (0, 0)]}, F3), None, "S", True, "7 (asks)"),
    ("r13 B3 S=1,0,1 B=0,2,0", t({"S": [(1,), (0,), (1,)], "B": [(0,), (2,), (0,)]}, F3), None, "S", True, "5 ({f1}: B)"),
    ("r13 B3 P and Q", t({"S": [(1,)] * 4, "B": [(0,), (0,), (0,), (2,)]}, PQ), None, "S", True, "5"),
    ("r13 B4 = r10 correlated", t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)]), None, "S", True, "4"),
    ("r13 B6 (A feasible where P)", t({"S": [(0,), (0,)], "A": [(1,), (1,)]}, F2), {"A": [0]}, "S", True, "5 (A, S)"),
    ("r13 E2 tied restart", t({"S": [(1,), (1,)], "X": [(2,), (2,)], "Y": [(2,), (2,)], "Z": [(3,), (0,)], "W": [(0,), (3,)]}, F2), None, "S", True, "3"),
    ("r13 E2 restart X as S", t({"S": [(2,), (2,)], "Y": [(2,), (2,)], "Z": [(3,), (0,)], "W": [(0,), (3,)], "S0": [(1,), (1,)]}, F2), None, "S", True, "-"),
    ("r14 Q1", t({"S": [(0,), (1,), (0,)], "A": [(2,), (0,), (-1,)], "K": [(1,), (1.5,), (-1,)], "B": [(-1,), (2,), (2,)]}, F3), None, "S", True, "5 (A, then B)"),
    ("r14 B4 S=A=0,0,0 B=0,1,0 D=1,0,1", t({"S": [(0,)] * 3, "A": [(0,)] * 3, "B": [(0,), (1,), (0,)], "D": [(1,), (0,), (1,)]}, F3), None, "S", True, "5 ({f0,f2}: D, {f1}: B)"),
]
for name, T, feas, S, meas, want in tabs:
    r = analyse(T, feas=feas, S=S, measurable=meas)
    extra = ""
    if r["case"] == "4":
        for m in sorted({x[1] for x in T[S]}):
            Tm = {k: {rr: v[rr] for rr in v if rr[1] == m} for k, v in T.items()}
            extra += f" | at m={m}: {fmt(analyse(Tm, feas=feas, S=S))}"
    if r["case"] == "7" and r.get("branch") == "asks":
        extra += " | asks: " + "; ".join(f"{c[0]['cells']}->{c[0]['acts']}" for c in r["classes"])
    print(f"  {name}: {fmt(r)}  [note/review: {want}]{extra}")

print("\n1. Searches (no measured input unless stated)")


def one_held_ask(T, rs, feas, S):
    """B1: an ask with one cell whose act is case 2 or 3 and one cell with none, beating holding."""
    o = base(T, rs, feas, S)
    for a, b in splits(rs):
        for c1, c2 in ((a, b), (b, a)):
            x = act(T, sub(rs, c1), feas, S)
            if x and not act(T, sub(rs, c2), feas, S):
                # outcome: x on c1, S running on c2; holding: S everywhere
                pr = [T[x[0]][r] if r[0] in c1 else T[S][r] for r in rs]
                hold = [T[S][r] for r in rs]
                if kindv(pr, hold) == "Xdom" or any(not feasible(feas, S, r) for r in sub(rs, c1)):
                    # strict form: S is in (feasible, undominated) on the held cell, so that cell maps to S as A6 maps rows
                    oc = base(T, sub(rs, c2), feas, S)
                    return (tuple(c1), x, "no feasible option on the held cell" if oc["case"] == "1" else "S in on the held cell" if not oc["S_out"] else "S out on the held cell")
    return None


def run(label, gen):
    c = collections.Counter({k: 0 for k in (
        "  5 cell act differs from the whole rule on that cell (should be 0)",
        "  5 with S in whose ask is not at least as good as holding (should be 0)",
        "  6 (asks) with S in: a passing ask not dominating holding (case 6's claim; should be 0)",
        "  7 (none): a region with no act and not case 1 (claim says 0 without a measured input)")})
    exm = {}
    for T, feas in gen:
        rs = sorted(T["S"])
        r = analyse(T, rs, feas, "S", measurable=False)
        c["case " + r["case"] + (" (" + r["branch"] + ")" if r.get("branch") else "")] += 1
        if r["case"] == "5":
            if r["same"]:
                c["  5 with both acts the same option"] += 1
            for cell, x in zip(r["built"]["cells"], r["built"]["acts"]):
                rr = analyse(T, sub(rs, cell), feas, "S", measurable=False)
                if rr.get("act") != x:
                    c["  5 cell act differs from the whole rule on that cell (should be 0)"] += 1
            # with S in over all readings, does each passing ask beat holding?
            o = base(T, rs, feas, "S")
            if not o["S_out"]:
                hold = [T["S"][q] for q in rs]
                if kindv(r["outcome"], hold) not in ("Xdom", "tie"):
                    c["  5 with S in whose ask is not at least as good as holding (should be 0)"] += 1
        if r["case"] == "6" and r["branch"] == "asks":
            o = base(T, rs, feas, "S")
            if not o["S_out"]:
                hold = [T["S"][q] for q in rs]
                bad = [p for p in r["passing"] if kindv(p["prof"], hold) != "Xdom"]
                if bad:
                    c["  6 (asks) with S in: a passing ask not dominating holding (case 6's claim; should be 0)"] += 1
        if r["case"] == "7" and r["branch"] == "none":
            for v in regions(rs):
                rv = analyse(T, sub(rs, [v]), feas, "S", measurable=False)
                if rv["case"] not in ("1", "2", "3"):
                    c["  7 (none): a region with no act and not case 1 (claim says 0 without a measured input)"] += 1
                    exm.setdefault("7none", (T, feas))
                    break
        if r["case"] == "7" and r["branch"] == "asks":
            # does the common refinement of the undominated passing splits give an act on every cell?
            cuts = [set(cl[0]["cells"][0]) for cl in r["classes"]]
            fv = regions(rs)
            atoms = collections.defaultdict(list)
            for v in fv:
                atoms[tuple(v in s for s in cuts)].append(v)
            if any(six_pos(T, sub(rs, [v]), feas, "S") for v in fv):
                c["  7 (asks): some region is a case-6 position"] += 1
            if not all(act(T, sub(rs, A), feas, "S") for A in atoms.values()):
                c["  7 (asks): the common refinement has a cell with no act"] += 1
                exm.setdefault("7asks-refine", (T, feas))
        if r["case"] in ("6", "7") and r.get("branch") in ("region", "none"):
            h = one_held_ask(T, rs, feas, "S")
            if h:
                sin = "S in" if not base(T, rs, feas, "S")["S_out"] else "S out"
                c[f"  B1: {r['case']} ({r['branch']}) with an ask whose one cell lands, other holds, beating holding"] += 1
                c[f"  B1: {r['case']} ({r['branch']}), {sin}, such an ask"] += 1
                c[f"  B1: {r['case']} ({r['branch']}), {sin}, {h[2]}"] += 1
                exm.setdefault(f"B1-{r['case']}", (T, feas, h))
    print(f"  {label}:")
    for k in sorted(c):
        print(f"    {k}: {c[k]}")
    return exm


def gen1():
    for combo in itertools.product(itertools.product([(a,) for a in range(3)], repeat=3), repeat=3):
        for sx in (None, {"S": []}):
            yield {n: dict(zip(F3, cc)) for n, cc in zip("SBD", combo)}, sx


e1 = run("exhaustive S, B, D; one coordinate, values 0..2; three regions; S feasible or excluded (39,366)", gen1())


def gen2():
    random.seed(15)
    for _ in range(200000):
        n = random.choice([3, 4])
        T = {k: {r: (random.randint(0, 2), random.randint(0, 2)) for r in F3} for k in "SABD"[:n]}
        feas = {k: [v for v in range(3) if random.random() < 0.8] for k in T} if random.random() < 0.5 else None
        yield T, feas


e2 = run("random 200,000: 3 or 4 options, two coordinates, values 0..2, three regions; half with exclusions per region", gen2())

for k, v in list(e1.items()) + list(e2.items()):
    T, feas = v[0], v[1]
    print(f"  example [{k}]: " + "; ".join(f"{o} = " + ", ".join(str(T[o][r]) for r in sorted(T[o])) for o in T)
          + f"; feasible regions {feas}" + (f"; ask {v[2]}" if len(v) > 2 else ""))

print("\n  B1 worked example (S in; two coordinates; regions f0, f1):")
T = t({"S": [(1, 0), (1, 0)], "E": [(0, 1), (2, 2)]}, F2)
r = analyse(T)
print("   ", fmt(r), "| f0 alone:", fmt(analyse(T, sub(sorted(T['S']), [0]))), "| f1 alone:", fmt(analyse(T, sub(sorted(T['S']), [1]))))
print("    r7 T2:", fmt(analyse(tabs[7][1])), "| f1 alone:", fmt(analyse(tabs[7][1], sub(F2, [1]))))

print("\n2. B2: a region stated as two regions with the same table")
c = collections.Counter()
exm = None
for combo in itertools.product(itertools.product([(a,) for a in range(3)], repeat=2), repeat=3):
    for sx in (None, {"S": []}):
        T2 = {n: dict(zip(F2, cc)) for n, cc in zip("SBD", combo)}
        T3 = {n: {(0, 0): T2[n][(0, 0)], (1, 0): T2[n][(0, 0)], (2, 0): T2[n][(1, 0)]} for n in T2}
        a, b = analyse(T2, feas=sx, measurable=False), analyse(T3, feas=sx, measurable=False)
        ka = (a["case"], a.get("act"))
        kb = (b["case"], b.get("act"))
        if a["case"] == "5" and b["case"] == "5":
            ka += (a["outcome"][0], a["outcome"][1])
            kb += (b["outcome"][0], b["outcome"][2])
        if ka != kb:
            c[(fmt(a), fmt(b))] += 1
            exm = exm or (T2, sx, a, b)
tot = sum(c.values())
print(f"  two regions, exhaustive S, B, D, one coordinate 0..2, S feasible or excluded (1,458): {tot} change")
for k, v in c.most_common(6):
    print(f"    {k[0]}  ->  {k[1]}: {v}")
T = t({"S": [(1, 0), (1, 0)], "E": [(0, 1), (2, 2)]}, F2)
T3 = {n: {(0, 0): T[n][(0, 0)], (1, 0): T[n][(1, 0)], (2, 0): T[n][(1, 0)]} for n in T}
print("  B1's table with f1 stated as f1a, f1b:", fmt(analyse(T)), "->", fmt(analyse(T3)))
Tm = t({"S": [(0,), (0,)], "A": [(2,), (1,)], "B": [(1,), (2,)]}, F2)
T3 = {n: {(0, 0): Tm[n][(0, 0)], (1, 0): Tm[n][(0, 0)], (2, 0): Tm[n][(1, 0)]} for n in Tm}
print("  S = 0, 0; A = 2, 1; B = 1, 2, f0 stated as two regions:", fmt(analyse(Tm)), "->", fmt(analyse(T3)))

print("  B2: a quantity q in 0, 1, 2, 3 on which A's value depends (A = q, S = 1.5). The readings (region, q) put q in")
print("  the second slot, which the splits cannot divide (a region whose values differ, the symbolic reading):")
Rq1 = [(0, q) for q in range(4)]
Rq2 = [(0 if q < 1.5 else 1, q) for q in range(4)]
for lab, R in (("one region [0, 3]", Rq1), ("two regions q < 1.5, q >= 1.5", Rq2), ("four regions, one per value", [(q, 0) for q in range(4)])):
    q = 0 if lab.startswith("four") else 1  # the slot that holds q
    T = {"S": {r: (1.5,) for r in R}, "A": {r: (r[q],) for r in R}}
    print(f"    {lab}: {fmt(analyse(T, measurable=False))}")

print("\n3. B3: case 4")
T = t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)])
print("  r10 correlated, outcome-comparing and act-only readings of 'act':",
      fmt(analyse(T, matters_mode="outcome")), "/", fmt(analyse(T, matters_mode="act")))
c = collections.Counter()
exm = None
RM = [(0, 0), (0, 1), (1, 0), (1, 1)]
random.seed(4)
for _ in range(20000):
    T = {k: {r: (random.randint(0, 2),) for r in RM} for k in "SAB"}
    a = analyse(T, matters_mode="outcome")["case"]
    b = analyse(T, matters_mode="act")["case"]
    if a != b:
        c[(a, b)] += 1
        exm = exm or T
print("  random 20,000 (S, A, B; one coordinate 0..2; fact f0, f1 x input m0, m1): case when case 5's outcome counts as its 'act' vs not:", dict(c))
if exm:
    print("    example:", "; ".join(f"{o} = " + ", ".join(str(exm[o][r]) for r in RM) for o in exm), "(readings (f, m) in order", RM, ")")

print("\n4. Quotes")
n111 = show("docs/theory/111-a4-comparison-exits-resolution.md")
n109 = show("docs/theory/109-held-status-quo-resolution.md")
n105 = show("docs/theory/105-usable-answers-resolution.md")
ra = show("docs/research-asks.md")
ask = show("procedure/ask.py")
find(n111, r"A split \*\*passes\*\* when each cell has an act", 80)
find(n111, r"An answer \*\*has an act\*\* when", 200)
find(n111, r"\*\*Case 6\*\* is the position no answer about the facts removes", 220)
find(n111, r"the author states the regions, and an answer", 200)
find(n111, r"It \*\*matters\*\* when", 330)
find(n111, r"runs the cases at each value of each measurable input", 60)
find(n111, r"on every nonempty set of regions", 200)
find(n111, r"becomes \"one unknown, the open fact whose", 80)
find(n111, r"enters A5 only from case 5", 120)
find(n105, r"read beside R4 it holds, since at most one comparison reaches A5", 40)
find(n105, r"Either finding fails the ask\. A draft failed for either", 300)
find(ra, r"Each of the first two maps to one of the compared options", 120)
find(ra, r"the two options it compares differ on", 80)
find(ask, r"U1 compares A4's unseparated pair", 40)
find(ask, r"each cell selects one of U1's compared options", 40)
find(ask, r"'not determined' row is built here, mapped to A1's status quo", 40)
find(n109, r"Only its case 6 with S out on two traded-off candidates", 300)
find(n109, r"Decided by derivation", 80)
