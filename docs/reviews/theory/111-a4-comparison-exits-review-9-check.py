#!/usr/bin/env python3
"""Reproduce the quotes and computations of theory review 9 of note 111 (round 5, reader A).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-9-check.py [commit]

Reads git objects only (default commit 0f565d1f: note 111 round 5 and note 109 after it).
Prints:
  0. round 5's case texts, and reruns the tables of reviews 5 to 8 under round 5's cases;
  1. B1: cases 4 and 5 both hold where the flipping readings differ in a fact and a measured
     input (table N1), and an ask on the fact alone selects no class there;
  2. B2: the same structure routed to case 5 with S dominated and to case 6 with S excluded
     (table N2), and a random search counting such pairs;
  3. B3: two interleaved infinite families whose records drop every member of both (by hand);
  4. a random search over finite tables for overlaps among cases 4 to 6 and for case-5 positions
     whose determined answers do not each select one class;
  5. editorial quotes.
Readings are pairs (fact value, measured-input value). Finite tables only; families by hand.
"""
import itertools, random, re, subprocess, sys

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


def ge(x, y):
    return all(a >= b for a, b in zip(x, y))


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
    """What the flipping readings differ in: 'fact' and/or 'input' (readings are (f, m))."""
    xa = [r for r in X if at(X, Y, r) == "X ahead"]
    ya = [r for r in X if at(X, Y, r) == "Y ahead"]
    d = set()
    for a in xa:
        for b in ya:
            if a[0] != b[0]:
                d.add("fact")
            if a[1] != b[1]:
                d.add("input")
    return d


def analyse(opts, S, excluded):
    live = {k: v for k, v in opts.items() if k not in excluded}
    dom = {y for y in live for x in live if x != y and kind(live[x], live[y]) == "X dominates"}
    und = [k for k in live if k not in dom]
    classes = []
    for k in und:
        for c in classes:
            if kind(live[c[0]], live[k]) == "tie":
                c.append(k)
                break
        else:
            classes.append([k])
    s_out = S in excluded or S in dom
    if S in excluded:
        cs = classes
    elif S in dom:
        cs = [c for c in classes if kind(live[c[0]], live[S]) == "X dominates"]
    else:
        cs = None
    return live, classes, s_out, cs


def selected(live, cs, r):
    a, b = cs[0][0], cs[1][0]
    return cs[0] if ge(live[a][r], live[b][r]) else cs[1]


def conditions(opts, S, excluded):
    """Round 5: returns ('first', n) for cases 1-3, else the set of cases among 4-6 whose
    conditions hold, plus 7 when none does."""
    live, classes, s_out, cs = analyse(opts, S, excluded)
    K = lambda a, b: kind(live[a[0]], live[b[0]])
    if not live:
        return 1, set(), classes, cs
    if len(classes) == 1 and len(classes[0]) == 1:
        return 2, set(), classes, cs
    if s_out and len(cs) == 1:
        return 3, set(), classes, cs
    hit = set()
    if not s_out:
        pair = len(classes) == 2 and K(*classes) == "unseparated"
        base = pair
        d = differ(live[classes[0][0]], live[classes[1][0]]) if pair else set()
    else:
        pair = len(cs) == 2 and K(*cs) == "unseparated"
        base = pair and all(
            not any(at(live[o], live[selected(live, cs, r)[0]], r) == "X ahead"
                    for o in live if o not in selected(live, cs, r) and o != S)
            for r in live[cs[0][0]])
        d = differ(live[cs[0][0]], live[cs[1][0]]) if pair else set()
    if base and "input" in d:
        hit.add(4)
    if base and "fact" in d:
        hit.add(5)
    if not s_out:
        if any(K(a, b) == "traded off" for i, a in enumerate(classes) for b in classes[i + 1:]) or (
                len(classes) == 1 and len(classes[0]) > 1):
            hit.add(6)
    else:
        if any(K(a, b) == "traded off" for i, a in enumerate(cs) for b in cs[i + 1:]):
            hit.add(6)
    if not hit:
        hit.add(7)
    return None, hit, classes, cs


def run(name, opts, S, excluded=()):
    first, hit, classes, cs = conditions(opts, S, set(excluded))
    print(f"    {name}: classes {classes}, C(S) {cs}, case {first or sorted(hit)}")
    return first, hit


