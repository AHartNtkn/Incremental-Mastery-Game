#!/usr/bin/env python3
"""Reproduce the computations of theory review 14 of note 111 (round 7, reader B).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-14-check.py [commit]

Reads git objects only (default commit 564781a7: notes 111 and 109 at the end of round 7).
Implements round 7's cases 1 to 7 on finite tables (no infinite family). A table maps each
option to {reading: tuple of coordinate values}; a reading is (f, m): f the value of the open
facts, m a measured input (one value when there is none). Prints:
  0. every table of reviews 5 to 12 (and note 105 review 20's S, D, E) under round 7;
  1. exhaustive searches: the case distribution; that case 5's two acts differ; that each cell's
     act is what the whole rule gives on that cell's readings; how often several splits pass and
     disagree, and among those how often one split's outcome dominates the other's at every
     reading (B1); case-7 positions with a disagreeing pair of splits and a case-6 value (E2);
     the effect of reading a quantity's splits as cuts only (E3);
  2. quotes for the findings.
"""
import itertools, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "564781a7"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=260):
    m = re.search(pat, text, re.S)
    if not m:
        print("    NOT FOUND:", pat)
        return
    print("    …" + text[m.start():m.end() + width].replace("\n", " ") + "…")


n111 = show("docs/theory/111-a4-comparison-exits-resolution.md")
n109 = show("docs/theory/109-held-status-quo-resolution.md")
n105 = show("docs/theory/105-usable-answers-resolution.md")


def ge(a, b):
    return all(p >= q for p, q in zip(a, b))


def at(x, y):
    a, b = ge(x, y), ge(y, x)
    return "eq" if a and b else "x" if a else "y" if b else "to"


def kind(T, X, Y, rs):
    s = {at(T[X][r], T[Y][r]) for r in rs}
    if "to" in s:
        return "traded off"
    if "x" in s and "y" in s:
        return "unseparated"
    return "X dom" if "x" in s else "Y dom" if "y" in s else "tie"


def setup(T, rs, exc, S="S"):
    live = [k for k in T if k not in exc]
    dom = {y for y in live for x in live if x != y and kind(T, x, y, rs) == "X dom"}
    classes = []
    for k in live:
        if k in dom:
            continue
        for c in classes:
            if kind(T, c[0], k, rs) == "tie":
                c.append(k)
                break
        else:
            classes.append([k])
    s_out = S in exc or S in dom
    if S in exc:
        cs = classes
    elif s_out:
        cs = [c for c in classes if kind(T, c[0], S, rs) == "X dom"]
    else:
        cs = []
    return live, classes, s_out, cs


def act(T, rs, exc, S="S"):
    """Round 7: an answer has an act when case 2 or 3, run on the readings it leaves, applies.
    Returns (case, class) or None."""
    live, classes, s_out, cs = setup(T, rs, exc, S)
    if not live:
        return None
    if len(classes) == 1 and len(classes[0]) == 1:
        return ("2", tuple(classes[0]))
    if s_out and len(cs) == 1:
        return ("3", tuple(cs[0]))
    return None


def six_position(T, rs, exc, S="S"):
    live, classes, s_out, cs = setup(T, rs, exc, S)
    if act(T, rs, exc, S):
        return False
    if not s_out:
        return any(kind(T, a[0], b[0], rs) == "traded off" for a, b in itertools.combinations(classes, 2)) or (
            len(classes) == 1 and len(classes[0]) > 1)
    return any(kind(T, a[0], b[0], rs) == "traded off" for a, b in itertools.combinations(cs, 2))


def fvals(R):
    return sorted({r[0] for r in R})


def cell(R, vs):
    return [r for r in R if r[0] in vs]


def splits(R, cuts_only=False):
    fs = fvals(R)
    out = []
    if cuts_only:
        for k in range(1, len(fs)):
            out.append((tuple(fs[:k]), tuple(fs[k:])))
        return out
    first, rest = fs[0], fs[1:]
    for n in range(0, len(rest)):
        for sub in itertools.combinations(rest, n):
            a = (first,) + sub
            b = tuple(v for v in fs if v not in a)
            if b:
                out.append((a, b))
    return out


def outcome(T, R, sp, acts):
    """Value at each reading of the act the ask takes there."""
    o = {}
    for side, a in zip(sp, acts):
        for r in cell(R, side):
            o[r] = T[a[1][0]][r]
    return o


