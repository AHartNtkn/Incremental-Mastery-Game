#!/usr/bin/env python3
"""Reproduce the computations of theory review 18 of note 111 (round 9, reader B).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-18-check.py [commit]

Written from note 111's round-9 text alone (no earlier reviewer's implementation). Reads git
objects only for the quotes (default commit 448f944a). Finite tables, no infinite family:
  - a reading is (f, m): f a value of the open facts (a region of them), m an interval of a
    measured input; feasibility is per reading;
  - the leaf (round 9 "Leaves"): admissible options, undominated classes, S's status, C(S); a held
    leaf is classed objective, input or infeasible as the text states; a held leaf that fits none
    is reported as GAP;
  - plans (round 9 "Plans"): the leaf, every ask that splits the fact values into two nonempty
    cells, a measurement into every interval when m is measurable; outcomes compared reading by
    reading, with "one that meets every row is ahead of one that fails a row there, and two that
    fail are equal"; dominated outcomes dropped set by set, equal ones merged, fewest steps kept;
  - the case: cases 1 to 7 in order. Case 3's "landing ... with no step" is read as a plan whose
    every leaf lands the same act (not holding); the literal reading is reported beside it.
Prints: 0. every table of reviews 5 to 16 beside what note 111 states; 1. searches; 2. time
consistency of chosen plans; 3. the "two that fail are equal" variant; 4. hand examples; 5. quotes.
"""
import itertools, functools, random, collections, re, subprocess, sys
C = sys.argv[1] if len(sys.argv) > 1 else "448f944a"

def ge(a, b): return all(p >= q for p, q in zip(a, b))
def pt(x, y):
    a, b = ge(x, y), ge(y, x)
    return "eq" if a and b else "x" if a else "y" if b else "to"
def kind(xs, ys):
    s = {pt(x, y) for x, y in zip(xs, ys)}
    if "to" in s: return "to"
    if "x" in s and "y" in s: return "unsep"
    return "xdom" if "x" in s else "ydom" if "y" in s else "tie"

