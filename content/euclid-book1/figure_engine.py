"""A deduction engine on concrete figures, for route forcing on composite riders.

Note 15 §7.11 item 5: realizing a derivation needs a concrete domain, a
replay test and the deployed checker's moves. This engine is that domain for
congruence riders. A figure is named points with coordinates plus drawn
lines; segments between points on a common drawn line count as drawn.
Identity is free: a segment or angle equals itself under any name (angles
are keyed by vertex and ray directions). Rules, one step each:
  SAS, SSS, ASA  on every pair of drawn triangles and every vertex matching
  supp           equal angles have equal supplements on a straight line
  trans          equal to the same are equal
Search: forward chaining in rounds gives each fact its least number of rule
steps (the breadth-first default of §7.10 item 6 at rule grain); all
derivations achieving it are kept, and the rules on every shortest route to
the goal are collected. Run from the repo root:
    python3 content/euclid-book1/figure_engine.py
"""
import itertools, math, pathlib, collections

class Figure:
    def __init__(self, pts, lines):
        self.P = pts                                   # name -> (x, y)
        self.lines = [set(l) for l in lines]           # each drawn line: names of points on it
        for l in self.lines:                           # verify collinearity of declared lines
            a, b, *rest = sorted(l)
            for c in rest: assert abs(self.cross(a, b, c)) < 1e-9, (a, b, c)
    def cross(self, a, b, c):
        (ax, ay), (bx, by), (cx, cy) = self.P[a], self.P[b], self.P[c]
        return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
    def drawn(self, a, b): return any(a in l and b in l for l in self.lines)
    def seg(self, a, b): return frozenset((a, b))
    def ray(self, v, p):
        (vx, vy), (px, py) = self.P[v], self.P[p]; d = math.hypot(px - vx, py - vy)
        return (round((px - vx) / d, 6), round((py - vy) / d, 6))
    def ang(self, v, p, q): return (v, frozenset((self.ray(v, p), self.ray(v, q))))
    def triangles(self):
        return [t for t in itertools.combinations(sorted(self.P), 3)
                if all(self.drawn(x, y) for x, y in itertools.combinations(t, 2)) and abs(self.cross(*t)) > 1e-9]
    def between(self, a, e, c):                        # e strictly between a and c on a drawn line
        if not self.drawn(a, c) or not self.drawn(a, e) or abs(self.cross(a, e, c)) > 1e-9: return False
        (ax, ay), (ex, ey), (cx, cy) = self.P[a], self.P[e], self.P[c]
        return (ex - ax) * (cx - ex) + (ey - ay) * (cy - ey) > 1e-9

def eq(x, y): return frozenset((x, y))

def solve(F, given, goal, max_rounds=6):
    level = {g: 0 for g in given}
    derivs = collections.defaultdict(list)             # fact -> [(rule, premises)] at its min level
    def have(x, y, k): return x == y or level.get(eq(x, y), 99) < k
    def lv(x, y): return 0 if x == y else level[eq(x, y)]
    tris = F.triangles()
    for k in range(1, max_rounds + 1):
        new = []
        def add(fact, rule, prem):
            if len(fact) == 1: return                   # identity, nothing to learn
            new.append((fact, rule, tuple(prem)))
        # congruences
        for T1, T2 in itertools.product(tris, repeat=2):   # T1 == T2 allowed: self-congruence under a non-identity matching
            for perm in itertools.permutations(T2):
                m = dict(zip(T1, perm))
                if T1 == tuple(perm): continue
                S = {i: (F.seg(*[p for p in T1 if p != i]), F.seg(*[m[p] for p in T1 if p != i])) for i in T1}  # side opposite i
                A = {i: (F.ang(i, *[p for p in T1 if p != i]), F.ang(m[i], *[m[p] for p in T1 if p != i])) for i in T1}
                sides_ok = {i: have(*S[i], k) for i in T1}; angs_ok = {i: have(*A[i], k) for i in T1}
                all_parts = [S[i] for i in T1] + [A[i] for i in T1]
                for i in T1:                            # SAS at vertex i: sides adjacent to i = opposite the other two
                    j, l = [p for p in T1 if p != i]
                    if sides_ok[j] and sides_ok[l] and angs_ok[i]:
                        for part in all_parts: add(eq(*part), "SAS", [S[j], S[l], A[i]])
                if all(sides_ok.values()):
                    for i in T1: add(eq(*A[i]), "SSS", list(S.values()))
                for i, j in itertools.combinations(T1, 2):   # ASA: angles at i, j and the side between them
                    l = [p for p in T1 if p not in (i, j)][0]
                    if angs_ok[i] and angs_ok[j] and sides_ok[l]:
                        for part in all_parts: add(eq(*part), "ASA", [A[i], A[j], S[l]])
        # supplements on a straight line a-e-c with ray e->b, and d on the other side ray e->d
        for a, e, c in itertools.permutations(F.P, 3):
            if not F.between(a, e, c): continue
            for b, d in itertools.permutations([p for p in F.P if p not in (a, e, c)], 2):
                if not (F.drawn(e, b) and F.drawn(e, d)): continue
                x, y = F.ang(e, a, b), F.ang(e, a, d)
                if have(x, y, k): add(eq(F.ang(e, c, b), F.ang(e, c, d)), "supp", [(x, y)])
        # transitivity of equality
        facts = [f for f, l in level.items() if l < k]
        for f, g in itertools.combinations(facts, 2):
            common = f & g
            if len(common) == 1:
                add(frozenset(f ^ g), "trans", [tuple(f), tuple(g)])
        for fact, rule, prem in new:
            if fact in level and level[fact] < k: continue
            if fact not in level: level[fact] = k
            if (rule, prem) not in derivs[fact]: derivs[fact].append((rule, prem))
        if goal in level: break
    if goal not in level: return None, set()
    rules, stack, seen = set(), [goal], set()
    while stack:
        f = stack.pop()
        if f in seen or level.get(f, 0) == 0: continue
        seen.add(f)
        for rule, prem in derivs[f]:
            rules.add(rule)
            for x, y in prem:
                if x != y: stack.append(eq(x, y))
    return level[goal], rules

