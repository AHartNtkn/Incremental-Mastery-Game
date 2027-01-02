"""Which problems have a probe for amounts at the foot of the board (interfaces/src/board/bench.ts), and what it shows in
their walks. Each skill here is left able to fail: nothing the probe draws is the answer, only the amounts that the player
clips it to. So skills that compare amounts, or whose answer could be counted off, have none.

In a walk the amounts come onto the bench as the steps that find them are made. A lay is (after how many steps, in which
lane or set, the amount, how it is written) and what more there is to say of it."""
from math import gcd

from lessons_numbers import UNITS


def lay(after, place, v, s=None, **more):
    return {"after": after, "in": place, "v": round(v, 6), "s": str(v if s is None else s), **more}


def own(after, place, v, s=None, **more):
    """One the player has worked out."""
    return lay(after, place, v, s, mine=True, **more)


def part(after, place, a, b, whole=0, make=lay):
    return make(after, place, whole + a / b, f"{whole} {a}/{b}" if whole else f"{a}/{b}", bottom=b)


def into_both(n, *pairs):
    """The two numbers of each pair, and at the end the largest number that goes into both, laid end to end."""
    return [x for k, (a, b) in enumerate(pairs) for x in (lay(0, 3 * k, a, kind=k), lay(0, 3 * k + 1, b, kind=k), *[own(n, 3 * k + 2, gcd(a, b), kind=k)] * (max(a, b) // gcd(a, b)))]


def less(n, *pairs, left=lambda a, b: a - b):
    """What is left of the larger lies behind the smaller, and the two are as long as the larger."""
    out = []
    for k, p in enumerate(pairs):
        a, b = max(p), min(p)
        out += [lay(0, 2 * k, a, kind=k), *[lay(0, 2 * k + 1, b, kind=k)] * ((a - left(a, b)) // b), own(k + 1, 2 * k + 1, left(a, b), kind=k)]
    return out


def next_ones(n, *rows):
    """Each pattern, and the number that comes next. Finding that takes one step more where the pattern multiplies."""
    out, after = [], 0
    for k, (a, b, c) in enumerate(rows):
        times = b * b == a * c
        after = n if k == len(rows) - 1 else after + 3 + times
        out += [*(lay(0, 4 * k + i, v, kind=k) for i, v in enumerate((a, b, c))), own(after, 4 * k + 3, c * b // a if times else 2 * c - b, kind=k)]
    return out


def units(n, *xs):
    return [x for k, (w, u, v) in enumerate(xs) for x in (lay(0, 2 * k, w * UNITS[u, v], f"{w} {u}", kind=k), own(2 * k + 2, 2 * k + 1, w * UNITS[u, v], f"{w * UNITS[u, v]} {v}", kind=k))]


def parts_of(n, w, a, u, v, make, after):
    k = UNITS[u, v]
    return [make(after, 0, w * k, f"{w} {u}"), make(after and n, 0, a, f"{a} {v}")]


def line_plot(n, b, first, *counts):
    """Every ribbon, end to end, and how long they are together."""
    ribbons = [first + i for i, c in enumerate(counts) for _ in range(c)]
    return [*(part(0, 0, a, b) for a in ribbons), part(n, 1, sum(ribbons) % b, b, sum(ribbons) // b, own) if sum(ribbons) % b else own(n, 1, sum(ribbons) // b)]


def ribbons(n, first, *counts):
    """The ribbons over each number, end to end. Their length together is for the squares to say."""
    return [lay(0, k, first + i) for k, i in enumerate(i for i, c in enumerate(counts) if c) for _ in range(counts[i])]


def lowest(a, b):
    g = gcd(a, b)
    return a // g, b // g


def joined(n, sign, s):
    """Added: both poured together, beside the answer. Taken away: the answer is poured back to what was taken."""
    a, b, c, d = s
    top, bottom = (a * d + (1 if sign == "+" else -1) * c * b), b * d
    end = lowest(top, bottom)
    if sign == "+":
        return [part(0, 0, a, b), part(0, 0, c, d), part(n, 1, *end, make=own)]
    return [part(0, 0, a, b), part(0, 1, c, d), part(n, 1, *end, make=own)]


def decimals(n, *xs):
    return [x for k, (a, b) in enumerate(xs) for x in (part(0, 2 * k, a, b), own(2 * k + 2, 2 * k + 1, a / b, bottom=b))]


# skill: which probe, and what its walk shows: made from how many steps the walk has, and the problem's numbers
STRIPS = {
    "gone.1": lambda n, x, z: [lay(0, 0, x), lay(0, 1, z), own(n, 1, x - z)],
    "undo.2": lambda n, x, z: [lay(0, 0, x), lay(0, 0, z), own(n, 1, x + z)],
    "undo.4": lambda n, k, z: [*[lay(0, 0, z)] * k, own(n, 1, k * z)],
    "trend.1": lambda n, *r: next_ones(n, r),
    "grow.1": lambda n, *r: next_ones(n, r),
    "grow.2": next_ones,
    "difference.1": less,
    "gcd.1": lambda n, *ps: less(n, *ps, left=lambda a, b: a % b),
    "dividesother.1": into_both,
    "takeaway.1": lambda n, x, d: [lay(0, 0, x), *[lay(0, 1, d)] * (x // d), own(n, 1, x % d)],
    "judged.2": lambda n, x, d: [lay(0, 0, x), *[lay(0, 1, d)] * (x // d + 1), *[lay(3, 2, d)] * (x // d), own(n, 2, x % d)],
    "tosmaller.1": units,
    "tolarger.1": lambda n, w, a, u, v: [lay(0, 1, w * UNITS[u, v] + a, f"{w * UNITS[u, v] + a} {v}"), *parts_of(n, w, a, u, v, own, 2)],
    "joinunits.1": lambda n, w, a, u, v: [*parts_of(n, w, a, u, v, lay, 0), own(n, 1, w * UNITS[u, v] + a, f"{w * UNITS[u, v] + a} {v}")],
    "marks.1": ribbons,
    "marksnext.1": line_plot,
}
GLASSES = {
    "plusparts.1": joined, "plusparts.2": joined, "minusparts.1": joined,
    "smallerparts.1": lambda n, a, b, k: [part(0, 0, a, b), part(n, 1, a * k, b * k, make=own)],
    **{s: lambda n, a, b: [part(0, 0, a, b), part(n, 1, *lowest(a, b), make=own)] for s in ("lowest.1", "lowest.2", "onward.2")},
    "toimproper.1": lambda n, w, a, b: [part(0, 0, a, b, w), part(n, 1, w * b + a, b, make=own)],
    "addmixed.1": lambda n, w, a, v, c, b: [part(0, 0, a, b), part(0, 1, c, b), part(2, 2, a + c, b, make=own)],
    "subtractmixed.1": lambda n, w, a, v, c, b: [part(0, 0, a, b), part(0, 1, c, b), part(1, 2, a + b, b, make=own), part(n, 3, a + b - c, b, make=own)],
    "timesfraction.1": lambda n, k, a, b: [part(0, 0, a, b), part(1, 1, k * a, b, make=own), part(n, 2, k * a % b, b, k * a // b, own)],
    "nowholes.1": decimals, "hundredths.1": decimals,
}
# Each line of the board is about amounts of its own, with a scale of its own.
ROWS = {"grow.2", "dividesother.1"}


def units_in(skill, h):
    """The units of a problem: each with the pair it belongs to, and how much one is."""
    pairs = [x[1:] for x in h] if skill == "tosmaller.1" else [h[2:]]
    return {w: [k, size] for k, (u, v) in enumerate(pairs) for w, size in ((u, UNITS[u, v]), (v, 1))}


def with_bench(skill, h, p):
    """The problem with its probe, if its skill has one."""
    made = {**STRIPS, **GLASSES}.get(skill)
    if not made:
        return p
    kind = "strips" if skill in STRIPS else "glasses"
    bench, unit = dict(kind=kind), units_in(skill, h) if skill in ("tosmaller.1", "tolarger.1", "joinunits.1") else {}
    if unit:
        bench["units"] = unit
    if skill in ROWS:
        bench["rows"] = True
    return {**p, "bench": bench, "walk": {**p["walk"], "bench": dict(kind=kind, lay=made(len(p["walk"]["steps"]), *h))}}
