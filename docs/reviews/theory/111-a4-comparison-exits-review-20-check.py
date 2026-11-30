"""Check script for theory review 20 of note 111 (round 10, reader B).

My own implementation of round 10's in-scope rule (note 111 at f19d1c86, "Scope", "Cases"):
at most two regions, no ranging input, fixed exclusions; leaves, the two plans (landing or
holding over both regions; the one ask whose cells are the regions) and cases 1 to 6.
Readings are regions; values are tuples of coordinates compared by Pareto; an excluded S
("holding" with S out of the feasible set) is behind every feasible act and equal to itself.
No infinite family is modelled. Run: python3 <this file>  (about 40 s).

Items:
 0. tables the note states inside the scope (agree / differ);
 1. exhaustive space: one coordinate, S, A, B, C with values 0..2 at two regions, every fixed
    exclusion pattern (104,976 positions); 2. 200,000 random positions, two coordinates,
    three to five options, each feasible with probability 0.85;
    counted: cases; held one-region leaves not of the objective kind; B2 (case 5 with S out
    and the leaf over both an act); B3 (case 6's unordered branch); "land X, then restart with
    X as S" against round 10's outcome;
 3. B2 and B3 examples worked;
 4. real-box-certificates-3 modelled on one family: the regions its A4 states;
 5. quotes read from git objects.
"""
import itertools, random, collections, subprocess

FAIL = "FAIL"


def ge(a, b):
    return all(x >= y for x, y in zip(a, b))


def cmp_pt(a, b):
    if a == FAIL and b == FAIL:
        return "eq"
    if a == FAIL:
        return "b"
    if b == FAIL:
        return "a"
    if a == b:
        return "eq"
    if ge(a, b):
        return "a"
    if ge(b, a):
        return "b"
    return "t"


def dom(V, x, y, R):
    cs = [cmp_pt(V[x][r], V[y][r]) for r in R]
    return all(c in ("a", "eq") for c in cs) and any(c == "a" for c in cs)


def tie(V, x, y, R):
    return all(V[x][r] == V[y][r] for r in R)


def leaf(V, F, R):
    """('act', X, class) or ('hold', why, classes): round 10's "Leaves"."""
    und = [o for o in F if not any(dom(V, p, o, R) for p in F if p != o)]
    classes = []
    for o in und:
        for c in classes:
            if tie(V, c[0], o, R):
                c.append(o)
                break
        else:
            classes.append([o])
    s_in = "S" in F and "S" in und
    if len(classes) == 1 and len(classes[0]) == 1:
        return ("act", classes[0][0], classes[0])
    if not s_in:
        C = [c for c in classes if dom(V, c[0], "S", R)] if "S" in F else classes
        if len(C) == 1:
            return ("act", C[0][0], C[0])
        return ("hold", "S out, candidates traded off", C)
    return ("hold", "S in", classes)


def out_of(V, F, R, lf):
    return {r: (V[lf[1]][r] if lf[0] == "act" else (V["S"][r] if "S" in F else FAIL)) for r in R}


def plan_cmp(o1, o2, R):
    cs = [cmp_pt(o1[r], o2[r]) for r in R]
    if all(c == "eq" for c in cs):
        return "eq"
    if all(c in ("a", "eq") for c in cs):
        return "a"
    if all(c in ("b", "eq") for c in cs):
        return "b"
    return "x"


def s_out(V, F, R):
    return "S" not in F or any(dom(V, p, "S", R) for p in F if p != "S")


def case(V, F, R):
    """round 10's cases 1, 2, 3, 5, 6 ('6h': holding; '6x': landing and the ask not ordered)."""
    if not F:
        return ("1", None, None, None)
    L = leaf(V, F, R)
    lo = out_of(V, F, R, L)
    ask = None
    if len(R) == 2:
        ask = {}
        for r in R:
            ask.update(out_of(V, F, [r], leaf(V, F, [r])))
    c = None if ask is None else plan_cmp(ask, lo, R)
    if L[0] == "act":
        und = [o for o in F if not any(dom(V, p, o, R) for p in F if p != o)]
        if c in (None, "eq", "b"):
            return ("2" if len(und) == 1 else "3", L, lo, ask)
        return ("5" if c == "a" else "6x", L, lo, ask)
    return ("5" if c == "a" else "6h", L, lo, ask)


def final(V, F, R, depth=0):
    """the outcome the rule ends with, following case 3's restart (X as S, old S kept)."""
    k, L, lo, ask = case(V, F, R)
    if k == "1":
        return {r: FAIL for r in R}
    if k == "3" and L[1] != "S" and depth < 5:
        V2, F2 = relabel(V, F, L[1])
        return final(V2, F2, R, depth + 1)
    if k in ("2", "3"):
        return lo
    if k == "5":
        return ask
    return {r: (V["S"][r] if "S" in F else FAIL) for r in R}