class T:
    def __init__(s, vals, feas=None, measurable=False, S="S", plan_infeasible_values=False):
        s.V = vals; s.O = list(vals); s.S = S
        s.R = list(next(iter(vals.values())))
        s.F = sorted({r[0] for r in s.R}); s.M = sorted({r[1] for r in s.R})
        s.feas = {o: set(s.R) for o in s.O}
        for o, rs in (feas or {}).items():
            s.feas[o] = {r for r in s.R if (r in rs or r[0] in rs)}
        s.meas = measurable and len(s.M) > 1
        s.piv = plan_infeasible_values
        s.memo = {}
    def rd(s, F, M):
        return [r for r in s.R if r[0] in F and r[1] in M]
    def k(s, x, y, rs): return kind([s.V[x][r] for r in rs], [s.V[y][r] for r in rs])
    # ---- the leaf
    def leaf(s, rs):
        anyf = {r: any(r in s.feas[o] for o in s.O) for r in rs}
        if not any(anyf.values()):
            return ("hold", "infeasible")
        adm = [o for o in s.O if all(r in s.feas[o] or not anyf[r] for r in rs)]
        dom = {y for y in adm for x in adm if x != y and s.k(x, y, rs) == "xdom"}
        cls = []
        for o in adm:
            if o in dom: continue
            for c in cls:
                if s.k(c[0], o, rs) == "tie": c.append(o); break
            else: cls.append([o])
        S = s.S
        s_adm = S in adm
        s_out = (not s_adm) or S in dom
        if len(cls) == 1 and len(cls[0]) == 1:
            return ("act", cls[0][0], "one")
        if s_out:
            cs = cls if not s_adm else [c for c in cls if s.k(c[0], S, rs) == "xdom"]
            if len(cs) == 1:
                return ("act", cs[0][0], "cand", tuple(cs[0]))
            rem = cs
        else:
            rem = cls
        # held: kind
        to = any(any(pt(s.V[p[0]][r], s.V[q[0]][r]) == "to" for r in rs) for p, q in itertools.combinations(rem, 2))
        if to: return ("hold", "objective")
        if not s_out and any(S in c and len(c) > 1 for c in cls): return ("hold", "objective")
        if not rem: return ("hold", "NONE:no admissible option")
        # input: every pair unseparated with witnesses at one fact value
        ok = True
        for p, q in itertools.combinations(rem, 2):
            x, y = p[0], q[0]
            xa = {r for r in rs if pt(s.V[x][r], s.V[y][r]) == "x"}
            ya = {r for r in rs if pt(s.V[x][r], s.V[y][r]) == "y"}
            if not any(a[0] == b[0] for a in xa for b in ya): ok = False
        return ("hold", "input" if ok else "NONE:unseparated across facts")
    # ---- plan comparison at a reading
    def pr(s, a, b, r):
        fa, fb = r in s.feas[a], r in s.feas[b]
        if fa and not fb: return "x"
        if fb and not fa: return "y"
        if not fa and not fb and not s.piv: return "eq"
        return pt(s.V[a][r], s.V[b][r])
    def pk(s, oa, ob, rs):
        st = {s.pr(oa[r], ob[r], r) for r in rs}
        if "to" in st: return "to"
        if "x" in st and "y" in st: return "unsep"
        return "xdom" if "x" in st else "ydom" if "y" in st else "tie"
    # ---- plans
    def plans(s, F, M):
        """undominated plans on (F, M): list of dicts {out, steps, first, desc}; per equal class all min-step variants kept"""
        key = (frozenset(F), tuple(M))
        if key in s.memo: return s.memo[key]
        rs = s.rd(F, M)
        lf = s.leaf(rs)
        a = lf[1] if lf[0] == "act" else s.S
        cands = [dict(out={r: a for r in rs}, steps=0, first="leaf", desc=lf)]
        Fs = sorted(F)
        if len(Fs) > 1:
            first, rest = Fs[0], Fs[1:]
            for n in range(len(rest)):
                for sub in itertools.combinations(rest, n):
                    A = (first,) + sub; B = tuple(v for v in Fs if v not in A)
                    for pa in s.plans(A, M):
                        for pb in s.plans(B, M):
                            o = dict(pa["out"]); o.update(pb["out"])
                            cands.append(dict(out=o, steps=1 + max(pa["steps"], pb["steps"]), first="ask",
                                              desc=("ask", A, B, pa["desc"], pb["desc"])))
        if s.meas and len(M) > 1:
            subs = [s.plans(F, (m,)) for m in M]
            for combo in itertools.product(*subs):
                o = {}
                for p in combo: o.update(p["out"])
                cands.append(dict(out=o, steps=1 + max(p["steps"] for p in combo), first="measure",
                                  desc=("measure",) + tuple(p["desc"] for p in combo)))
        # prune dominated
        und = [c for c in cands if not any(s.pk(d["out"], c["out"], rs) == "xdom" for d in cands)]
        # keep min steps per equal class (all variants with that min)
        res = []
        for c in und:
            eq = [d for d in und if s.pk(d["out"], c["out"], rs) == "tie"]
            if c["steps"] == min(d["steps"] for d in eq): res.append(c)
        s.memo[key] = res
        return res
    def classes(s, ps, rs):
        cl = []
        for p in ps:
            for c in cl:
                if s.pk(c[0]["out"], p["out"], rs) == "tie": c.append(p); break
            else: cl.append([p])
        return cl
    def run(s):
        rs = s.R
        if not any(r in s.feas[o] for o in s.O for r in rs):
            return dict(case="1")
        ps = s.plans(tuple(s.F), tuple(s.M))
        cl = s.classes(ps, rs)
        if len(cl) > 1:
            return dict(case="6", why="several classes", cl=cl)
        c = cl[0]
        mn = min(p["steps"] for p in c)
        best = [p for p in c if p["steps"] == mn]
        # landing X everywhere with the class outcome (acts only, strict reading)
        outv = best[0]["out"]
        land = [o for o in s.O if s.pk({r: o for r in rs}, outv, rs) == "tie"]
        leafp = [p for p in best if p["first"] == "leaf"]
        res = dict(cl=cl, best=best, land=land)
        if leafp and leafp[0]["desc"][0] == "act":
            d = leafp[0]["desc"]
            res.update(case="2" if d[2] == "one" else "3", act=d[1]); return res
        # every-branch-ends-with-X landing (acts only): a min-step plan whose leaves are all acts of X
        def leaves(d):
            if d[0] == "ask": return leaves(d[3]) + leaves(d[4])
            if d[0] == "measure": return sum((leaves(x) for x in d[1:]), [])
            return [d]
        for p in c:
            lv = leaves(p["desc"])
            if all(x[0] == "act" for x in lv) and len({x[1] for x in lv}) == 1:
                res.update(case="3", act=lv[0][1], via="every branch"); return res
        if leafp:
            kd = leafp[0]["desc"][1]
            res.update(case={"objective": "6", "input": "7", "infeasible": "1?"}.get(kd, "GAP:" + kd), held=kd)
            res["literal_land"] = land  # options whose landing has the held class's outcome (literal reading of case 3)
            return res
        if any(p["first"] == "measure" for p in best):
            res.update(case="4"); return res
        asks = [p for p in best if p["first"] == "ask"]
        res.update(case="5", plan=asks[0]["desc"], nasks=len({(p['desc'][1]) for p in asks})); return res