def matters(T, R, exc, S="S"):
    live, classes, s_out, cs = setup(T, R, exc, S)
    rem = [m for c in classes for m in c]
    for r1, r2 in itertools.combinations(R, 2):
        if r1[0] == r2[0] and r1[1] != r2[1]:
            for x, y in itertools.combinations(rem, 2):
                if at(T[x][r1], T[y][r1]) != at(T[x][r2], T[y][r2]):
                    return True
    return False


def analyse(T, R=None, exc=(), S="S", measurable=False, cuts_only=False):
    R = R or list(next(iter(T.values())).keys())
    live, classes, s_out, cs = setup(T, R, exc, S)
    res = dict(classes=classes, s_out=s_out, cs=cs)
    if not live:
        res["case"] = "1"; return res
    a = act(T, R, exc, S)
    if a:
        res["case"] = a[0]; res["act"] = a[1]; return res
    if measurable and len({r[1] for r in R}) > 1 and matters(T, R, exc, S):
        res["case"] = "4"; return res
    passing = []
    for sp in splits(R, cuts_only):
        acts = [act(T, cell(R, side), exc, S) for side in sp]
        if all(acts):
            passing.append((sp, acts))
    res["passing"] = passing
    if passing:
        outs = [outcome(T, R, sp, acts) for sp, acts in passing]
        agree = all(o[r] == outs[0][r] for o in outs for r in R)
        if agree:
            res["case"] = "5"; return res
        res["case"] = "7"; res["why"] = "splits disagree"; res["outs"] = outs
        res["six_value"] = any(six_position(T, cell(R, (v,)), exc, S) for v in fvals(R))
        return res
    if any(six_position(T, cell(R, (v,)), exc, S) for v in fvals(R)):
        res["case"] = "6"; return res
    res["case"] = "7"; res["why"] = "no split"; return res


def t(d, R):
    return {k: dict(zip(R, v)) for k, v in d.items()}


F2 = [(0, 0), (1, 0)]
F3 = [(0, 0), (1, 0), (2, 0)]
P4 = [(1, 1), (1, 2), (2, 1), (2, 2)]


def fmt_pass(res):
    return [(sp, [a[1] for a in acts]) for sp, acts in res.get("passing", [])]