def relabel(V, F, X):
    m = lambda o: "S" if o == X else ("S0" if o == "S" else o)
    return {m(o): V[o] for o in V}, [m(o) for o in F]


def analyse(V, F, R, st, ex):
    k, L, lo, ask = case(V, F, R)
    st["case " + k] += 1
    if k == "1":
        return
    for r in R:
        lr = leaf(V, F, [r])
        if lr[0] == "hold" and not (len(lr[2]) >= 2 or any(len(c) > 1 and "S" in c for c in lr[2])):
            st["held one-region leaf not of the objective kind"] += 1
    if L[0] == "act" and s_out(V, F, R) and L[1] != "S":
        V2, F2 = relabel(V, F, L[1])
        comp = final(V2, F2, R)
        cur = final(V, F, R)
        st[f"S out, leaf over both an act, case {k}: land X then restart vs round 10: {plan_cmp(comp, cur, R)}"] += 1
        if k == "5":
            st["B2: case 5, S out, leaf over both lands X (not-determined row keeps a dominated or excluded S)"] += 1
            ex.setdefault("B2", (V, F, L[1], ask))
        if k == "6x":
            hold = {r: (V["S"][r] if "S" in F else FAIL) for r in R}
            st["B3: case 6, landing and the ask not ordered"] += 1
            if plan_cmp(lo, hold, R) == "a" and plan_cmp(ask, hold, R) in ("a", "eq"):
                st["B3: ... and holding is behind both plans"] += 1
            if plan_cmp(comp, ask, R) in ("a", "eq") and plan_cmp(comp, lo, R) in ("a", "eq"):
                st["B3: ... and landing X then restarting is at least as good as both"] += 1
            ex.setdefault("B3", (V, F, L[1], ask, lo, comp))


def T(d):
    return {k: dict(enumerate(v)) for k, v in d.items()}