def desc_str(d):
    if d[0] == "ask": return f"ask {d[1]}|{d[2]} -> [{desc_str(d[3])}; {desc_str(d[4])}]"
    if d[0] == "measure": return "measure -> [" + "; ".join(desc_str(x) for x in d[1:]) + "]"
    if d[0] == "act": return f"{d[1]}"
    return f"hold({d[1]})"

def show(res):
    s = "case " + res["case"]
    if "act" in res: s += " " + res["act"] + (" (every branch)" if res.get("via") else "")
    if res["case"] == "5": s += " " + desc_str(res["plan"]) + (f"  [{res['nasks']} first asks tie]" if res['nasks'] > 1 else "")
    if res["case"] == "4": s += " " + desc_str([p for p in res["best"] if p["first"] == "measure"][0]["desc"])
    if res["case"] == "6" and res.get("why"): s += " (" + res["why"] + ": " + " / ".join(desc_str(c[0]["desc"]) for c in res["cl"]) + ")"
    if "held" in res: s += f" held {res['held']}; literal case-3 landings {res['literal_land']}"
    return s

def t(d, R):
    return {k: dict(zip(R, v)) for k, v in d.items()}
F2 = [(0, 0), (1, 0)]; F3 = [(0, 0), (1, 0), (2, 0)]; F4 = [(0, 0), (1, 0), (2, 0), (3, 0)]
P4 = [(1, 1), (1, 2), (2, 1), (2, 2)]
EXC = lambda *o: {x: set() for x in o}
tabs = [
 ("r5 2a", T(t({"S": [(0,), (0,)], "A": [(2,), (1,)], "B": [(1,), (2,)], "D": [(3,), (-1,)]}, F2)), "5 (D, B)"),
 ("r5 2b", T(t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, -1), (3, -1)]}, F2)), None),
 ("r6 B1 restart", T(t({"S": [(2, 0)], "Y": [(0, 2)]}, [(0, 0)])), None),
 ("r6 B2 (S excl)", T(t({"S": [(9,)] * 3, "A": [(3,), (2,), (1,)], "B": [(1,), (3,), (2,)], "D": [(2,), (1,), (3,)]}, F3), EXC("S")), "5 (A, B, D)"),
 ("r6 B2 S feasible 0 (r16 B2)", T(t({"S": [(0,)] * 3, "A": [(3,), (2,), (1,)], "B": [(1,), (3,), (2,)], "D": [(2,), (1,), (3,)]}, F3)), None),
 ("r6 B3 all excluded", T(t({"S": [(0, 0)], "X": [(2, 0)], "Y": [(0, 2)]}, [(0, 0)]), EXC("S", "X", "Y")), None),
 ("r7 T1", T(t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(2, 2), (4, -1)]}, F2)), None),
 ("r7 T2", T(t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 4), (-1, -1)], "E": [(5, 0), (-1, -1)]}, F2)), "5 (hold f0, B f1)"),
 ("r8 2a", T(t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2)), None),
 ("r8 2b", T(t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 3), (3, -1)]}, F2)), "5 (D, B)"),
 ("r9 N1 m measurable", T(t({"S": [(0,)] * 4, "A": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4), measurable=True), "4"),
 ("r9 N1 m not measurable", T(t({"S": [(0,)] * 4, "A": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4)), "7"),
 ("r9 N2 S dominated", T(t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, F2)), "5 (A, B)"),
 ("r9 N2 S excluded", T(t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, F2), EXC("S")), "6"),
 ("r10 U1", T(t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2)), "5 (S, B)"),
 ("r10 U2", T(t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(1.5, 1.5), (2, 2)]}, F2)), "5 (S, B)"),
 ("r10 correlated, measurable", T(t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)]), measurable=True), "4 (B x0, A x1)"),
 ("r10 correlated, not measurable", T(t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)])), None),
 ("n105 r20 S,D,E", T(t({"S": [(1, 0)], "D": [(2, 1)], "E": [(0, 3)]}, [(0, 0)])), "3 D"),
 ("n105 r20 restart", T(t({"S": [(2, 1)], "E": [(0, 3)]}, [(0, 0)])), "6"),
 ("r11 V1", T(t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 0), (3, 1.5)]}, F2)), "6"),
 ("r11 X1", T(t({"S": [(1, 1)] * 2, "A": [(3, 3), (2, 2)], "B": [(2, 2), (3, 3)], "D": [(4, 2), (0, 0)]}, F2)), "5 (hold f0, B f1)"),
 ("r11 W1", T(t({"S": [(3,), (3,), (0,)], "B": [(2,), (1,), (5,)], "D": [(1,), (2,), (5,)]}, F3)), "5 (S, S, {B,D})"),
 ("r11 B2 (m not meas)", T(t({"S": [(1,), (0,), (0,), (0,)], "A": [(0,), (0,), (0,), (1,)]}, [(0, 0), (0, 1), (1, 0), (1, 1)])), "5"),
 ("r12 B1 S-in", T(t({"S": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)], "D": [(1, 0), (1, 0)], "A": [(-1, -1), (-1, -1)]}, F2)), "6"),
 ("r12 W1", T(t({"S": [(1,), (1,)], "B": [(2,), (0,)], "D": [(0,), (2,)]}, F2)), "5"),
 ("r12 W2", T(t({"S": [(1,), (1,)], "X": [(3,), (1,)], "Y": [(0,), (3,)], "Z": [(1,), (2,)]}, F2)), "5"),
 ("r12 W3", T(t({"S": [(1,), (1,), (1,)], "B": [(2,), (0,), (1,)], "D": [(2,), (1,), (0,)]}, F3)), "5 (B f0, S else)"),
 ("r13 B1 example", T(t({"S": [(0,), (1,), (1,)], "B": [(1,), (1,), (0,)], "D": [(2,), (0,), (0,)]}, F3)), "5 (D f0, S else)"),
 ("r13 asks traded off", T(t({"S": [(0, 1), (1, 1), (0, 1)], "A": [(0, 0), (1, 2), (1, 1)], "B": [(1, 1), (2, 2), (0, 0)], "D": [(1, 2), (0, 0), (0, 0)]}, F3)), "5 (D, B, A)"),
 ("r13 B3 f=f1", T(t({"S": [(1,), (0,), (1,)], "B": [(0,), (2,), (0,)]}, F3)), "5"),
 ("r13 B3 P and Q", T(t({"S": [(1,)] * 4, "B": [(2,), (0,), (0,), (0,)]}, F4)), "5"),
 ("r13 B6", T(t({"S": [(0,), (0,)], "A": [(1,), (1,)]}, F2), {"A": {0}}), "5"),
 ("r13 E2", T(t({"S": [(1,), (1,)], "X": [(2,), (2,)], "Y": [(2,), (2,)], "Z": [(3,), (0,)], "W": [(0,), (3,)]}, F2)), None),
 ("r14 Q1", T(t({"S": [(0,), (1,), (0,)], "A": [(2,), (0,), (-1,)], "K": [(1,), (1.5,), (-1,)], "B": [(-1,), (2,), (2,)]}, F3)), "5 (A f0, B else)"),
 ("r14 B4", T(t({"S": [(0,), (0,), (0,)], "A": [(0,), (0,), (0,)], "B": [(0,), (1,), (0,)], "D": [(1,), (0,), (1,)]}, F3)), "5"),
 ("r15 B1 example", T(t({"S": [(1, 0), (1, 0)], "E": [(0, 1), (2, 2)]}, F2)), "5 (hold f0, E f1)"),
 ("r15 case-7 example", T(t({"S": [(0,), (0,), (1,)], "B": [(0,), (1,), (0,)], "D": [(1,), (0,), (0,)]}, F3)), "5 (D, B, S)"),
 ("r15 B1 second-branch ex", T(t({"S": [(1, 1), (1, 2), (0, 0)], "A": [(2, 2), (2, 1), (2, 2)], "B": [(0, 0), (1, 2), (0, 2)], "D": [(2, 1), (1, 2), (0, 0)]}, F3), {"D": {0, 1}}), None),
 ("r15 B2 quantity (q<1.5, =1.5, >1.5)", T(t({"S": [(1.5,)] * 3, "A": [(0.75,), (1.5,), (2.25,)]}, F3)), "5 (S below, A above)"),
 ("r16 B3", T(t({"S": [(0,), (0,)], "X": [(1,), (1,)]}, F2), {"S": set(), "X": {0}}), "3 X"),
]