def scenario(name, c_pos, straight_visible=True):
    # Child: triangles ABE, ADE with AB = AD and angle BAE = DAE marked (AE common): SAS gives BE = DE.
    # Parent: triangles BEC, DEC with BC = DC marked (EC common): with BE = DE, SSS gives angle BEC = DEC.
    # The child marks make B, D mirror images in line AE; BC = DC then puts C on that line too.
    # So every valid figure has C on line AE, and only its position along the line can vary.
    P = {"A": (0.0, 0.0), "E": (3.0, 0.0), "B": (2.0, 2.0), "D": (2.0, -2.0), "C": (c_pos, 0.0)}
    order = "".join(sorted("AEC", key=lambda n: P[n][0]))
    base = [{"A", "B"}, {"A", "D"}, {"B", "E"}, {"D", "E"}, {"B", "C"}, {"D", "C"}]
    lines = base + ([{"A", "E", "C"}] if straight_visible else [{"A", "E"}, {"E", "C"}])
    F = Figure(P, lines)
    given = [eq(F.seg("A", "B"), F.seg("A", "D")), eq(F.ang("A", "B", "E"), F.ang("A", "D", "E")), eq(F.seg("B", "C"), F.seg("D", "C"))]
    def val(x):
        if isinstance(x, frozenset): a, b = tuple(x); return math.dist(P[a], P[b])
        v, rays = x; r1, r2 = tuple(rays); return math.acos(max(-1, min(1, r1[0] * r2[0] + r1[1] * r2[1])))
    holds = [abs(val(x) - val(y)) < 1e-6 for x, y in (tuple(g) for g in given)]
    goal = eq(F.ang("E", "B", "C"), F.ang("E", "D", "C"))
    d, rules = solve(F, given, goal) if all(holds) else (None, set())
    return f"{name} (order {order})", holds, d, rules

def off_line_attempt():
    """Try to put C off line AE: the marks cannot all hold."""
    P = {"A": (0.0, 0.0), "E": (3.0, 0.0), "B": (2.0, 2.0), "D": (2.0, -2.0), "C": (6.0, 1.5)}
    return math.dist(P["B"], P["C"]) - math.dist(P["D"], P["C"])

