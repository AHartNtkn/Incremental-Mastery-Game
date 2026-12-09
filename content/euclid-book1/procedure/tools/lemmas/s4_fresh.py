"""Names for the points worker s4's lemmas and solutions make. A point's name is one character (every term is
written with one letter a point), and a long trace with lemmas and proofs written beneath its steps needs more
points than there are capitals; the capitals are left to the proofs of Book I's propositions (props.fresh), and
these points take small letters, leaving out those that begin a term ("s:", "a:", "t:", "q:", "n:", "r:", "c:",
"u:"), then small Greek letters."""

S4_LETTERS = "ghkmpvwxyzbdefijlo" + "αβγδεζηθικλμνξπρστφχψω"


def s4_fresh(t, k=1):
    """k one-letter names no point of the trace is named by, in order."""
    used = set(t.points) | set(t.coords) | set(t.__dict__.get("reserved", ())) | {"R"} | set(t.givens)
    out = [c for c in S4_LETTERS if c not in used][:k]
    assert len(out) == k, "no letters left"
    return out