def sub(tb, F, M):
    V = {o: {r: v for r, v in d.items() if r[0] in F and r[1] in M} for o, d in tb.V.items()}
    x = T(V, None, measurable=tb.meas and len(M) > 1)
    x.feas = {o: {r for r in f if r[0] in F and r[1] in M} for o, f in tb.feas.items()}
    return x

def rule_outcome(tb):
    r = tb.run()
    if r["case"] in ("2", "3"): return {q: r["act"] for q in tb.R}, r
    if r["case"] in ("4", "5"): return r["best"][0]["out"], r
    if r["case"] == "6" and r.get("why"): return None, r
    return {q: tb.S for q in tb.R}, r

def gen(rnd, nF, nM, nO, nc, pexc, meas):
    R = [(f, m) for f in range(nF) for m in range(nM)]
    V = {o: {r: tuple(rnd.randint(0, 2) for _ in range(nc)) for r in R} for o in "SABDE"[:nO]}
    tb = T(V, None, measurable=meas)
    tb.feas = {o: {r for r in R if rnd.random() > pexc} for o in V}
    return tb

print("0. Tables of reviews 5 to 16 under round 9")
for name, tb, want in tabs:
    print(f"  {name}: {show(tb.run())}" + (f"   [note: {want}]" if want else ""))