print("0. Tables of reviews 5 to 12 under round 7 (what round 7's text says, where it says one)")
tabs = [
    ("r5 2a", t({"S": [(0,), (0,)], "A": [(2,), (1,)], "B": [(1,), (2,)], "D": [(3,), (-1,)]}, F2), (), False, "5"),
    ("r5 2b", t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, -1), (3, -1)]}, F2), (), False, None),
    ("r6 B1 placement restart (S = X, Y)", t({"S": [(2, 0)], "Y": [(0, 2)]}, [(0, 0)]), (), False, None),
    ("r6 B2 (S excluded, three classes)", t({"S": [(9,)] * 3, "A": [(3,), (2,), (1,)], "B": [(1,), (3,), (2,)], "D": [(2,), (1,), (3,)]}, F3), ("S",), False, None),
    ("r6 B3 all excluded", t({"S": [(0, 0)], "X": [(2, 0)], "Y": [(0, 2)]}, [(0, 0)]), ("S", "X", "Y"), False, "1"),
    ("r7 T1", t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(2, 2), (4, -1)]}, F2), (), False, None),
    ("r7 T2", t({"S": [(0, 0)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 4), (-1, -1)], "E": [(5, 0), (-1, -1)]}, F2), (), False, None),
    ("r8 2a", t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2), (), False, None),
    ("r8 2b", t({"S": [(0, 0)] * 2, "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 3), (3, -1)]}, F2), (), False, None),
    ("r9 N1 (S out), m measurable", t({"S": [(0,)] * 4, "A": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4), (), True, "4"),
    ("r9 N1 (S out), m not measurable", t({"S": [(0,)] * 4, "A": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4), (), False, "7"),
    ("r9 N1 (S = A, in), m not measurable", t({"S": [(2,), (1,), (1,), (2,)], "B": [(1,), (2,), (2,), (1,)]}, P4), (), False, "7"),
    ("r9 N2 (S dominated)", t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, F2), (), False, "5"),
    ("r9 N2 (S excluded)", t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, F2), ("S",), False, "6"),
    ("r10 U1 (S in)", t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, F2), (), False, "5"),
    ("r10 U2 (S in)", t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(1.5, 1.5), (2, 2)]}, F2), (), False, "5"),
    ("r10 B1 (fact and input correlated), m measurable", t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)]), (), True, None),
    ("n105 r20 S, D, E", t({"S": [(1, 0)], "D": [(2, 1)], "E": [(0, 3)]}, [(0, 0)]), (), False, "3"),
    ("n105 r20 restart (D as S)", t({"S": [(2, 1)], "E": [(0, 3)]}, [(0, 0)]), (), False, "6"),
    ("r11 V1 (S in)", t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 0), (3, 1.5)]}, F2), (), False, "6"),
    ("r11 X1 (S dominated)", t({"S": [(1, 1)] * 2, "A": [(3, 3), (2, 2)], "B": [(2, 2), (3, 3)], "D": [(4, 2), (0, 0)]}, F2), (), False, "6"),
    ("r11 W1 (S in)", t({"S": [(3,), (3,), (0,)], "B": [(2,), (1,), (5,)], "D": [(1,), (2,), (5,)]}, F3), (), False, "5"),
    ("r11 B2 (both separate, m not measurable)", t({"S": [(1,), (0,), (0,), (0,)], "A": [(0,), (0,), (0,), (1,)]}, [(0, 0), (0, 1), (1, 0), (1, 1)]), (), False, "5"),
    ("r12 B1 S-in example", t({"S": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)], "D": [(1, 0), (1, 0)], "A": [(-1, -1), (-1, -1)]}, F2), (), False, None),
    ("r12 W1 (S in)", t({"S": [(1,), (1,)], "B": [(2,), (0,)], "D": [(0,), (2,)]}, F2), (), False, "5"),
    ("r12 W2 (S dominated)", t({"S": [(1,), (1,)], "X": [(3,), (1,)], "Y": [(0,), (3,)], "Z": [(1,), (2,)]}, F2), (), False, "5"),
    ("r12 W3 (S in)", t({"S": [(1,), (1,), (1,)], "B": [(2,), (0,), (1,)], "D": [(2,), (1,), (0,)]}, F3), (), False, "5"),
]
for name, T, exc, meas, want in tabs:
    res = analyse(T, exc=exc, measurable=meas)
    extra = ""
    if res["case"] == "5":
        extra = " splits " + str(fmt_pass(res))
    if res["case"] == "7":
        extra = " (" + res["why"] + ")"
    flag = "" if want is None else ("  matches the note" if res["case"] == want else f"  <-- note says {want}")
    print(f"  {name}: case {res['case']}{extra}{flag}")
T = tabs[9][1]
for m in (1, 2):
    rr = {k: {r: v for r, v in d.items() if r[1] == m} for k, d in T.items()}
    print(f"  N1 after measuring m = {m}: case {analyse(rr)['case']}")
T = tabs[16][1]
print("  r10 B1 correlated, m not measurable: case", analyse(T)["case"], fmt_pass(analyse(T)))


