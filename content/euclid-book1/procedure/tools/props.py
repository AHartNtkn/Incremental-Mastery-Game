"""The proofs of Book I's propositions, written beneath every step that cites one (P step 2: "Where a step
uses another skill as a whole, it counts as one step, with that skill's own solution written out beneath
it").

Each proof is registered under the name of the production that states the proposition (productions.py) and
is run by tools/trace.py where a step cites it: `fn(t, inputs, result)` gets the citing step's inputs (with
the vertices and points the production adds) and the result the production states, writes the proof's
steps on the same figure, and returns one ref per fact of the result, in its order. A proof cites only
propositions before its own in Book I, so no proof assumes what it proves (P "No circular solutions").
Points a proof constructs are named by `fresh`, apart from every name in the figure.
"""
from trace import P, Ref, proof  # noqa: F401

eq, gt, seg, ang, tri = P.eq, P.gt, P.seg, P.ang, P.tri


def fresh(t, k=1):
    used = set(t.points) | set(t.coords) | set(t.__dict__.get("reserved", ())) | {"R"} | set(t.givens)
    out = [c for c in "GHKLMNPQRSTUVWXYZEF" if c not in used][:k]
    assert len(out) == k, "no letters left"
    return out if k > 1 else out[0]


def byfact(refs, fact):
    """The ref among refs whose value is the fact."""
    for r in refs:
        if P.one_fact(r.value) == fact:
            return r
    raise AssertionError(f"no input states {fact}")


def pick(ref, fact):
    fs = P.facts_of(ref.value)
    k = fs.index(fact)
    if ref.parts is not None:
        return ref.parts[k]
    return Ref(f"{ref.ref}#{k}", fact)


def pt_of(t, name):
    return t.points[name]


# ---------------------------------------------------------------- I.4

def _i4_match(v):
    """The correspondence I.4 reads: the vertex V of the angle and the ends X, Y of its arms, with W, X2, Y2
    in the other triangle (productions._I4's search)."""
    s1, s2, an = (P.one_fact(x) for x in v[:3])
    sides = [P._match_sides(s1), P._match_sides(s2)]
    g1, g2 = P._match_sides(an)
    for G, H in ((g1, g2), (g2, g1)):
        X, V, Y = P.letters(G)
        U, W, Z = P.letters(H)
        for X2, Y2 in ((U, Z), (Z, U)):
            want = {tuple(sorted([seg(V, X), seg(W, X2)])), tuple(sorted([seg(V, Y), seg(W, Y2)]))}
            if {tuple(sorted(p)) for p in sides} == want:
                return V, X, Y, W, X2, Y2
    raise AssertionError("not two sides and the included angle")


@proof("I.4")
def i4(t, inputs, result):
    V, X, Y, W, X2, Y2 = _i4_match([i.value for i in inputs])
    p = lambda n: pt_of(t, n)
    a = t.step("sup.apply", [p(V), p(X), p(Y), p(W), p(X2), p(Y2)],
               f"apply the triangle {V}{X}{Y} to {W}{X2}{Y2}, the point {V} on {W} and the straight line {V}{X} on {W}{X2}")
    fVW = pick(a, ["falls", f"{V}{X}{Y}|{W}{X2}{Y2}", V, W])
    alX = pick(a, ["along", f"{V}{X}{Y}|{W}{X2}{Y2}", V + X, W + X2])
    eX = byfact(inputs[:2], eq([seg(V, X)], [seg(W, X2)]))
    eY = byfact(inputs[:2], eq([seg(V, Y)], [seg(W, Y2)]))
    fX = t.step("sup.point", [alX, eX], f"{V}{X} equals {W}{X2}, so {X} falls on {X2}")
    alY = t.step("sup.line", [alX, inputs[2]],
                 f"the angle {X}{V}{Y} equals the angle {X2}{W}{Y2}, so {V}{Y} falls along {W}{Y2}")
    fY = t.step("sup.point", [alY, eY], f"{V}{Y} equals {W}{Y2}, so {Y} falls on {Y2}")
    fit = t.step("sup.join", [fX, fY],
                 f"{X} falls on {X2} and {Y} on {Y2}: the base {X}{Y} coincides with {X2}{Y2}, since two straight lines cannot enclose a space")
    b = t.step("cn.4", [fit], f"the base {X}{Y} coincides with {X2}{Y2}, so it equals it")
    a1 = t.step("cn.4.angle", [fVW, fX, fY], f"the angle {V}{X}{Y} coincides with {W}{X2}{Y2}, so it equals it")
    a2 = t.step("cn.4.angle", [fVW, fY, fX], f"the angle {V}{Y}{X} coincides with {W}{Y2}{X2}, so it equals it")
    tr = t.step("cn.4.triangle", [fVW, fX, fY], f"the whole triangle {V}{X}{Y} coincides with {W}{X2}{Y2}, so it equals it")
    return [b, a1, a2, tr]


# ---------------------------------------------------------------- I.1 (a construction: the pattern for the rest)

@proof("c.I1")
def c_i1(t, inputs, result):
    a, b = inputs
    A, B, N = a.value["pt"], b.value["pt"], result["pt"]
    c1 = t.step("g.circle", [a, b], f"with centre {A} and distance {A}{B} describe a circle")
    c2 = t.step("g.circle", [b, a], f"with centre {B} and distance {B}{A} describe a circle")
    n = t.step("g.mark", [c1, c2, a, b], f"mark {N}, where the circles cut one another",
               result={"pt": N, "at": list(result["at"])})
    f1 = t.step("def.circle", [c1, a, b, n], f"{A} is the centre of the circle through {B} and {N}: {A}{N} equals {A}{B}")
    f2 = t.step("def.circle", [c2, b, a, n], f"{B} is the centre of the circle through {A} and {N}: {B}{N} equals {B}{A}")
    want = P.facts_of(result)
    return [f1 if f1.value == want[0] else f2, f2 if f1.value == want[0] else f1]


# The proofs may also live in tools/props_<group>.py: each runs in this module's namespace (proof, P, Ref,
# fresh, byfact, pick and the term helpers above).
import pathlib as _pl  # noqa: E402
for _mod in sorted(_pl.Path(__file__).resolve().parent.glob("props_*.py")):
    exec(compile(_mod.read_text(), str(_mod), "exec"), globals())