X = tabs[33][1].V
print("  r13 E2 restart, X as S:", show(T({"S": X["X"], "Y": X["Y"], "Z": X["Z"], "W": X["W"]}).run()))

print("\n1. Searches (random; seeds fixed)")
def search(N, seed, **kw):
    rnd = random.Random(seed); cnt = collections.Counter()
    for _ in range(N):
        tb = gen(rnd, **kw); r = tb.run(); c = r["case"]
        cnt["case " + c] += 1
        if c == "6" and r.get("why"):
            o1, o2 = r["cl"][0][0]["out"], r["cl"][1][0]["out"]
            diff = [q for q in tb.R if tb.pr(o1[q], o2[q], q) != "eq"]
            within = any(tb.pr(o1[a], o2[a], a) == "x" and tb.pr(o1[b], o2[b], b) == "y" and a[0] == b[0] for a in diff for b in diff)
            cnt["6, several classes" + (": they flip within one fact value (across m only)" if within else "")] += 1
        if c == "5":
            if r["nasks"] > 1: cnt["5, fewest-step plans begin with different asks"] += 1
        if c == "7" and tb.meas: cnt["7 with a measurable input"] += 1
        if "held" in r:
            cnt["held root (landing S has the class's outcome: literal case 3)"] += 1
            if not all(q in tb.feas["S"] or not any(q in tb.feas[o] for o in tb.O) for q in tb.R):
                cnt["held root with S not admissible (literal case 3 lands an excluded S)"] += 1
    print(" ", kw, N)
    for k in sorted(cnt): print("     ", k, cnt[k])