# ---- exhaustive searches ----
def search(name, R, vals, nopt=4, cuts_check=False):
    st = dict(cases={}, same_act=0, mismatch=0, disagree=0, dom=0, dom_ex=None, trd=0, six_in_dis=0,
              six_ex=None, cut_diff={}, cut_ex=None, n=0)
    rows = list(itertools.product(vals, repeat=len(R)))
    names = "SABD"[:nopt]
    for combo in itertools.product(rows, repeat=nopt):
        T = {n: dict(zip(R, c)) for n, c in zip(names, combo)}
        for exc in ((), ("S",)):
            st["n"] += 1
            res = analyse(T, R, exc)
            k = res["case"] + ("/" + res["why"] if "why" in res else "")
            st["cases"][k] = st["cases"].get(k, 0) + 1
            if res["case"] == "5":
                for sp, acts in res["passing"]:
                    if set(acts[0][1]) & set(acts[1][1]):
                        st["same_act"] += 1
                    for side, a in zip(sp, acts):
                        full = analyse({o: {r: T[o][r] for r in cell(R, side)} for o in T}, cell(R, side), exc)
                        if full["case"] not in ("2", "3") or set(full["act"]) != set(a[1]):
                            st["mismatch"] += 1
            if res.get("why") == "splits disagree":
                st["disagree"] += 1
                outs = res["outs"]
                found = False
                for o1, o2 in itertools.permutations(outs, 2):
                    if all(ge(o1[r], o2[r]) for r in R) and any(o1[r] != o2[r] for r in R):
                        found = True
                if found:
                    st["dom"] += 1
                    st["dom_ex"] = st["dom_ex"] or (T, exc, fmt_pass(res))
                else:
                    st["trd"] += 1
                if res["six_value"]:
                    st["six_in_dis"] += 1
                    st["six_ex"] = st["six_ex"] or (T, exc, fmt_pass(res))
            if cuts_check:
                rc = analyse(T, R, exc, cuts_only=True)
                if rc["case"] != res["case"]:
                    kk = res["case"] + " -> " + rc["case"]
                    st["cut_diff"][kk] = st["cut_diff"].get(kk, 0) + 1
                    st["cut_ex"] = st["cut_ex"] or (T, exc, fmt_pass(res))
    print(f"\n  {name}: {st['n']} positions; cases {dict(sorted(st['cases'].items()))}")
    print(f"    case 5 with the same act on both cells: {st['same_act']}; a cell's act not what the whole rule gives on its readings: {st['mismatch']}")
    print(f"    several splits pass and disagree (case 7): {st['disagree']}; of which one split's outcome dominates another's at every reading: {st['dom']}; traded off: {st['trd']}")
    if st["dom_ex"]:
        T, exc, ps = st["dom_ex"]
        print("      e.g.", {k: [v[r] for r in R] for k, v in T.items()}, "excluded", exc, "passing", ps)
    print(f"    disagreeing positions with a case-6 value (case 7's 'Then each value ... has an act' false): {st['six_in_dis']}")
    if st["six_ex"]:
        T, exc, ps = st["six_ex"]
        print("      e.g.", {k: [v[r] for r in R] for k, v in T.items()}, "excluded", exc, "passing", ps)
    if cuts_check:
        print(f"    case under 'cuts only' for a quantity, where it differs from 'any proposition': {st['cut_diff']}")
        if st["cut_ex"]:
            T, exc, ps = st["cut_ex"]
            print("      e.g.", {k: [v[r] for r in R] for k, v in T.items()}, "excluded", exc, "passing (any proposition)", ps)


print("\n1. Exhaustive searches (S feasible and S excluded)")
search("S,A,B,D; 1 coordinate 0..2; 3 fact values", F3, [(v,) for v in range(3)], 4, cuts_check=True)
search("S,A,B,D; 2 coordinates 0..1; 2 fact values", F2, [(a, b) for a in range(2) for b in range(2)], 4)
search("S,A,B; 2 coordinates 0..1; 3 fact values", F3, [(a, b) for a in range(2) for b in range(2)], 3, cuts_check=True)

print("\n2. B1 worked table: two passing splits, one ask dominating the other")
T = t({"S": [(0,), (1,), (0,)], "A": [(2,), (0,), (-1,)], "K": [(1,), (1.5,), (-1,)], "B": [(-1,), (2,), (2,)]}, F3)
res = analyse(T)
print("  table", {k: [v[r] for r in F3] for k, v in T.items()}, "-> case", res["case"], res.get("why"), fmt_pass(res))
for sp, acts in res["passing"]:
    print("   ", sp, [a[1] for a in acts], [outcome(T, F3, sp, acts)[r] for r in F3])

print("\n3. Quotes")
find(n111, r"Where several splits pass, they give acts equal at every reading they share", 260)
find(n111, r"7\. \*\*Held\.\*\* Otherwise", 520)
find(n111, r"The two acts differ: if one option X", 300)
find(n111, r"A \*\*two-cell split\*\* of the open facts", 160)
find(n111, r"each stated at every value of the open facts where it differs", 200)
find(n111, r"Note 105 R4 is amended", 900)
find(n105, r"An ask has \*\*one unknown\*\*", 400)
find(n105, r"It does limit an ask to one unknown \(R4\)", 200)
find(n105, r"A5's, for more than one unseparated comparison", 60)
find(n111, r"Note 111 reviews 9 to 12's tables", 120)