def main():
    R = [0, 1]
    print("0. Tables note 111 states inside the scope")
    tabs = [
        ("r5 2a", {"S": [(0,), (0,)], "A": [(2,), (1,)], "B": [(1,), (2,)], "D": [(3,), (-1,)]}, None, "5"),
        ("r9 N2, S dominated", {"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, None, "5"),
        ("r9 N2, S excluded", {"S": [(0.5, 0.5)] * 2, "A": [(3, 3), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(4, 0)] * 2}, "S", "6"),
        ("r10 U1", {"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(0.5, 0.5), (3, -1)]}, None, "5"),
        ("r10 U2", {"S": [(2, 2), (1, 1)], "B": [(1, 1), (3, 3)], "D": [(1.5, 1.5), (2, 2)]}, None, "5"),
        ("r11 V1", {"S": [(2, 2), (1, 1)], "B": [(1, 1), (2, 2)], "D": [(3, 0), (3, 1.5)]}, None, "6"),
        ("r11 X1", {"S": [(1, 1)] * 2, "A": [(3, 3), (2, 2)], "B": [(2, 2), (3, 3)], "D": [(4, 2), (0, 0)]}, None, "5"),
        ("r12 B1, S in", {"S": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)], "D": [(1, 0), (1, 0)], "A": [(-1, -1), (-1, -1)]}, None, "6"),
        ("r12 W1", {"S": [(1,), (1,)], "B": [(2,), (0,)], "D": [(0,), (2,)]}, None, "5"),
        ("r12 W2", {"S": [(1,), (1,)], "X": [(3,), (1,)], "Y": [(0,), (3,)], "Z": [(1,), (2,)]}, None, "5"),
        ("r15 B1 example", {"S": [(1, 0), (1, 0)], "E": [(0, 1), (2, 2)]}, None, "5"),
        ("r17 B4", {"S": [(1, 1), (1, 1)], "A": [(0, 0), (1, 2)], "B": [(1, 1), (2, 1)]}, None, "3"),
        ("n105 r20 (one region)", {"S": [(1, 0)], "D": [(2, 1)], "E": [(0, 3)]}, None, "3"),
    ]
    for name, d, exc, want in tabs:
        V = T(d)
        F = [o for o in V if o != exc]
        RR = sorted(next(iter(V.values())).keys())
        k = case(V, F, RR)[0]
        print(f"  {name}: case {k[0]}{' (' + k + ')' if len(k) > 1 else ''}; note: {want} "
              f"{'agrees' if k[0] == want else 'DIFFERS'}")

    st, ex = collections.Counter(), {}
    vals = [(a, b) for a in range(3) for b in range(3)]
    names = ["S", "A", "B", "C"]
    for combo in itertools.product(vals, repeat=4):
        V = {n: {0: (combo[i][0],), 1: (combo[i][1],)} for i, n in enumerate(names)}
        for feas in itertools.product([0, 1], repeat=4):
            analyse(V, [n for n, f in zip(names, feas) if f], R, st, ex)
    print("\n1. Exhaustive, one coordinate (104,976 positions)")
    for k, v in sorted(st.items()):
        print(f"  {k}: {v:,}")
    st = collections.Counter()
    random.seed(10)
    for _ in range(200000):
        nm = ["S", "A", "B", "C", "D"][: random.choice([3, 4, 5])]
        V = {o: {r: (random.randint(0, 2), random.randint(0, 2)) for r in R} for o in nm}
        analyse(V, [o for o in nm if random.random() < 0.85], R, st, ex)
    print("\n2. Random, two coordinates (200,000 positions)")
    for k, v in sorted(st.items()):
        print(f"  {k}: {v:,}")

    print("\n3. Worked examples")
    V = T({"S": [(0,), (1,)], "B": [(0,), (2,)], "C": [(1,), (0,)]})
    F = ["S", "B", "C"]
    k, L, lo, ask = case(V, F, R)
    print(f"  B2: S = 0, 1; B = 0, 2; C = 1, 0: case {k}; leaf over both {L[0]} {L[1]}; "
          f"ask f0 -> {ask[0]}, f1 -> {ask[1]}; B dominates S over both: {dom(V, 'B', 'S', R)}")
    V = T({"S": [(1, 0), (0, 1)], "A": [(2, 1), (2, 1)], "B": [(0, 1), (0, 2)], "C": [(2, 2), (0, 0)]})
    F = list(V)
    k, L, lo, ask = case(V, F, R)
    V2, F2 = relabel(V, F, L[1])
    k2 = case(V2, F2, R)
    print(f"  B3: case {k}; landing {L[1]} gives {lo}; the ask gives {ask}; holding S gives {V['S']}")
    print(f"      A dominates S over both: {dom(V, 'A', 'S', R)}; after landing A (as S): case {k2[0]}, "
          f"ask gives {k2[3]}")

    print("\n4. real-box-certificates-3 on one family: points (s1, s2); O1' = s1, O2 = s2, O12 = s1 or s2, O0 = 0")
    pts = [(0, 0), (1, 0), (0, 1), (1, 1)]
    V = {"O0": {p: (0,) for p in pts}, "O1'": {p: (p[0],) for p in pts},
         "O2": {p: (p[1],) for p in pts}, "O12": {p: (max(p),) for p in pts}}
    pats = collections.defaultdict(list)
    for p in pts:
        sig = tuple(cmp_pt(V[x][p], V[y][p]) for x, y in itertools.combinations(sorted(V), 2))
        pats[sig].append(p)
    print(f"  regions (common refinement of the stated pair comparisons): {len(pats)}: {list(pats.values())}")
    V["S"] = V.pop("O0")
    print(f"  leaf over all points: {leaf(V, list(V), pts)[:2]}; per region: "
          f"{[leaf(V, list(V), [p])[:2] for p in pts]}")

    print("\n5. Quotes (git objects)")
    n111 = subprocess.run(["git", "show", "f19d1c86:docs/theory/111-a4-comparison-exits-resolution.md"],
                          capture_output=True, text=True).stdout
    n109 = subprocess.run(["git", "show", "0d04d129:docs/theory/109-held-status-quo-resolution.md"],
                          capture_output=True, text=True).stdout
    for q in ["Every stored A4 is inside it (one region, no measured input that ranges, exclusions that do not vary",
              "No stored draft is in this position.",
              "Cases 1 to 7 are taken in order; the first whose condition holds applies.",
              "The tool computes the regions and checks the scope; outside it, it takes case 7's exit.",
              "each pair of options' comparison at each point, as a condition on the open facts",
              "When S is out, it lands nothing and S runs",
              "a second not-determined answer stops the construction at case 6's route over both regions",
              "Each row is exactly what the rule gives with that answer known in advance.",
              "Restart at A1 with the objective for that choice as the decision; S runs.",
              "Which of the two plans to take weighs the regions, which no source does.",
              "a dominated plan is never chosen",
              "case 2 decides U3, as their stored exits",
              "case 3 lands it",
              "and so is every ask the construction has built: one proposition or one cut, two cells (note 105 R4)"]:
        print(f"  {'found' if q in n111 else 'MISSING'} (111): {q}")
    for q in ["an open fact to its case 5's ask and follow-ups", "case 5's ask and follow-ups"]:
        print(f"  {'found' if q in n109 else 'MISSING'} (109): {q}")
    d = subprocess.run(["git", "show", "f19d1c86:docs/ask-drafts/undo-lessons-tests.json"],
                       capture_output=True, text=True).stdout
    for q in ["largest regret one node (L+ or L-), tying with U3", "the objective does not rank this decision"]:
        print(f"  {'found' if q in d else 'MISSING'} (undo-lessons-tests at f19d1c86): {q}")


if __name__ == "__main__":
    main()
