#!/usr/bin/env python3
"""Reproduce the quotes and computations of theory review 10 of note 111 (round 5, reader B).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-10-check.py [commit]

Reads git objects only (default commit 0f565d1f: note 111 and note 109 at the end of round 5).
Prints:
  0. reviews 5 to 8's tables run under round 5's cases;
  1. an exhaustive search over small tables (one or two coordinates, values 0..2, two options
     besides S, readings over an open fact f and a measured input x) of which of cases 4, 5 and 6
     fire on each position (disjointness and exhaustiveness), with an example of each overlap
     (B1), and the restart after each answer on every S-out case 5 position;
  2. the same search for S in: positions where round 5 gives case 6 or 7, yet an ask on the
     open fact between S's class and one other class, by the test case 4/5 uses for S out (at
     each reading nothing remaining is ahead of the class that reading selects), lands an option
     that improves on S or keeps S at every answer; with an example table and the restart after
     each answer (B2);
  3. the tied branch with S out: the text that holds S, and note 109 §2 items 1 to 3 (B3);
  4. the editorial items' quotes.
Tables have no infinite family; an unbounded part is not modelled (round 5's part clauses are
checked by hand in the review).
"""
import itertools, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "0f565d1f"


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


# ---- option -> {reading: tuple}; a reading is (f, x): f an open fact, x a measured input.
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


def differ(X, Y):
    """What the flipping readings differ in (pair kinds: 'an open fact, a measured input, or both')."""
    rx = [r for r in X if at(X, Y, r) == "X ahead"]
    ry = [r for r in X if at(X, Y, r) == "Y ahead"]
    d = set()
    if any(a[0] != b[0] for a in rx for b in ry):
        d.add("fact")
    if any(a[1] != b[1] for a in rx for b in ry):
        d.add("input")
    return d


def ahead(X, Y, r):
    return at(X, Y, r) == "X ahead"


def analyse(T, S="S", excluded=()):
    live = {k: v for k, v in T.items() if k not in excluded}
    if not live:
        return dict(fired={"1"}, case="1")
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
    reads = list(T[S].keys())
    out = dict(classes=classes, S_out=s_out, C_S=cs)
    if len(classes) == 1 and len(classes[0]) == 1:
        out.update(fired={"2"}, case="2")
        return out
    if s_out and len(cs) == 1:
        out.update(fired={"3"}, case="3")
        return out
    fired = set()
    pairs = [(a, b) for i, a in enumerate(classes) for b in classes[i + 1:]]
    # case 4 / 5 conditions
    if not s_out and len(classes) == 2 and any(S in c for c in classes):
        a, b = classes
        if kind(live[a[0]], live[b[0]]) == "unseparated":
            d = differ(live[a[0]], live[b[0]])
            if "input" in d:
                fired.add("4")
            if "fact" in d:
                fired.add("5")
    if s_out and len(cs) == 2:
        a, b = cs
        if kind(live[a[0]], live[b[0]]) == "unseparated":
            ok = True
            for r in reads:
                sel = a if ge(live[a[0]][r], live[b[0]][r]) else b
                if any(ahead(live[o], live[sel[0]], r) for o in live):
                    ok = False
            if ok:
                d = differ(live[a[0]], live[b[0]])
                if "input" in d:
                    fired.add("4")
                if "fact" in d:
                    fired.add("5")
    # case 6 conditions
    if not s_out:
        if any(kind(live[a[0]], live[b[0]]) == "traded off" for a, b in pairs) or (
                len(classes) == 1 and len(classes[0]) > 1):
            fired.add("6")
    else:
        if any(kind(live[a[0]], live[b[0]]) == "traded off"
               for i, a in enumerate(cs) for b in cs[i + 1:]):
            fired.add("6")
    out["fired"] = fired or {"7"}
    out["case"] = "/".join(sorted(out["fired"]))
    return out


def restrict(T, rs):
    return {k: {r: v[r] for r in rs} for k, v in T.items()}


def fmt(T):
    return "; ".join(f"{k}=" + ", ".join(f"{r}:{v[r]}" for r in v) for k, v in T.items())


print("0. Reviews 5 to 8's tables under round 5")
R2 = [(0, 0), (1, 0)]  # two readings of an open fact
def t(d):
    return {k: dict(zip(R2, v)) for k, v in d.items()}