def leaf_checks():
    """The single-congruence leaves of figures.py, on concrete figures."""
    out = []
    P = {"A": (0, 0), "B": (4, 0), "C": (1, 3), "D": (10, 0), "E": (14, 0), "F": (11, 3)}
    F = Figure(P, [{"A", "B"}, {"B", "C"}, {"A", "C"}, {"D", "E"}, {"E", "F"}, {"D", "F"}])
    sas = [eq(F.seg("A", "B"), F.seg("D", "E")), eq(F.seg("A", "C"), F.seg("D", "F")), eq(F.ang("A", "B", "C"), F.ang("D", "E", "F"))]
    out.append(("two separate triangles, SAS marks, goal: an angle", solve(F, sas, eq(F.ang("B", "A", "C"), F.ang("E", "D", "F")))))
    P = {"A": (0, 4), "B": (-2, 0), "C": (2, 0)}
    F = Figure(P, [{"A", "B"}, {"A", "C"}, {"B", "C"}])
    out.append(("isosceles triangle read against itself, goal: base angles", solve(F, [eq(F.seg("A", "B"), F.seg("A", "C"))], eq(F.ang("B", "A", "C"), F.ang("C", "A", "B")) if False else eq(F.ang("B", "A", "C"), F.ang("C", "B", "A")))))
    return out

rows = [scenario("E between A and C, straight angle at E visible", 6.0),
        scenario("E between A and C, AE and EC drawn as separate segments", 6.0, straight_visible=False),
        scenario("C between A and E", 1.5),
        scenario("C beyond A", -2.0)]
out = ["# Figure engine: route forcing on concrete figures", "", "Generated by `figure_engine.py`.", "",
       "Composite rider: child SAS on triangles ABE, ADE gives BE = DE; parent SSS on BEC, DEC gives angle BEC = DEC.",
       "Intended route: SAS then SSS (2 rule steps).", "",
       "The marks force C onto line AE (B, D are mirror images in AE, and BC = DC puts C on the mirror).",
       f"Moving C off the line breaks the mark BC = DC (BC - DC = {off_line_attempt():.3f}), so only C's position along the line varies.", "",
       "| figure | marks hold numerically | derivation depth (saturation rounds; see the two-distance test below) | rules on minimal-depth derivations | intended route forced? |", "|---|---|---:|---|---|"]
for name, holds, d, rules in rows:
    forced = d == 2 and rules == {"SAS", "SSS"}
    out.append(f"| {name} | {'yes' if all(holds) else 'no: ' + str(holds)} | {d if d is not None else '-'} | {', '.join(sorted(rules)) or '-'} | {'yes' if forced else 'no'} |")
out += ["", "Single-congruence leaves on concrete figures:", ""]
for name, (d, rules) in leaf_checks():
    out.append(f"- {name}: {d} step(s), rules {', '.join(sorted(rules))}")
pathlib.Path(__file__).with_name("figure_engine_report.md").write_text("\n".join(out) + "\n")
print("\n".join(out))


# ---- §7.12 item 6: two-distance forcing test, one charged move per edge ----

def applications(F, facts, tris):
    """Every legal single rule application on the current fact set: (label, premises, outputs)."""
    def have(x, y): return x == y or eq(x, y) in facts
    for T1, T2 in itertools.product(tris, repeat=2):
        for perm in itertools.permutations(T2):
            if T1 == tuple(perm): continue
            m = dict(zip(T1, perm))
            S = {i: (F.seg(*[p for p in T1 if p != i]), F.seg(*[m[p] for p in T1 if p != i])) for i in T1}
            A = {i: (F.ang(i, *[p for p in T1 if p != i]), F.ang(m[i], *[m[p] for p in T1 if p != i])) for i in T1}
            outs = frozenset(eq(*x) for x in list(S.values()) + list(A.values()) if x[0] != x[1])
            pair = (frozenset(T1), frozenset(T2))
            for i in T1:
                j, l = [p for p in T1 if p != i]
                if have(*S[j]) and have(*S[l]) and have(*A[i]): yield ("SAS", pair), (S[j], S[l], A[i]), outs
            if all(have(*S[i]) for i in T1): yield ("SSS", pair), tuple(S.values()), outs
            for i, j in itertools.combinations(T1, 2):
                l = [p for p in T1 if p not in (i, j)][0]
                if have(*A[i]) and have(*A[j]) and have(*S[l]): yield ("ASA", pair), (A[i], A[j], S[l]), outs
    for a, e, c in itertools.permutations(F.P, 3):
        if not F.between(a, e, c): continue
        for b, d in itertools.permutations([p for p in F.P if p not in (a, e, c)], 2):
            if F.drawn(e, b) and F.drawn(e, d) and have(F.ang(e, a, b), F.ang(e, a, d)):
                yield ("supp", None), ((F.ang(e, a, b), F.ang(e, a, d)),), frozenset([eq(F.ang(e, c, b), F.ang(e, c, d))])
    fl = list(facts)
    for f, g in itertools.combinations(fl, 2):
        if len(f & g) == 1 and len(f ^ g) == 2: yield ("trans", None), (tuple(f), tuple(g)), frozenset([frozenset(f ^ g)])

