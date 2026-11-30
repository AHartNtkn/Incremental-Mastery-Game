#!/usr/bin/env python3
"""Reproduce the quotes and computations of theory review 11 of note 111 (round 6, reader A).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-11-check.py [commit]

Reads git objects only (default commit 036178f2: notes 111 and 109 at the end of round 6).
Implements round 6's cases on finite tables (readings are pairs (f, m): f an open fact, m a
measured input; no infinite family, so no unbounded part) and prints:
  0. the tables of reviews 5 to 10 under round 6, and review 20's S, D, E;
  1. which of cases 4 to 7 fire on every position (disjointness, exhaustiveness), over an
     exhaustive set (S, B, D; two coordinates, values 0..2; two readings of f) and random tables;
  2. B1: case 5 positions where an answer's row (keep S, or land the selected class) differs
     from what round 6 computes on the readings the answer leaves, by S in, dominated, excluded;
     with the example tables N2x and V1;
  3. B2: case 4 positions where the open facts also separate the pair;
  4. B3: positions with several askable pairs, and how the classes the pairs select at each
     answer compare there (equal, traded off, ...), with an example table W1;
  5. the editorial items' quotes;
  6. B3: positions round 6 holds (cases 6 and 7) where A4 on each answer's readings gives an act
     at every answer, with review 5's table 2a and W1;
  7. B1 with S dominated: table X1, and round 5's S-out test;
  8. E3: §3's "more than two undominated classes are case 7" against U2.
"""
import itertools, random, re, subprocess, sys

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
    """Round 6: a variable separates the pair when any two readings that agree on it never have
    X ahead at one and Y ahead at the other. idx 0 = the open fact, 1 = the measured input."""
    rx = [r for r in X if at(X, Y, r) == "X ahead"]
    ry = [r for r in X if at(X, Y, r) == "Y ahead"]
    return not any(a[idx] == b[idx] for a in rx for b in ry)


def analyse(T, S="S", excluded=()):
    live = {k: v for k, v in T.items() if k not in excluded}
    if not live:
        return dict(case="1", fired={"1"})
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
    out = dict(classes=classes, S_out=s_out, C_S=cs, live=live)
    if len(classes) == 1 and len(classes[0]) == 1:
        out.update(case="2", fired={"2"})
        return out
    if s_out and len(cs) == 1:
        out.update(case="3", fired={"3"})
        return out
    reads = list(T[S].keys())
    pool = cs if s_out else classes
    askable = []
    for i, a in enumerate(pool):
        for b in pool[i + 1:]:
            if not s_out and S not in a and S not in b:
                continue
            if kind(live[a[0]], live[b[0]]) != "unseparated":
                continue
            ok = True
            for r in reads:
                sel = a if ge(live[a[0]][r], live[b[0]][r]) else b
                if any(ahead(live[o], live[sel[0]], r) for o in live):
                    ok = False
            if ok:
                askable.append((a, b))
    out["askable"] = askable
    fired = set()
    if len(askable) == 1:
        a, b = askable[0]
        fs, ms = separates(live[a[0]], live[b[0]], 0), separates(live[a[0]], live[b[0]], 1)
        out["sep"] = (fs, ms)
        fired.add("5" if fs and not ms else "4")
    if not askable:
        if not s_out:
            if any(kind(live[a[0]], live[b[0]]) == "traded off"
                   for i, a in enumerate(classes) for b in classes[i + 1:]) or (
                    len(classes) == 1 and len(classes[0]) > 1):
                fired.add("6")
        else:
            if any(kind(live[a[0]], live[b[0]]) == "traded off"
                   for i, a in enumerate(cs) for b in cs[i + 1:]):
                fired.add("6")
    if len(askable) > 1 or not fired:
        fired.add("7")
    out["fired"] = fired
    out["case"] = "/".join(sorted(fired))
    return out


def restrict(T, rs):
    return {k: {r: v[r] for r in rs} for k, v in T.items()}


def fmt(T):
    return "; ".join(f"{k}=" + ", ".join(f"{r}:{v[r]}" for r in v) for k, v in T.items())


