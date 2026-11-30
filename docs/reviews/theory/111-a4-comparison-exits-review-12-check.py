#!/usr/bin/env python3
"""Reproduce the quotes and computations of theory review 12 of note 111 (round 6, reader B).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-12-check.py [commit]

Reads git objects only (default commit 036178f2: notes 111 and 109 at the end of round 6).
Prints:
  0. every earlier table (reviews 5 to 10, note 105 review 20's S, D, E) under round 6's cases;
  1. disjointness: on exhaustive small tables, which of round 6's case conditions hold
     (4/5 split; 6 against 4/5), and the case-7 residual against case 7's "that is" gloss;
  2. B1: case 5 against the cases run on each answer's readings (as if the answer were known);
  3. B1: positions round 6 sends to case 6 or 7 where an ask on one cut, between two classes
     that are not "S's class and one other" (S in) or "both in C(S)" (S dominated), passes
     case 5's own test (at each reading the selected class is at least as good as S and nothing
     remaining is ahead of it) and every answer keeps S or lands an option nothing beats there;
  4. B2: positions with several askable pairs (case 7): are the asks equal at every reading
     (each lands, at each answer, an option equal to the other's) or traded off somewhere;
  5. B3: case-5 positions whose A4 artefact lists more than one unseparated comparison (note 105
     R4's adopted trigger for A5's exit), and the quotes;
  6. editorial quotes.
Tables have no infinite family; unbounded parts and families (N3) are checked by hand.
"""
import itertools, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "036178f2"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=300):
    m = re.search(pat, text, re.S)
    if not m:
        print("    NOT FOUND:", pat)
        return
    print("    …" + text[m.start():m.end() + width].replace("\n", " ") + "…")


n111 = show("docs/theory/111-a4-comparison-exits-resolution.md")
n109 = show("docs/theory/109-held-status-quo-resolution.md")
n105 = show("docs/theory/105-usable-answers-resolution.md")


# option -> {reading: tuple}; a reading is (f, x): f an open fact, x a measured input.
def ge(a, b):
    return all(p >= q for p, q in zip(a, b))


def at(X, Y, r):
    a, b = ge(X[r], Y[r]), ge(Y[r], X[r])
    return "equal" if a and b else "X ahead" if a else "Y ahead" if b else "traded off"


def kind(X, Y):
    s = {at(X, Y, r) for r in X}
    if "traded off" in s:
        return "traded off"
    if "X ahead" in s and "Y ahead" in s:
        return "unseparated"
    return "X dominates" if "X ahead" in s else "Y dominates" if "Y ahead" in s else "tie"


def ahead(X, Y, r):
    return at(X, Y, r) == "X ahead"


def separates(X, Y, idx):
    """Round 6: a variable separates the pair when any two readings that agree on it never
    have X ahead at one and Y ahead at the other."""
    rs = list(X)
    for r1 in rs:
        for r2 in rs:
            if r1[idx] == r2[idx] and ahead(X, Y, r1) and ahead(Y, X, r2):
                return False
    return True


def setup(T, S="S", excluded=()):
    live = {k: v for k, v in T.items() if k not in excluded}
    dom = {y for y in live for x in live if x != y and kind(live[x], live[y]) == "X dominates"}
    classes = []
    for k in [k for k in live if k not in dom]:
        for c in classes:
            if kind(live[c[0]], live[k]) == "tie":
                c.append(k)
                break
        else:
            classes.append([k])
    s_out = S in excluded or S in dom
    if S in excluded:
        cs = classes
    elif s_out:
        cs = [c for c in classes if kind(live[c[0]], live[S]) == "X dominates"]
    else:
        cs = []
    return live, classes, s_out, cs


def selected(live, X, Y, r):
    return X if ge(live[X[0]][r], live[Y[0]][r]) else Y


def nothing_ahead(live, sel, r):
    return not any(ahead(live[o], live[sel[0]], r) for o in live)


def askable_pairs(T, S="S", excluded=()):
    live, classes, s_out, cs = setup(T, S, excluded)
    out = []
    for i, X in enumerate(classes):
        for Y in classes[i + 1:]:
            if kind(live[X[0]], live[Y[0]]) != "unseparated":
                continue
            if not s_out and not (S in X or S in Y):
                continue
            if s_out and not (X in cs and Y in cs):
                continue
            if all(nothing_ahead(live, selected(live, X, Y, r), r) for r in T[S]):
                out.append((X, Y))
    return out