search(20000, 1, nF=3, nM=1, nO=4, nc=1, pexc=0.0, meas=False)
search(20000, 2, nF=3, nM=1, nO=4, nc=2, pexc=0.15, meas=False)
search(10000, 3, nF=2, nM=2, nO=3, nc=1, pexc=0.1, meas=False)
search(10000, 4, nF=2, nM=2, nO=3, nc=2, pexc=0.1, meas=True)
search(10000, 5, nF=1, nM=2, nO=3, nc=1, pexc=0.25, meas=False)

print("\n2. Time consistency: every node of each chosen case-4/5 plan against the rule run on that node's set")
def walk(d, F, M, tb, out):
    out.append((F, M, d))
    if d[0] == "ask": walk(d[3], set(d[1]), M, tb, out); walk(d[4], set(d[2]), M, tb, out)
    if d[0] == "measure":
        for m, x in zip(tb.M, d[1:]): walk(x, F, {m}, tb, out)
rnd = random.Random(21); c = collections.Counter()
for i in range(6000):
    kw = dict(nF=rnd.choice([2, 3]), nM=rnd.choice([1, 2]), nO=rnd.choice([3, 4]), nc=rnd.choice([1, 2]), pexc=rnd.choice([0, 0.15]), meas=rnd.random() < 0.5)
    tb = gen(rnd, **kw); r = tb.run()
    if r["case"] not in ("4", "5"): continue
    p = [q for q in r["best"] if q["first"] == ("measure" if r["case"] == "4" else "ask")][0]
    nodes = []; walk(p["desc"], set(tb.F), set(tb.M), tb, nodes)
    for F, M, d in nodes[1:]:
        st = sub(tb, F, M); ro, rr = rule_outcome(st); so = {q: p["out"][q] for q in st.R}
        c["nodes"] += 1
        if ro is None or st.pk(ro, so, st.R) != "tie": c["node outcome differs from the rule on that set"] += 1
        if d[0] == "hold" and d[1].startswith("NONE"): c["held row with no kind (no route)"] += 1
print(" ", dict(c))

print("\n3. Plans compared by values where every act fails a row, against round 9's 'two that fail are equal'")
rnd = random.Random(9); d = collections.Counter(); shown = 0
for _ in range(20000):
    kw = dict(nF=rnd.choice([2, 3]), nM=1, nO=4, nc=rnd.choice([1, 2]), pexc=0.3, meas=False)
    tb = gen(rnd, **kw); a = tb.run()
    tb2 = T(tb.V, None, plan_infeasible_values=True); tb2.feas = tb.feas; b = tb2.run()
    d["same case" if a["case"] == b["case"] else f"{a['case']} -> {b['case']}"] += 1