def answers(T, S="S"):
    fv = sorted({r[0] for r in T[S]})
    return {v: [r for r in T[S] if r[0] == v] for v in fv}


def row_vs_restart(T, excluded=(), S="S"):
    """For a case 5 position: for each fact value, the class the row keeps or lands, and what
    round 6 computes on the readings that answer leaves. Returns the list of mismatches."""
    res = analyse(T, S, excluded)
    a, b = res["askable"][0]
    live = res["live"]
    bad = []
    for v, rs in answers(T, S).items():
        sel = {tuple(c) for c in (a, b) if all(ge(live[c[0]][r], live[(b if c is a else a)[0]][r]) for r in rs)}
        rr = restrict(T, rs)
        rres = analyse(rr, S, excluded)
        if rres["case"] == "1":
            bad.append((v, sel, "1"))
            continue
        if not res["S_out"] and any(S in c for c in sel):
            ok = not rres["S_out"]  # the row keeps S; the restart keeps S running
        elif rres["case"] == "2":
            ok = any(rres["classes"][0][0] in c for c in sel)
        elif rres["case"] == "3":
            ok = any(set(rres["C_S"][0]) & set(c) for c in sel)
        else:
            ok = False
        if not ok:
            bad.append((v, sorted(sel), rres["case"], [c for c in (rres["C_S"] if rres["S_out"] else rres["classes"])]))
    return bad


F2 = [(0, 0), (1, 0)]  # two readings of an open fact, no measured input


def t(d, R=F2):
    return {k: dict(zip(R, v)) for k, v in d.items()}