tabs = {
    "r5 2a (three classes pairwise unseparated, S dominated)": t({"S": [(0,), (0,)], "A": [(2,), (1,)], "B": [(1,), (2,)], "D": [(3,), (-1,)]}),
    "r5 2b (D traded off with A and B at every reading)": t({"S": [(0, 0), (0, 0)], "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, -1), (3, -1)]}),
    "r7 T1": t({"S": [(0, 0), (0, 0)], "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(2, 2), (4, -1)]}),
    "r7 T2": t({"S": [(0, 0), (0, 0)], "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 4), (-1, -1)], "E": [(5, 0), (-1, -1)]}),
    "r8 2a": t({"S": [(0, 0), (0, 0)], "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}),
    "r8 2b": t({"S": [(0, 0), (0, 0)], "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 3), (3, -1)]}),
    "r6 B2 (three classes, S excluded)": None,
}
for name, T in tabs.items():
    if T is None:
        R3 = [(0, 0), (1, 0), (2, 0)]
        T = {k: dict(zip(R3, v)) for k, v in {"S": [(9,)] * 3, "A": [(3,), (2,), (1,)], "B": [(1,), (3,), (2,)], "D": [(2,), (1,), (3,)]}.items()}
        print(f"  {name}: case", analyse(T, excluded={"S"})["case"])
        continue
    print(f"  {name}: case", analyse(T)["case"])
T = {"S": {(0, 0): (0, 0)}, "X": {(0, 0): (2, 0)}, "Y": {(0, 0): (0, 2)}}
print("  r6 B1 before removal: case", analyse(T)["case"], "| all excluded: case", analyse(T, excluded={"S", "X", "Y"})["case"])

print("\n1. B1: are cases 4, 5 and 6 disjoint? Exhaustive search")
reading_sets = {"fact only {f0,f1}": [(0, 0), (1, 0)], "input only {x0,x1}": [(0, 0), (0, 1)],
                "fact and input move together {(f0,x0),(f1,x1)}": [(0, 0), (1, 1)],
                "product {f0,f1}x{x0,x1}": [(0, 0), (0, 1), (1, 0), (1, 1)]}
vals1 = [(v,) for v in range(3)]
vals2 = [(a, b) for a in range(3) for b in range(3)]
for rname, rs in reading_sets.items():
    counts, example = {}, {}
    vals = vals1 if len(rs) == 4 else vals2
    names = ["S", "A", "B"] if len(rs) == 4 else ["S", "A", "B"]
    for combo in itertools.product(itertools.product(vals, repeat=len(rs)), repeat=len(names)):
        T = {n: dict(zip(rs, c)) for n, c in zip(names, combo)}
        res = analyse(T)
        f = res["fired"]
        key = "/".join(sorted(f))
        counts[key] = counts.get(key, 0) + 1
        if len(f) > 1 and key not in example:
            example[key] = T
    print(f"  readings {rname}: cases fired {dict(sorted(counts.items()))}")
    for key, T in example.items():
        print(f"    overlap {key}: {fmt(T)}")
        a, b = analyse(T)["classes"]
        print(f"      pair {a[0]}-{b[0]}: {kind(T[a[0]], T[b[0]])}, flipping readings differ in {sorted(differ(T[a[0]], T[b[0]]))}")
find(n111, r"Cases 1 to 3 are taken first", 160)
find(n111, r"The derivation names what the readings differ in", 40)
find(n111, r"4\. \*\*A2's exit, measure\.\*\* The pair is unseparated over a measured input", 10)
find(n111, r"5\. \*\*Third exit, built\.\*\* The same conditions as case 4", 70)
print("   round 4's order (18a3d8d9):")
find(show("docs/theory/111-a4-comparison-exits-resolution.md", "18a3d8d9"), r"Taking the first that applies", 10)
find(show("docs/theory/111-a4-comparison-exits-resolution.md", "18a3d8d9"), r"the readings that flip the pair differ in a measured input", 10)
find(show("docs/reviews/theory/111-a4-comparison-exits-review-8.md", C), r"Case 4 before case 5 keeps", 120)

print("  case 5 with S out, fact-only readings: restart after each correct answer")
Rf = reading_sets["fact only {f0,f1}"]
seen, bad = 0, 0
for combo in itertools.product(itertools.product(vals2, repeat=2), repeat=3):
    T = {n: dict(zip(Rf, c)) for n, c in zip(["S", "A", "B"], combo)}
    res = analyse(T)
    if not (res["S_out"] and res["fired"] == {"5"}):
        continue
    seen += 1
    a, b = res["C_S"]
    for r in Rf:
        sel = a if ge(T[a[0]][r], T[b[0]][r]) else b
        rr = restrict(T, [r])
        rs = analyse(rr)
        top = rs.get("C_S") if rs["S_out"] else rs["classes"]
        if not (rs["case"] in ("2", "3") and any(sel[0] in c for c in (top or rs["classes"]))):
            bad += 1
print(f"    S-out case 5 positions: {seen}; answers whose restart is not case 2 or 3 on the selected candidate: {bad}")
print("\n2. B2: S in, a third class, and an ask that is safe by case 5's own S-out test")
R = [(0, 0), (1, 0)]


def ask_safe_S_in(T, S="S"):
    """S in: S's class and one other class B unseparated on the fact; at each reading nothing
    remaining is ahead of the class that reading selects (case 4/5's S-out test)."""
    res = analyse(T, S)
    if res["S_out"] or len(res["classes"]) < 3:
        return None
    sc = next(c for c in res["classes"] if S in c)
    for b in res["classes"]:
        if b is sc or kind(T[S], T[b[0]]) != "unseparated" or differ(T[S], T[b[0]]) != {"fact"}:
            continue
        live = [o for c in res["classes"] for o in c]
        ok = True
        for r in R:
            sel = sc if ge(T[S][r], T[b[0]][r]) else b
            if any(ahead(T[o], T[sel[0]], r) for o in live):
                ok = False
        if ok:
            return b[0]
    return None


count, total, ex = {}, 0, {}
for combo in itertools.product(itertools.product(vals2, repeat=2), repeat=3):
    T = {n: dict(zip(R, c)) for n, c in zip(["S", "B", "D"], combo)}
    res = analyse(T)
    if res["S_out"] or len(res["classes"]) < 3:
        continue
    b = ask_safe_S_in(T)
    if b:
        total += 1
        count[res["case"]] = count.get(res["case"], 0) + 1
        ex.setdefault(res["case"], (T, b))
print(f"  S in, three or more classes, an ask between S and one class safe by case 5's S-out test: {total} tables (S, B, D; two coordinates, values 0..2; two readings of f); round 5's case: {count}")
for case, (T, b) in ex.items():
    print(f"    case {case} example: {fmt(T)}  (ask S vs {b})")
T = {"S": {R[0]: (2, 2), R[1]: (1, 1)}, "B": {R[0]: (1, 1), R[1]: (2, 2)}, "D": {R[0]: (0.5, 0.5), R[1]: (3, -1)}}
print("  table U1 (review 8's 2a with S at A's values, S in):", fmt(T))
print("    pairs:", {f"{a}-{b}": kind(T[a], T[b]) for a, b in [("S", "B"), ("S", "D"), ("B", "D")]})
print("    round 5:", analyse(T)["case"])
for r in R:
    rr = restrict(T, [r])
    print(f"    restart after a correct answer f={r[0]}:", analyse(rr)["case"], "C(S) =", analyse(rr)["C_S"])
T = {"S": {R[0]: (2, 2), R[1]: (1, 1)}, "B": {R[0]: (1, 1), R[1]: (3, 3)}, "D": {R[0]: (1.5, 1.5), R[1]: (2, 2)}}
print("  table U2 (three classes pairwise unseparated, S in, D never ahead of the selected class):", fmt(T))
print("    pairs:", {f"{a}-{b}": kind(T[a], T[b]) for a, b in [("S", "B"), ("S", "D"), ("B", "D")]})
print("    round 5:", analyse(T)["case"])
for r in R:
    rr = restrict(T, [r])
    print(f"    restart after a correct answer f={r[0]}:", analyse(rr)["case"], "C(S) =", analyse(rr)["C_S"])
find(n111, r"either \(S in\) exactly two undominated classes remain", 120)
find(n111, r"\*\*Cases 4 and 5 with S out\*\* extend", 420)
find(n111, r"\*\*Case 7\*\* holds what needs", 200)
find(n111, r"7\. \*\*Held\.\*\* Otherwise", 330)
find(n111, r"6\. \*\*First exit, the objective does not rank\.\*\* With S in", 160)

print("\n3. B3: the tied branch with S out holds S")
find(n111, r"With tied members, the decision is narrowed to the class", 120)
find(n111, r"For tied members, every criterion ranks them equal", 220)
find(n111, r"case 6's tied branch restarts on a refinement of the objective", 120)
find(n111, r"Keeping S while no setting is landed is not a choice", 120)
find(n109, r"1\. Keeping a dominated S is never better", 160)
find(n109, r"2\. Keeping an excluded S breaks", 60)
find(n109, r"3\. \*\*Which candidate is a choice", 240)
find(n109, r"a refinement of the objective for a tied class\)", 120)
find(show("docs/reviews/theory/111-a4-comparison-exits-review-7.md", C), r"\*\*For a pass:\*\* state the tied-class reason", 260)

print("\n4. Editorial")
print("  E1: 'undominated option' in What runs and item 5")
find(n111, r"not one that another option dominates while an undominated option could run there", 20)
find(n109, r"Where the held decision has undominated feasible options", 20)
find(n111, r"compared with nothing", 20)
print("  E2: note 109 §2 item 3 against case 6's 'traded off at some reading'")
find(n111, r"they are \*\*traded off\*\*: traded off at some reading", 20)
find(n109, r"no fact\s+separates", 30)
find(n111, r"An answer that rules those readings out would decide the pair", 100)