def R(*vals):  # readings r_i -> (fact f_i, one input value)
    return {(f"f{i+1}", "m"): v for i, v in enumerate(vals)}


print("0. Earlier tables under round 5")
find(n111, r"Cases 1 to 3 are taken first", 200)
find(n111, r"4\. \*\*A2's exit, measure\.\*\*", 420)
find(n111, r"6\. \*\*First exit, the objective does not rank\.\*\*", 300)
find(n111, r"7\. \*\*Held\.\*\*", 300)
run("r5 2a", {"S": R((0,), (0,)), "A": R((2,), (1,)), "B": R((1,), (2,)), "D": R((3,), (-1,))}, "S")
run("r5 2b", {"S": R((0, 0), (0, 0)), "A": R((2, 2), (1, 1)), "B": R((1, 1), (2, 2)),
              "D": R((3, -1), (3, -1))}, "S")
run("r6 B1 after placing X", {"X": R((2, 0)), "Y": R((0, 2))}, "X")
run("r6 B2 (S excluded, three classes)", {"S": R((0,), (0,), (0,)), "A": R((3,), (2,), (1,)),
    "B": R((1,), (3,), (2,)), "D": R((2,), (1,), (3,))}, "S", excluded={"S"})
run("r6 B3 (all excluded)", {"S": R((0,)), "X": R((1,)), "Y": R((2,))}, "S", excluded={"S", "X", "Y"})
run("r7 T1", {"S": R((0, 0), (0, 0)), "A": R((3, 3), (1, 1)), "B": R((1, 1), (3, 3)),
              "D": R((2, 2), (4, -1))}, "S")
run("r7 T2", {"S": R((0, 0), (0, 0)), "A": R((3, 3), (1, 1)), "B": R((1, 1), (3, 3)),
              "D": R((4, 4), (-1, -1)), "E": R((5, 0), (-1, -1))}, "S")
run("r8 2a", {"S": R((0, 0), (0, 0)), "A": R((2, 2), (1, 1)), "B": R((1, 1), (2, 2)),
              "D": R((0.5, 0.5), (3, -1))}, "S")
run("r8 2b", {"S": R((0, 0), (0, 0)), "A": R((2, 2), (1, 1)), "B": R((1, 1), (2, 2)),
              "D": R((3, 3), (3, -1))}, "S")
run("review 20's S, D, E", {"S": R((1, 0)), "D": R((2, 1)), "E": R((0, 3))}, "S")
run("  restart with D as S", {"D": R((2, 1)), "E": R((0, 3))}, "D")

print("\n1. Cases 4 and 5 overlap where the flip differs in a fact and an input (B1)")
find(n111, r"they are \*\*unseparated\*\*", 220)
find(n111, r"5\. \*\*Third exit, built\.\*\* The same conditions", 120)
N1 = {"S": {("f1", "m1"): (0,), ("f1", "m2"): (0,), ("f2", "m1"): (0,), ("f2", "m2"): (0,)},
      "A": {("f1", "m1"): (2,), ("f1", "m2"): (1,), ("f2", "m1"): (1,), ("f2", "m2"): (2,)},
      "B": {("f1", "m1"): (1,), ("f1", "m2"): (2,), ("f2", "m1"): (2,), ("f2", "m2"): (1,)}}
for S_ex, lab in ((set(), "S in (S = A's value? no: S dominated)"),):
    pass
first, hit = run("N1 (S dominated by A and B)", N1, "S")
print("      A-B differ in:", sorted(differ(N1["A"], N1["B"])))
for f in ("f1", "f2"):
    sel = {m: ("A" if ge(N1["A"][(f, m)], N1["B"][(f, m)]) else "B") for m in ("m1", "m2")}
    print(f"      answer fact = {f}: selected by input value {sel} -> one class? {len(set(sel.values())) == 1}")
N1in = {k: v for k, v in N1.items() if k != "S"}
run("N1 with S = A (S in)", N1in, "A")

print("\n2. The same structure, S dominated against S excluded (B2)")
find(n111, r"- \*\*The candidates\*\* C\(S\)", 200)
N2 = {"S": R((0.5, 0.5), (0.5, 0.5)), "A": R((3, 3), (1, 1)), "B": R((1, 1), (3, 3)),
      "D": R((4, 0), (4, 0))}