print("0. Earlier tables under round 6")
tabs = [
    ("r5 2a (three classes pairwise unseparated, S dominated)", t({"S": [(0,), (0,)], "A": [(2,), (1,)], "B": [(1,), (2,)], "D": [(3,), (-1,)]}), ()),
    ("r5 2b (D traded off with A and B everywhere)", t({"S": [(0, 0), (0, 0)], "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, -1), (3, -1)]}), ()),
    ("r7 T1", t({"S": [(0, 0), (0, 0)], "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(2, 2), (4, -1)]}), ()),
    ("r7 T2", t({"S": [(0, 0), (0, 0)], "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 4), (-1, -1)], "E": [(5, 0), (-1, -1)]}), ()),
    ("r8 2a", t({"S": [(0, 0), (0, 0)], "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}), ()),
    ("r8 2b", t({"S": [(0, 0), (0, 0)], "A": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 3), (3, -1)]}), ()),
    ("r6 B2 (three classes, S excluded)", t({"S": [(9,)] * 3, "A": [(3,), (2,), (1,)], "B": [(1,), (3,), (2,)], "D": [(2,), (1,), (3,)]}, [(0, 0), (1, 0), (2, 0)]), ("S",)),
    ("r6 B1 before removal", {"S": {(0, 0): (0, 0)}, "X": {(0, 0): (2, 0)}, "Y": {(0, 0): (0, 2)}}, ()),
    ("r6 B1 all excluded", {"S": {(0, 0): (0, 0)}, "X": {(0, 0): (2, 0)}, "Y": {(0, 0): (0, 2)}}, ("S", "X", "Y")),
    ("review 20 S, D, E", {"S": {(0, 0): (1, 0)}, "D": {(0, 0): (2, 1)}, "E": {(0, 0): (0, 3)}}, ()),
    ("review 20 restart (D as S)", {"S": {(0, 0): (2, 1)}, "E": {(0, 0): (0, 3)}, "S0": {(0, 0): (1, 0)}}, ()),
    ("r9 N1 S out", {"S": dict.fromkeys([(0, 0), (0, 1), (1, 0), (1, 1)], (0,)), "A": {(0, 0): (2,), (0, 1): (1,), (1, 0): (1,), (1, 1): (2,)}, "B": {(0, 0): (1,), (0, 1): (2,), (1, 0): (2,), (1, 1): (1,)}}, ()),
    ("r9 N2 S dominated", t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0), (4, 0)]}), ()),
    ("r9 N2 S excluded", t({"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0), (4, 0)]}), ("S",)),
    ("r10 U1 (S in)", t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}), ()),
    ("r10 U2 (S in)", t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(1.5, 1.5), (2, 2)]}), ()),
]
for name, T, ex in tabs:
    res = analyse(T, excluded=ex)
    extra = ""
    if res.get("askable") is not None:
        extra = f" askable={[(a[0], b[0]) for a, b in res['askable']]}"
    print(f"  {name}: case {res['case']}{extra}")
N1 = tabs[11][1]
print("  r9 N1 after measuring m = m0 or m1:",
      [analyse(restrict(N1, [r for r in N1['S'] if r[1] == m]))["case"] for m in (0, 1)])
for name, T, ex in tabs:
    res = analyse(T, excluded=ex)
    if res["case"] == "5":
        print(f"  {name}: rows against the restart on each answer: mismatches {row_vs_restart(T, ex)}")

print("\n1. Disjointness and exhaustiveness of cases 4 to 7")
vals2 = [(a, b) for a in range(3) for b in range(3)]
counts = {}
for combo in itertools.product(itertools.product(vals2, repeat=2), repeat=3):
    T = {n: dict(zip(F2, c)) for n, c in zip(["S", "B", "D"], combo)}
    for ex in ((), ("S",)):
        res = analyse(T, excluded=ex)
        counts[res["case"]] = counts.get(res["case"], 0) + 1
print("  exhaustive (S, B, D; S feasible or excluded):", dict(sorted(counts.items())))
random.seed(11)
counts = {}
RP = [(0, 0), (0, 1), (1, 0), (1, 1)]
for _ in range(60000):
    R = random.choice([F2, RP, [(0, 0), (1, 0), (2, 0)]])
    n = random.choice([3, 4, 5])
    T = {k: {r: (random.randint(0, 3), random.randint(0, 3)) for r in R} for k in ["S", "A", "B", "D", "E"][:n]}
    ex = random.choice([(), ("S",)])
    res = analyse(T, excluded=ex)
    counts[res["case"]] = counts.get(res["case"], 0) + 1
print("  random 60,000 (3 to 5 options, 2 coordinates, values 0..3; fact-only or product readings):", dict(sorted(counts.items())))
find(n111, r"Cases 1 to 3 are taken first", 330)

print("\n2. B1: case 5 lands past a traded-off candidate that the restart at the answer does not")
stats = {}
ex_found = {}
for combo in itertools.product(itertools.product(vals2, repeat=2), repeat=3):
    T = {n: dict(zip(F2, c)) for n, c in zip(["S", "B", "D"], combo)}
    for ex in ((), ("S",)):
        res = analyse(T, excluded=ex)
        if res["case"] != "5":
            continue
        pos = "S excluded" if ex else ("S dominated" if res["S_out"] else "S in")
        bad = row_vs_restart(T, ex)
        s = stats.setdefault(pos, [0, 0])
        s[0] += 1
        if bad:
            s[1] += 1
            ex_found.setdefault(pos, (T, bad))
print("  exhaustive (S, B, D): case 5 positions, and those with an answer whose row differs from the restart:", stats)
for pos, (T, bad) in ex_found.items():
    print(f"    {pos} example: {fmt(T)}  -> {bad}")
stats = {}
for _ in range(100000):
    T = {k: {r: (random.randint(0, 3), random.randint(0, 3)) for r in F2} for k in ["S", "A", "B", "D"]}
    for ex in ((), ("S",)):
        res = analyse(T, excluded=ex)
        if res["case"] != "5":
            continue
        pos = "S excluded" if ex else ("S dominated" if res["S_out"] else "S in")
        s = stats.setdefault(pos, [0, 0])
        s[0] += 1
        if row_vs_restart(T, ex):
            s[1] += 1
print("  random 100,000 four-option tables (values 0..3):", stats)
V1 = t({"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 0), (3, 1.5)]})
print("  table V1 (S in):", fmt(V1))
print("    pairs:", {f"{a}-{b}": kind(V1[a], V1[b]) for a, b in [("S", "B"), ("S", "D"), ("B", "D")]})
r = analyse(V1)
print("    round 6:", r["case"], "askable", [(a[0], b[0]) for a, b in r["askable"]])
for v, rs in answers(V1).items():
    rr = analyse(restrict(V1, rs))
    print(f"    A4 on answer f={v} alone: case {rr['case']}, S out {rr['S_out']}, C(S) {rr['C_S']}")
N2 = tabs[13][1]
for v, rs in answers(N2).items():
    rr = analyse(restrict(N2, rs), excluded=("S",))
    print(f"  r9 N2, S excluded, A4 on answer r={v} alone: case {rr['case']}, C(S) {rr['C_S']}")
find(n111, r"An \*\*askable pair\*\* is two classes", 420)
find(n111, r"With S out, each determined answer lands the selected candidate", 330)
find(n111, r"What else is traded off with the pair does not enter", 60)
find(n111, r"6\. \*\*First exit, the objective does not rank\.\*\*", 300)
find(n109, r"3\. \*\*Which candidate is a choice the objective does not make\.\*\*", 300)
find(n111, r"N2 is case 5 whether S is dominated or excluded", 80)

print("\n3. B2: case 4 when the open facts also separate the pair")
both = 0
for _ in range(100000):
    T = {k: {r: (random.randint(0, 2),) for r in RP} for k in ["S", "A", "B"]}
    res = analyse(T)
    if res["case"] == "4" and res["sep"] == (True, True):
        both += 1
        if both == 1:
            print("  example:", fmt(T))
            a, b = res["askable"][0]
            for v, rs in answers(T).items():
                print(f"    answer f={v}: {a[0]} ahead at {[r for r in rs if ahead(T[a[0]], T[b[0]], r)]}, {b[0]} ahead at {[r for r in rs if ahead(T[b[0]], T[a[0]], r)]}")
print(f"  random 100,000 one-coordinate tables over the product readings: case 4 with both variables separating: {both}")
find(n111, r"4\. \*\*A2's exit, measure\.\*\*", 640)
find(show("CLAUDE.md"), r"Claude orchestrates that research", 200)

print("\n4. B3: several askable pairs (case 7)")
cnt = {"positions": 0, "every answer: selected classes equal there": 0, "some answer: selected classes traded off": 0, "other": 0}
example = None
for combo in itertools.product(itertools.product(vals2, repeat=2), repeat=3):
    T = {n: dict(zip(F2, c)) for n, c in zip(["S", "B", "D"], combo)}
    for ex in ((), ("S",)):
        res = analyse(T, excluded=ex)
        if len(res.get("askable", [])) < 2:
            continue
        cnt["positions"] += 1
        live = res["live"]
        kinds = set()
        for v, rs in answers(T).items():
            sels = []
            for a, b in res["askable"]:
                sel = a if all(ge(live[a[0]][r], live[b[0]][r]) for r in rs) else b
                sels.append(sel[0])
            for x, y in itertools.combinations(set(sels), 2):
                kinds.add(kind(restrict({x: live[x], y: live[y]}, rs)[x], restrict({x: live[x], y: live[y]}, rs)[y]))
        if kinds <= {"tie"}:
            cnt["every answer: selected classes equal there"] += 1
            example = example or (T, ex)
        elif "traded off" in kinds:
            cnt["some answer: selected classes traded off"] += 1
        else:
            cnt["other"] += 1
print("  exhaustive (S, B, D):", cnt)
R3 = [(0, 0), (1, 0), (2, 0)]
W1 = {"S": dict(zip(R3, [(3,), (3,), (0,)])), "B": dict(zip(R3, [(2,), (1,), (5,)])), "D": dict(zip(R3, [(1,), (2,), (5,)]))}
r = analyse(W1)
print("  table W1 (one coordinate, S in):", fmt(W1))
print("    pairs:", {f"{a}-{b}": kind(W1[a], W1[b]) for a, b in [("S", "B"), ("S", "D"), ("B", "D")]})
print("    round 6:", r["case"], "askable", [(a[0], b[0]) for a, b in r["askable"]])
for v, rs in answers(W1).items():
    rr = analyse(restrict(W1, rs))
    print(f"    answer f={v}: values S {[W1['S'][x] for x in rs]}, B {[W1['B'][x] for x in rs]}, D {[W1['D'][x] for x in rs]}; A4 on it alone: case {rr['case']}, C(S) {rr['C_S']}")
find(n111, r"7\. \*\*Held\.\*\* Otherwise", 700)
find(n111, r"and where several pairs pass, the choice of pair can change what lands", 40)
find(n111, r"With tied members, one member is landed", 420)

print("\n5. Editorial quotes")
find(n111, r"that is, more than two undominated classes \(S in\)", 120)
find(n109, r"A tied candidate class \(its case 3's narrowing", 140)
find(n109, r"more than two classes or an outside class that could beat a candidate", 60)
find(n111, r"its records contradict each other", 80)
find(n111, r"\*\*Case 3\*\* needs no convention", 160)
find(n111, r"\*\*\"Never chosen\"\*\* binds every landing", 80)

print("\n6. Positions round 6 holds (cases 6 and 7) where A4 on each answer's readings gives an act")


def per_answer(T, ex=(), S="S"):
    """For each fact value, the act A4 computes on the readings it leaves: 'keep S' (S in there
    and not out), 'land X' (case 2 or 3 there), or None (any other case)."""
    acts = {}
    for v, rs in answers(T, S).items():
        rr = analyse(restrict(T, rs), S, ex)
        if rr["case"] == "2":
            acts[v] = "land " + rr["classes"][0][0] if rr["classes"][0][0] != S else "keep S"
        elif rr["case"] == "3":
            acts[v] = "land " + "=".join(rr["C_S"][0])
        elif rr["case"] != "1" and not rr["S_out"]:
            acts[v] = "keep S"
        else:
            acts[v] = None
    return acts


tally = {}
example6 = None
for combo in itertools.product(itertools.product(vals2, repeat=2), repeat=3):
    T = {n: dict(zip(F2, c)) for n, c in zip(["S", "B", "D"], combo)}
    for ex in ((), ("S",)):
        res = analyse(T, excluded=ex)
        if res["case"] not in ("6", "7"):
            continue
        acts = per_answer(T, ex)
        key = res["case"]
        s = tally.setdefault(key, [0, 0])
        s[0] += 1
        if all(acts.values()) and len(set(acts.values())) > 1:
            s[1] += 1
            if key == "6" and example6 is None:
                example6 = (T, ex, acts)
print("  exhaustive (S, B, D): [positions, positions where every answer has an act and the acts differ]:", tally)
if example6:
    T, ex, acts = example6
    print("    case 6 example:", fmt(T), "excluded", ex, "->", acts)
R5_2a = tabs[0][1]
print("  r5 2a: round 6", analyse(R5_2a)["case"], "; A4 per answer:", per_answer(R5_2a))
print("  W1: round 6", analyse(W1)["case"], "; A4 per answer:", per_answer(W1))
find(n111, r"\*\*A traded-off pair takes the first exit\*\*", 300)
find(n111, r"\*\*Case 7\*\* holds what needs", 240)

print("\n7. B1 with S dominated (round 5's S-out test, unchanged in round 6): table X1")
X1 = t({"S": [(1, 1), (1, 1)], "A": [(3, 3), (2, 2)], "B": [(2, 2), (3, 3)], "D": [(4, 2), (0, 0)]})
r = analyse(X1)
print("  X1:", fmt(X1))
print("    pairs:", {f"{a}-{b}": kind(X1[a], X1[b]) for a, b in itertools.combinations(X1, 2)})
print("    round 6:", r["case"], "S out", r["S_out"], "C(S)", r["C_S"], "askable", [(a[0], b[0]) for a, b in r["askable"]])
for v, rs in answers(X1).items():
    rr = analyse(restrict(X1, rs))
    print(f"    A4 on answer f={v} alone: case {rr['case']}, C(S) {rr['C_S']}")
r5 = show("docs/theory/111-a4-comparison-exits-resolution.md", "0f565d1f")
print("  round 5's S-out test:")
find(r5, r"\(S out\) C\(S\) is exactly two classes", 200)

print("\n8. Editorial: §3 on more than two classes, against U2 (three classes, case 5)")
find(n111, r"so more than two undominated classes are case 7", 10)
print("  U2 under round 6:", analyse(tabs[15][1])["case"], "with classes", analyse(tabs[15][1])["classes"])
