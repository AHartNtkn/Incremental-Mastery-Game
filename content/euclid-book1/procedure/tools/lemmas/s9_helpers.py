"""Helpers for worker s9's lemmas and solutions (no lemma here).

Point names are single capital letters. A step that cites a proposition has its proof written beneath it, and
that proof may name points of its own, so a solution never fixes a point's letter before the step that makes
the point: it takes the letter then, from the letters no point of the trace uses."""


def s9_letters(t, k, avoid=""):
    """k letters no point of the trace (or `avoid`) is named by: fresh_names' order, then the capitals it leaves
    out, never R (the right angle's term)."""
    used = set(t.points) | set(t.coords) | set(t.__dict__.get("reserved", ())) | {"R"} | set(t.givens) | set(avoid)
    out = [c for c in "EFGHKLMNPQSTUVWXYZOIJABCD" if c not in used][:k]
    assert len(out) == k, "no letters left"
    return out


def s9_extras(t, facts, named):
    """The points the parallels `facts` (one or a list) are written with that the step does not name (P.extra_names)."""
    facts = facts if isinstance(facts, (list, tuple)) else [facts]
    order = "".join(P.one_fact(f.value)[1] + P.one_fact(f.value)[2] for f in facts)
    return [t.points[n] for n in dict.fromkeys(order) if n not in named]


def s9_parallel(t, Pr, Ar, Br, Cr, Dr, reason, then=(), line=None):
    """Through P draw the parallel to AB (I.31) and mark where it meets the straight line CD: parallel_meet,
    with the letters of the point naming the parallel and of the meeting point taken when each is made.
    `line`: the parallel drawn by an earlier call. Returns (the point, the fact PE parallel to AB, the line)."""
    m = t.coords
    Pn, An, Bn, Cn, Dn = (x.value["pt"] for x in (Pr, Ar, Br, Cr, Dr))
    if line is None:
        aux = s9_letters(t, 1)[0]
        k0 = P.WANT["c.I31.line"]([Pr.value, Ar.value, Br.value], aux)[0]
        hit = _line_meet(m[Pn], k0, m[Cn], m[Dn])[0]
        K = free_point(t, "c.I31.line", [Pr, Ar, Br], aux, reason, avoid=[hit],
                       avoid_lines=[(m[Cn], m[Dn])] + [(m[c.value["pt"]], m[d.value["pt"]]) for c, d in then])
        line = {"K": K, "aux": aux, "fact": pick(K, P.par(Pn + aux, An + Bn)), "rays": {}}
    name = s9_letters(t, 1)[0]
    return parallel_meet(t, Pr, Ar, Br, Cr, Dr, name, None, line=line)