run("N2, S dominated", N2, "S")
run("N2, S excluded", N2, "S", excluded={"S"})
for o in ("A", "B"):
    print(f"      D against {o}:", {r[0]: at(N2['D'], N2[o], r) for r in N2['D']})
live, classes, s_out, cs = analyse(N2, "S", {"S"})
csAB = [["A"], ["B"]]
for r in N2["A"]:
    sel = selected(N2, csAB, r)[0]
    ahead = [o for o in ("A", "B", "D") if o != sel and at(N2[o], N2[sel], r) == "X ahead"]
    print(f"      answer {r[0]}: selects {sel} (feasible); ahead of it there: {ahead or 'none'}")
random.seed(9)
n5d = n6e = 0
for _ in range(40000):
    reads = [("f1", "m"), ("f2", "m")]
    opts = {k: {r: (random.randint(0, 3), random.randint(0, 3)) for r in reads} for k in "SABD"}
    f, hit, _, _ = conditions(opts, "S", set())
    if f is None and hit == {5}:
        n5d += 1
        f2, hit2, _, _ = conditions(opts, "S", {"S"})
        if f2 is None and 6 in hit2:
            n6e += 1
print(f"      random 4-option tables, 2 coordinates, values 0-3: {n5d} are case 5 with S dominated;"
      f" excluding S sends {n6e} of them to case 6")

print("\n3. Interleaved infinite families (B3, by hand)")
find(n111, r"An outside option that some member of the family dominates is dropped", 200)
find(n111, r"- \*\*Undominated classes\.\*\*", 220)
print("    F_n = 2n and G_n = 2n + 1 on one coordinate (n >= 1), equal on every other; S = 0.\n"
      "    Each family alone has U empty: an unbounded part. Records: F_n is dominated by G_n,\n"
      "    an option outside F, so every F_n is dropped; G_n is dominated by F_{n+1}, a member of\n"
      "    F, so every G_n is dropped. Nothing remains, feasible options exist, S is dominated,\n"
      "    C(S) is empty: no case of 1 to 6 holds, and case 7 takes it by 'Otherwise'.")
for n in range(1, 4):
    print(f"      n={n}: F_n={2*n} < G_n={2*n+1} < F_(n+1)={2*n+2}")

print("\n4. Random search over finite tables (overlaps among 4-6; case-5 answers)")
random.seed(111)
over = {}
bad5 = bad5_only = 0
total = 0
for _ in range(60000):
    reads = [(f, m) for f in ("f1", "f2") for m in random.choice([("m",), ("m1", "m2")])]
    k = random.choice([3, 4])
    names = ["S", "A", "B", "D"][:k]
    opts = {n: {r: (random.randint(0, 2), random.randint(0, 2)) for r in reads} for n in names}
    ex = set(random.sample(names, random.choice([0, 0, 0, 1])))
    f, hit, classes, cs = conditions(opts, "S", ex)
    if f is not None:
        continue
    total += 1
    if len(hit & {4, 5, 6}) > 1:
        key = tuple(sorted(hit))
        over[key] = over.get(key, 0) + 1
    if 5 in hit:
        live, classes, s_out, cs2 = analyse(opts, "S", ex)
        pair = cs2 if s_out else classes
        for fv in ("f1", "f2"):
            rs = [r for r in reads if r[0] == fv]
            sels = {tuple(selected(live, pair, r)) for r in rs
                    if at(live[pair[0][0]], live[pair[1][0]], r) != "equal"}
            if len(sels) > 1:
                bad5 += 1
                bad5_only += hit == {5}
                break
print(f"    {total} tables past cases 1-3; overlaps among cases 4-6: {over or 'none'};"
      f" case-5 positions where an answer on the fact selects no single class: {bad5}"
      f" ({bad5_only} of them outside the 4-5 overlap)")

print("\n5. Editorial")
find(n111, r"or S out with two candidates that an outside class or part member is ahead of", 120)
find(n109, r"3\. \*\*Which candidate is a choice among undominated options", 200)
find(n109, r"which one is the choice the held position's own route settles", 220)
find(n111, r"Case 7\*\* holds what needs", 200)