print(" ", dict(d))
R3 = [(0, 0), (1, 0), (2, 0)]
e = T(t({"S": [(1,), (0,), (1,)], "A": [(1,), (2,), (0,)], "B": [(2,), (1,), (1,)], "D": [(1,), (2,), (1,)]}, R3)); e.feas = {"S": {(1, 0), (2, 0)}, "A": set(), "B": {(2, 0)}, "D": {(2, 0)}}
print("  example (nothing feasible at f0; only S at f1):", show(e.run()), "| on {f0, f2} alone:", show(sub(e, {0, 2}, {0}).run()))

print("\n4. Hand examples")
R2 = [(0, 0), (0, 1)]
g = T(t({"S": [(0,), (0,)], "X": [(1,), (1,)]}, R2)); g.feas = {"S": {(0, 1)}, "X": {(0, 0)}}
print("  gap A (S fails at m0, X at m1, m not measurable):", show(g.run()))
g3 = T(t({"S": [(2,), (0,), (0,), (0,)], "A": [(0,), (1,), (1,), (1,)], "B": [(0,), (0,), (0,), (2,)]}, P4 and [(0, 0), (0, 1), (1, 0), (1, 1)]))
print("  gap B (one coordinate, m not measurable):", show(g3.run()))
h = T(t({"S": [(2, 2), (1, 1)], "A": [(1, 1), (3, 2)], "B": [(9, 9), (2, 3)]}, R2), measurable=True); h.feas["B"] = {(0, 1)}
print("  case 7 with m measurable:", show(h.run()), "| at m0:", show(sub(h, {0}, {0}).run()), "| at m1:", show(sub(h, {0}, {1}).run()))
s6 = T(t({"S": [(1,), (1,), (0,), (1,)], "A": [(2,), (1,), (1,), (1,)], "B": [(0,), (2,), (2,), (2,)]}, [(0, 0), (0, 1), (1, 0), (1, 1)])); s6.feas["S"] = set(s6.R) - {(1, 1)}; s6.feas["A"] = set(s6.R) - {(1, 1)}
r = s6.run(); print("  case 6, several classes across m only:", show(r), [[c[0]["out"][q] for q in s6.R] for c in r["cl"]])

print("\n5. Quotes")
def show_git(path):
    return subprocess.run(["git", "show", f"{C}:{path}"], capture_output=True, text=True).stdout
def find(text, pat, width=260):
    m = re.search(pat, text, re.S)
    print("    NOT FOUND: " + pat if not m else "    ..." + text[m.start():m.end() + width].replace("\n", " ") + "...")
n111 = show_git("docs/theory/111-a4-comparison-exits-resolution.md")
find(n111, r"Where one class remains, a plan of it with the fewest steps", 330)
find(n111, r"A plan's \*\*outcome\*\*", 60)
find(n111, r"3\. \*\*Switch\.\*\*", 520)
find(n111, r"otherwise \*\*holding\*\*", 520)
find(n111, r"When acts are compared at a reading", 200)
find(n111, r"Outcomes are compared reading by reading", 120)
find(n111, r"7\. \*\*Held\.\*\*", 300)
find(n111, r"\*\*Case 7\*\* holds only", 120)
find(n111, r"For several classes of plans", 260)
find(n111, r"Review 16's B3 table", 120)
find(n111, r"A5's unknown \(its proposition or cut", 160)
find(n111, r"R5 \(c\)'s \"The two options", 120)
find(n111, r"No stored draft is in either position today", 160)
ra = show_git("docs/research-asks.md")
find(ra, r"records that it waits on note 111 while the status quo runs", 20)
ask = show_git("procedure/ask.py")
find(ask, r"x, y = \(opt\[o\] for o in u\[\"comparison\"\]\)", 300)
