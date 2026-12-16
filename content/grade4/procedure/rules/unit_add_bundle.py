"""Grade 4: unit_add_bundle's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A place-value unit is named in words ("ten thousands"); an amount is
written as counts of units, largest first ("1 thousand 2 hundreds"), as compose_units writes its result. The skill
has no steps of its own (it adds with unit_add_sub and bundles with compose_units), so it has only its result.
"""

_LADDER = ["thousandth", "hundredth", "tenth", "one", "ten", "hundred", "thousand", "ten thousand",
           "hundred thousand", "million", "ten million", "hundred million", "billion"]


def _singular(unit):
    u = " ".join(unit.split())
    return u[:-1] if u.endswith("s") and u[:-1] in _LADDER else u


def _name(n, unit):
    return f"{n} {unit if n == 1 else unit + 's'}"


def _bundled(a, b, u):
    """a u + b u, each ten of a unit bundled as one of the next larger unit, largest unit first."""
    i = _LADDER.index(_singular(u))
    t, parts = a + b, []
    while t:
        if i >= len(_LADDER):
            raise ValueError("past the largest unit named")
        t, r = divmod(t, 10)
        if r or not parts and not t:
            parts.append(_name(r, _LADDER[i]))
        i += 1
    return " ".join(reversed(parts)) if parts else _name(0, _singular(u))


def _terms(v):
    """An amount as its non-zero counts by unit, largest first: [[unit, count]]."""
    if not isinstance(v, str):
        raise ValueError(v)
    out, toks, i = {}, v.split(), 0
    while i < len(toks):
        n, j = int(toks[i]), i + 1
        while j < len(toks) and not toks[j].isdigit():
            j += 1
        u = _singular(" ".join(toks[i + 1:j]))
        if u not in _LADDER:
            raise ValueError(v)
        out[u] = out.get(u, 0) + n
        i = j
    return sorted(([u, n] for u, n in out.items() if n), key=lambda t: -_LADDER.index(t[0]))


RULES = {
    "unit_add_bundle": {
        "result": {
            "words": "a u + b u in the largest units possible: the counts added, then each ten of a unit bundled as "
                     "one of the next larger unit, written as the counts of each unit, largest first",
            "run": _bundled,
            "same": _terms,
        },
    },
}
