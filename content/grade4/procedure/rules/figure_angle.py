"""Grade 4: figure_angle's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A figure is given the way the problems give it: lines named by two
points ("AB"), rays from the meeting point named by it and one point ("DF"), the meeting point, and an angle marked
right ("∠UOW"). Angles are named "∠XOY" with the meeting point in the middle; measures are whole numbers of degrees.

The names alone don't fix the order of the rays around the point (a drawing does), so the rules read the figure as
every arrangement of the rays that the measures known allow: each line's two rays are opposite, and each known angle
is the angle between its two rays one way or the other round. A rule is right on a result some such arrangement
gives.
"""
import itertools as _it


def _rays(figure):
    """Each line's two rays as opposite pairs, and the other rays."""
    meet = figure["meet"]
    lines = [tuple(l) for l in figure.get("lines", [])]
    rays = [r.replace(meet, "") for r in figure.get("rays", [])]
    if any(len(l) != 2 for l in lines) or any(len(r) != 1 for r in rays):
        raise ValueError(figure)
    return meet, lines, rays


def _ends(name, meet):
    n = name.replace("∠", "")
    if len(n) != 3 or n[1] != meet:
        raise ValueError(name)
    return n[0], n[2]


def _known(figure, known):
    meet = figure["meet"]
    out = [(*_ends(k, meet), v) for k, v in known.items()]
    if figure.get("right"):
        out.append((*_ends(figure["right"], meet), 90))
    return out


def _arrangements(figure, known):
    """Every placing of the rays the known measures reach, as {ray: direction in degrees}, the first ray at 0."""
    meet, lines, _ = _rays(figure)
    cons = [(x, y, m) for x, y, m in _known(figure, known)] + [(a, b, 180) for a, b in lines]
    if not cons:
        return []
    start = cons[0][0]
    out = []

    def grow(placed):
        for x, y, m in cons:
            if (x in placed) != (y in placed):
                a, b = (x, y) if x in placed else (y, x)
                for s in (1, -1):
                    grow({**placed, b: (placed[a] + s * m) % 360})
                return
        if all(_measure(placed[x], placed[y]) == m for x, y, m in cons if x in placed and y in placed):
            if placed not in out:
                out.append(placed)

    grow({start: 0})
    return out


def _measure(u, v):
    d = (v - u) % 360
    return min(d, 360 - d)


def _find_check(result, figure, known, find):
    x, y = _ends(find, figure["meet"])
    ms = {_measure(p[x], p[y]) for p in _arrangements(figure, known) if x in p and y in p}
    if not ms:
        raise ValueError("the known measures don't reach the angle")
    return result in ms


def _straight_check(result, figure, known):
    """[180, the known parts]: for some line and one side of it, angles that go in turn from one end of the line to
    the other fill the side, all but one of them known."""
    if not isinstance(result, list) or not result or result[0] != 180:
        return False
    parts = sorted(result[1:])
    meet, lines, _ = _rays(figure)
    names = {frozenset((x, y)): m for x, y, m in _known(figure, known)}
    for p in _arrangements(figure, known):
        for a, b in lines:
            if a not in p or b not in p:
                continue
            for s, e in ((a, b), (b, a)):
                # rays strictly inside the side that turns from s to e counterclockwise
                inside = sorted((r for r in p if 0 < (p[r] - p[s]) % 360 < 180), key=lambda r: (p[r] - p[s]) % 360)
                for k in range(len(inside) + 1):
                    for chosen in _it.combinations(inside, k):
                        chain = [s, *chosen, e]
                        angles = [frozenset(chain[i:i + 2]) for i in range(len(chain) - 1)]
                        unknown = [g for g in angles if g not in names]
                        if len(unknown) == 1 and sorted(names[g] for g in angles if g in names) == parts:
                            return True
    return False


def _opposite_check(result, figure, known):
    """The measure of the angle across from a known angle between two lines' rays, which equals it."""
    meet, lines, _ = _rays(figure)
    line_of = {r: i for i, l in enumerate(lines) for r in l}
    return any(x in line_of and y in line_of and line_of[x] != line_of[y] and result == m
               for x, y, m in _known(figure, known))


RULES = {
    "figure_angle": {
        "result": {
            "words": "the measure of the angle asked for, as the known measures and the lines through the point fix it",
            "check": _find_check,
        },
        "straight": {
            "words": "the angles that turn in order from one end of a line through the point to its other end, on one "
                     "side of it, add up to 180°: 180 and the measures of all but one of those angles, which are known",
            "check": _straight_check,
        },
        "opposite": {
            "words": "the measure of the angle across the point from a known angle between two crossing lines: it "
                     "equals the known angle",
            "check": _opposite_check,
        },
    },
}