def analyse(T, S="S", excluded=()):
    live, classes, s_out, cs = setup(T, S, excluded)
    res = dict(classes=classes, S_out=s_out, C_S=cs)
    if not live:
        res.update(case="1"); return res
    if len(classes) == 1 and len(classes[0]) == 1:
        res.update(case="2"); return res
    if s_out and len(cs) == 1:
        res.update(case="3"); return res
    ap = askable_pairs(T, S, excluded)
    res["askable"] = ap
    if len(ap) == 1:
        X, Y = ap[0]
        F = separates(live[X[0]], live[Y[0]], 0)
        I = separates(live[X[0]], live[Y[0]], 1)
        res.update(case="5" if F and not I else "4"); return res
    if len(ap) > 1:
        res.update(case="7", why="several askable pairs"); return res
    if not s_out:
        six = any(kind(live[a[0]], live[b[0]]) == "traded off"
                  for i, a in enumerate(classes) for b in classes[i + 1:]) or (
            len(classes) == 1 and len(classes[0]) > 1)
    else:
        six = any(kind(live[a[0]], live[b[0]]) == "traded off"
                  for i, a in enumerate(cs) for b in cs[i + 1:])
    if six:
        res.update(case="6"); return res
    res.update(case="7", why="no askable pair"); return res


def restrict(T, rs):
    return {k: {r: v[r] for r in rs} for k, v in T.items()}


def fmt(T):
    return "; ".join(f"{k}=" + ", ".join(str(v[r]) for r in v) for k, v in T.items())


def t(d, R):
    return {k: dict(zip(R, v)) for k, v in d.items()}


F2 = [(0, 0), (1, 0)]
F3 = [(0, 0), (1, 0), (2, 0)]
P4 = [(1, 1), (1, 2), (2, 1), (2, 2)]

print("0. Earlier tables under round 6")
tabs = [
    ("r5 2a", t({"S": [(0,), (0,)], "A": [(2,), (1,)], "B": [(1,), (2,)], "D": [(3,), (-1,)]}, F2), (), "7"),
    ("r5 2b", t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, -1), (3, -1)]}, F2), (), "5"),
    ("r6 B2 (S excluded, three classes)", t({"S": [(9,)] * 3, "A": [(3,), (2,), (1,)], "B": [(1,), (3,), (2,)], "D": [(2,), (1,), (3,)]}, F3), ("S",), "7"),
    ("r7 T1", t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(2, 2), (4, -1)]}, F2), (), "5"),
    ("r7 T2", t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 4), (-1, -1)], "E": [(5, 0), (-1, -1)]}, F2), (), "7"),
    ("r8 2a", t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2), (), "5"),
    ("r8 2b", t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 3), (3, -1)]}, F2), (), "7"),
    ("r9 N1 (S out)", t({"S": [(0,)] * 4, "A": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4), (), "4"),
    ("r9 N1 (S = A, in)", t({"S": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4), (), "4"),
    ("r9 N2 (S dominated)", t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, F2), (), "5"),
    ("r9 N2 (S excluded)", t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, F2), ("S",), "5"),
    ("r10 U1 (S in)", t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2), (), "5"),
    ("r10 U2 (S in)", t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(1.5, 1.5), (2, 2)]}, F2), (), "5"),
    ("r10 B1 (fact and input together)", t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)]), (), "4"),
    ("n105 r20 S, D, E", t({"S": [(1, 0)], "D": [(2, 1)], "E": [(0, 3)]}, [(0, 0)]), (), "3"),
]
for name, T, exc, want in tabs:
    res = analyse(T, excluded=exc)
    print(f"  {name}: case {res['case']} (required {want})", "" if res["case"] == want else "  <-- differs")
T = {"S": {(0, 0): (0, 0)}, "X": {(0, 0): (2, 0)}, "Y": {(0, 0): (0, 2)}}
print("  r6 B1 placement restart (S = X in, Y traded off): case", analyse({"S": T["X"], "Y": T["Y"]})["case"],
      "| r6 B3 all excluded: case", analyse(T, excluded={"S", "X", "Y"})["case"])