last_bypass = ()

def two_distances(F, given, goal, child, parent, wire, banned=(), max_depth=4):
    """BFS over (fact set, monitor). Monitor: has the child application produced the wire fact,
    and did the goal come from the parent application consuming it? Returns (d_plus, d_minus)."""
    tris = F.triangles()
    start = (frozenset(given), False, ())
    frontier, seen, d_plus, d_minus = [start], {start[:2]}, None, None
    global last_bypass
    for depth in range(1, max_depth + 1):
        nxt = []
        for facts, cw, path in frontier:
            for (rule, pair), prem, outs in applications(F, facts, tris):
                if rule in banned: continue
                new = outs - facts
                cw2 = cw or ((rule, pair) in child and wire in outs)
                if not new and cw2 == cw: continue          # redundant move that changes no history
                if goal in outs:
                    consumed = wire in (eq(*x) for x in prem if x[0] != x[1])
                    if (rule, pair) in parent and cw and consumed: d_plus = d_plus or depth
                    elif not d_minus: d_minus = depth; last_bypass = path + ((rule, pair and tuple("".join(sorted(t)) for t in pair)),)
                    continue                                 # the checker ends the history at the goal
                st = (facts | outs, cw2)
                if st not in seen: seen.add(st); nxt.append(st + (path + ((rule, pair and tuple("".join(sorted(t)) for t in pair)),),))
        if d_plus and d_minus: break
        frontier = nxt
    return d_plus or math.inf, d_minus or math.inf

def forcing_rows():
    rows = []
    for cell, c_pos in (("E between A and C", 6.0), ("C between A and E", 1.5), ("C beyond A", -2.0)):
        for reader, straight in (("incidence and order on a drawn line readable", True),
                                 ("A-E and E-C read as separate segments", False)):
            P = {"A": (0.0, 0.0), "E": (3.0, 0.0), "B": (2.0, 2.0), "D": (2.0, -2.0), "C": (c_pos, 0.0)}
            base = [{"A", "B"}, {"A", "D"}, {"B", "E"}, {"D", "E"}, {"B", "C"}, {"D", "C"}]
            F = Figure(P, base + ([{"A", "E", "C"}] if straight else [{"A", "E"}, {"E", "C"}]))
            given = [eq(F.seg("A", "B"), F.seg("A", "D")), eq(F.ang("A", "B", "E"), F.ang("A", "D", "E")), eq(F.seg("B", "C"), F.seg("D", "C"))]
            goal = eq(F.ang("E", "B", "C"), F.ang("E", "D", "C"))
            child = {("SAS", (frozenset("ABE"), frozenset("ADE"))), ("SAS", (frozenset("ADE"), frozenset("ABE")))}
            parent = {("SSS", (frozenset("BCE"), frozenset("CDE"))), ("SSS", (frozenset("CDE"), frozenset("BCE")))}
            wire = eq(F.seg("B", "E"), F.seg("D", "E"))
            for mask, banned in (("full palette", ()), ("supp and ASA masked", ("supp", "ASA"))):
                global last_bypass; last_bypass = ()
                dp, dm = two_distances(F, given, goal, child, parent, wire, banned)
                rows.append((cell, reader, mask, dp, dm, last_bypass))
    return rows

if __name__ == "__main__":
    out = ["", "## Two-distance forcing test (note 15 §7.12 item 6)", "",
           "One charged move per rule application; a monitor tracks whether the parent SSS consumed the child SAS's BE = DE.",
           "d+ = cheapest history with that wire, d- = cheapest without it. Forced as unique shortest iff d+ < d-.", "",
           "| cell | reading declaration | palette | d+ | d- | forced | a cheapest bypass |", "|---|---|---|---:|---:|---|---|"]
    for cell, reader, mask, dp, dm, byp in forcing_rows():
        b = " then ".join(r + (" " + "/".join(t) if t else "") for r, t in byp)
        out.append(f"| {cell} | {reader} | {mask} | {dp} | {dm} | {'yes' if dp < dm else 'no'} | {b} |")
    path = pathlib.Path(__file__).with_name("figure_engine_report.md")
    path.write_text(path.read_text() + "\n".join(out) + "\n")
    print("\n".join(out))
