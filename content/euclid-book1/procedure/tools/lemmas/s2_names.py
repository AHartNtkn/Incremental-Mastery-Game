def s2_names(t, k, avoid=""):
    """k letters for points a step is about to make, none of them a point's name already. They are taken from
    the end of the alphabet: a construction or proposition the step cites may make points of its own before
    the step marks its result, and those take letters from the start (props.fresh, solve.fresh_names), so a
    letter chosen from the start before the call can be taken during it."""
    used = set(t.points) | set(t.coords) | set(t.__dict__.get("reserved", ())) | {"R"} | set(t.givens) | set(avoid)
    out = [c for c in "ZYXWVUTSRQPNMLKHGFE" if c not in used][:k]
    assert len(out) == k, "no letters left"
    return out


def s2_join(t, A, B, reason, at=None):
    """The straight line AB: joined, unless a step already drew it (a construction's proof often draws the
    line the construction asks for). Returns the ref of a drawn straight line of AB holding the place `at`
    (by default the middle of AB)."""
    a, b = A.value["pt"], B.value["pt"]
    if t.drawn(a, b):
        m = t.coords
        return t.on_drawn(a, b, at or ((m[a][0] + m[b][0]) / 2, (m[a][1] + m[b][1]) / 2))
    return t.step("g.join", [A, B], reason)