T = t({"S": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4)
for m in (1, 2):
    rr = restrict(T, [r for r in P4 if r[1] == m])
    print(f"  N1 after measuring x = {m}: case", analyse(rr)["case"])
for nm, idx in (("U1", 11), ("U2", 12)):
    T = tabs[idx][1]
    print(f"  {nm} restart after f0:", analyse(restrict(T, [F2[0]]))["case"], "| after f1:",
          analyse(restrict(T, [F2[1]]))["case"], analyse(restrict(T, [F2[1]]))["C_S"])
T = tabs[2][1]
for nm, row in (("S", None),):
    pass



def answers(live, X, Y, R):
    """The two sides of a cut on the fact (fact values ordered) that puts every reading where X is
    ahead on one side and every reading where Y is ahead on the other; each side with the class it
    selects. None if no such cut. (A contiguous cut is stricter than round 6's "separates", which
    an indicator over any set of values meets; items 3 and 4 count only pairs with such a cut.)"""
    fs = sorted({r[0] for r in R})
    for k in fs[:-1]:
        lo = [r for r in R if r[0] <= k]
        hi = [r for r in R if r[0] > k]
        for a, b in ((X, Y), (Y, X)):
            if all(not ahead(live[b[0]], live[a[0]], r) for r in lo) and all(
                    not ahead(live[a[0]], live[b[0]], r) for r in hi):
                return [(lo, a), (hi, b)]
    return None


def consistent(T, exc, X, Y, R, S="S"):
    """Run the cases on each answer's readings, as if the answer were known: the restart must
    land the class the answer selects (case 2 or 3), or, where S's class is selected with S in,
    keep S undominated. Returns the list of (side, selected, restart case) that do not."""
    live, classes, s_out, cs = setup(T, S, exc)
    sides = answers(live, X, Y, R)
    if sides is None:
        return None
    badl = []
    for side, sel in sides:
        rr = analyse(restrict(T, side), S, exc)
        if S in sel and not s_out:
            ok = not rr["S_out"]
        else:
            top = rr["C_S"] if rr["S_out"] else rr["classes"]
            ok = rr["case"] in ("2", "3") and any(sel[0] in c for c in top)
        if not ok:
            badl.append(([r[0] for r in side], sel[0], rr["case"], rr["C_S"]))
    return badl


def wide_pairs(T, S="S", excluded=()):
    """Case 5's own test without the askable-pair membership clause: two classes unseparated, the
    open fact separates them, and at each reading the selected one is at least as good as S
    (S in or dominated) and nothing remaining is ahead of it."""
    live, classes, s_out, cs = setup(T, S, excluded)
    out = []
    for i, X in enumerate(classes):
        for Y in classes[i + 1:]:
            if kind(live[X[0]], live[Y[0]]) != "unseparated" or not separates(live[X[0]], live[Y[0]], 0):
                continue
            ok = True
            for r in T[S]:
                sel = selected(live, X, Y, r)
                if not nothing_ahead(live, sel, r):
                    ok = False
                if S not in excluded and not ge(T[sel[0]][r], T[S][r]):
                    ok = False
            if ok:
                out.append((X, Y))
    return out


spaces = [("S,A,B,D; 1 coord 0..2; 3 readings", F3, [(v,) for v in range(3)]),
          ("S,A,B,D; 2 coords 0..1; 2 readings", F2, [(a, b) for a in range(2) for b in range(2)])]
STATS = {}
for sname, R, vals in spaces:
    st = dict(cases={}, gloss_bad=0, gloss_ex=None, c5=0, c5_bad={}, c5_ex={}, wide={}, wide_ex={},
              sev_tie=0, sev_diff=0, sev_ex=None, c5_many=0)
    rows = list(itertools.product(vals, repeat=len(R)))
    for combo in itertools.product(rows, repeat=4):
        T = {n: dict(zip(R, c)) for n, c in zip("SABD", combo)}
        for exc in ((), ("S",)):
            res = analyse(T, excluded=exc)
            key = res["case"] + ("/" + res["why"] if "why" in res else "")
            st["cases"][key] = st["cases"].get(key, 0) + 1
            live, classes, s_out, cs = setup(T, "S", exc)
            pos = "S in" if not s_out else "S excluded" if exc else "S dominated"
            if res.get("why") == "no askable pair":
                n = len(cs) if s_out else len(classes)
                if n <= 2:
                    st["gloss_bad"] += 1
                    st["gloss_ex"] = st["gloss_ex"] or (T, exc, res)
            if res["case"] == "5":
                st["c5"] += 1
                ks = [kind(live[a], live[b]) for a, b in itertools.combinations(live, 2)]
                if ks.count("unseparated") > 1:
                    st["c5_many"] += 1
                X, Y = res["askable"][0]
                b = consistent(T, exc, X, Y, R)
                if b:
                    k = pos + " -> " + ",".join(sorted({"restart case " + x[2] for x in b}))
                    st["c5_bad"][k] = st["c5_bad"].get(k, 0) + 1
                    st["c5_ex"].setdefault(k, (T, exc, (X[0], Y[0]), b))
            if res["case"] in ("6", "7"):
                w = [p for p in wide_pairs(T, excluded=exc) if consistent(T, exc, p[0], p[1], R) == []]
                if len(w) == 1:
                    k = pos + " -> case " + res["case"] + (" (" + res["why"] + ")" if "why" in res else "")
                    st["wide"][k] = st["wide"].get(k, 0) + 1
                    st["wide_ex"].setdefault(k, (T, exc, w[0]))
            if res.get("why") == "several askable pairs":
                ps = res["askable"]
                if all(separates(live[X[0]], live[Y[0]], 0) and consistent(T, exc, X, Y, R) == [] for X, Y in ps):
                    outs = [[live[selected(live, X, Y, r)[0]][r] for r in R] for X, Y in ps]
                    if all(o == outs[0] for o in outs):
                        st["sev_tie"] += 1
                        st["sev_ex"] = st["sev_ex"] or (T, exc, [(X[0], Y[0]) for X, Y in ps])
                    else:
                        st["sev_diff"] += 1
    STATS[sname] = st

print("\n1. Exhaustive search over two spaces, each with S feasible and with S excluded: S, A, B, D")
print("   with one coordinate, values 0..2, over three readings of a fact (f0 < f1 < f2); and S, A, B, D")
print("   with two coordinates, values 0..1, over two readings of a fact")
for sname, st in STATS.items():
    print(f"  {sname}: cases {dict(sorted(st['cases'].items()))}")
    print(f"    case 7 with no askable pair, outside case 7's gloss (two or fewer classes, or candidate classes): {st['gloss_bad']}")
    if st["gloss_ex"]:
        T, exc, res = st["gloss_ex"]
        print("      e.g.", fmt(T), "excluded", exc, "classes", res["classes"], "C(S)", res["C_S"])
find(n111, r"Cases 1 to 3 are taken first", 230)
find(n111, r"7\. \*\*Held\.\*\* Otherwise", 260)

print("\n2. B1: case 5 against the cases run on each answer's readings")
for sname, st in STATS.items():
    print(f"  {sname}: case 5 on {st['c5']} positions; an answer whose readings, run through the cases, do not land the selected class or keep S: {dict(sorted(st['c5_bad'].items()))}")
    for k, (T, exc, pr, b) in st["c5_ex"].items():
        print(f"    {k}: {fmt(T)} excluded {exc}; ask {pr}; failing answers (fact values, selected, restart case, C(S)): {b}")
T = tabs[10][1]
print("  N2 with S excluded: round 6 case", analyse(T, excluded=("S",))["case"])
for r in F2:
    rr = analyse(restrict(T, [r]), excluded=("S",))
    print(f"    the same table with f = f{r[0]} known: case {rr['case']}, C(S) = {rr['C_S']}")
T = tabs[9][1]
for r in F2:
    rr = analyse(restrict(T, [r]))
    print(f"  N2 with S dominated, f = f{r[0]} known: case {rr['case']}, C(S) = {rr['C_S']}")
find(n111, r"With S out, each determined answer lands the selected candidate", 300)
find(n111, r"What else is traded off with X or Y does not matter\.", 10)
find(n111, r"What else is traded off with the pair does not enter", 80)
find(n111, r"with S out, two candidates in C\(S\) are traded off", 10)
find(n111, r"For a traded-off pair or an unbounded part, no option is best", 120)
find(n109, r"3\. \*\*Which candidate is a choice the objective does not make\.\*\*", 120)
find(n111, r"N2 is case 5 whether S is dominated or excluded", 100)

print("\n3. B2: an ask that passes case 5's test (and the check of item 2) between classes the askable-pair")
print("   definition leaves out")
for sname, st in STATS.items():
    print(f"  {sname}: exactly one such pair, round 6 sends to case 6 or 7: {dict(sorted(st['wide'].items()))}")
    for k, (T, exc, (X, Y)) in st["wide_ex"].items():
        print(f"    {k}: {fmt(T)}  ask {X[0]} vs {Y[0]}")
T = t({"S": [(1,), (1,)], "B": [(2,), (0,)], "D": [(0,), (2,)]}, F2)
print("  table W1 (S in, one coordinate):", fmt(T))
print("    pairs:", {f"{a}-{b}": kind(T[a], T[b]) for a, b in (("S", "B"), ("S", "D"), ("B", "D"))})
print("    round 6:", analyse(T)["case"], analyse(T).get("why"), "| askable pairs:", analyse(T)["askable"])
for r in F2:
    rr = analyse(restrict(T, [r]))
    print(f"    the same table with f = f{r[0]} known: case {rr['case']}, C(S) = {rr['C_S']}")
T = t({"S": [(1,), (1,)], "X": [(3,), (1,)], "Y": [(0,), (3,)], "Z": [(1,), (2,)]}, F2)
print("  table W2 (S dominated by X and Z, not by Y):", fmt(T))
print("    round 6:", analyse(T)["case"], analyse(T).get("why"), "C(S) =", analyse(T)["C_S"])
for r in F2:
    rr = analyse(restrict(T, [r]))
    print(f"    the same table with f = f{r[0]} known: case {rr['case']}, C(S) = {rr['C_S']}")
find(n111, r"An \*\*askable pair\*\* is two classes", 300)
find(n111, r"No ask is built:", 330)

print("\n4. B2: several askable pairs (case 7), each separated by the fact and passing item 2's check:")
print("   are the asks' outcomes equal at every reading?")
for sname, st in STATS.items():
    print(f"  {sname}: equal at every reading {st['sev_tie']}, differing somewhere {st['sev_diff']}")
    if st["sev_ex"]:
        T, exc, ps = st["sev_ex"]
        print("    e.g.", fmt(T), "excluded", exc, "pairs", ps)
T = t({"S": [(1,), (1,), (1,)], "B": [(2,), (0,), (1,)], "D": [(2,), (1,), (0,)]}, F3)
print("  table W3 (S in; readings f0 < f1 < f2 of one fact):", fmt(T))
print("    pairs:", {f"{a}-{b}": kind(T[a], T[b]) for a, b in (("S", "B"), ("S", "D"), ("B", "D"))})
res = analyse(T)
print("    round 6:", res["case"], res.get("why"), [(X[0], Y[0]) for X, Y in res["askable"]])
live = setup(T)[0]
for X, Y in res["askable"]:
    print(f"    ask {X[0]} vs {Y[0]}: sides", [([r[0] for r in side], sel[0]) for side, sel in answers(live, X, Y, F3)])
rr = analyse(restrict(T, [F3[0]]))
print(f"    the same table with f = f0 known: case {rr['case']}, classes {rr['classes']}, C(S) {rr['C_S']}")
find(n111, r"with several askable pairs, which pair to ask about", 200)
find(n111, r"With tied members, keeping S is worse than landing any member", 260)
find(n111, r"So the ask is at least as good as holding at every answer", 60)


print("\n5. B3: case-5 positions whose A4 artefact lists more than one unseparated comparison")
for sname, st in STATS.items():
    print(f"  {sname}: case 5 on {st['c5']} positions; with more than one unseparated comparison listed: {st['c5_many']}")
T = tabs[12][1]
print("  U2:", {f"{a}-{b}": kind(T[a], T[b]) for a, b in (("S", "B"), ("S", "D"), ("B", "D"))}, "-> round 6 case", analyse(T)["case"])
find(n105, r"When A4's artefact lists more than one unseparated comparison", 200)
find(n105, r"The count of unseparated comparisons is the author's A4 list", 200)
find(n111, r"A5's exit for a draft with several unknowns", 60)
find(n111, r"so more than two undominated classes are case 7", 10)
find(n111, r"Review 10's U1 and U2 \(S in\) are case 5", 80)

print("\n6. Editorial")
find(n109, r"A tied candidate class", 160)
find(n111, r"every determined answer lands or narrows to a candidate", 60)
find(n111, r"so the answer keeps S or lands an option at least as good as S", 80)
find(n111, r"Where every unseparated pair has something ahead", 200)
