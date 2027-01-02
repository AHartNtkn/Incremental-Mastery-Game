#!/usr/bin/env python3
"""The drawings that the facts about shapes, angles and turns are asked with, written to content/grade4/figures.json.

    python3 content/grade4/methods/figures.py

Each fact gets several, of different sizes and turned different ways, so that what is learned is the kind of shape and
not one drawing. They are true to measure, and a property that a shape's name denies is missing by enough to see: sides
that aren't equal differ by an eighth or more, and an angle that isn't right is at least 12 degrees off. The format is
interfaces/src/board/problem.ts. A thick line is a side, which the player can lift (interfaces/src/board/probe.ts).
"""
import json
import random
import sys
from math import atan2, degrees, dist

from lessons import ROOT
from lessons_figures import arc, fit, path, polar, triangle, turned

W, H, PAD = 300, 230, 18
OFF, LESS = 12, .875
MANY = 8


def drawn(points):
    """A shape as large as fits."""
    return fit(points, (PAD, PAD, W - PAD, H - PAD))


def middled(points):
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    dx, dy = W / 2 - (max(xs) + min(xs)) / 2, H / 2 - (max(ys) + min(ys)) / 2
    return [(x + dx, y + dy) for x, y in points]


def figure(*marks):
    return dict(w=W, h=H, probe="beside", marks=list(marks))


def shape(points, r):
    """Standing straight about one time in three."""
    return figure(path(*drawn(turned(points, r.choice([0, r.randrange(360), r.randrange(360)]))), close=True))


def angle(a, r, mark=True):
    """Its sides differ in length, since that changes nothing."""
    start, one, two = r.randrange(360), r.randrange(95, 125), r.randrange(95, 125)
    end, at, other = middled([polar(0, 0, one, start), (0, 0), polar(0, 0, two, start + a)])
    return figure(path(end, at, other), *([arc(*at, 24, start, start + a, thin=True)] if mark else []))


def full(r):
    start, (x, y) = r.randrange(360), (W / 2, H / 2)
    tip, back = polar(x, y, 46, start + 356), 356 - 14
    return figure(path(polar(x, y, 98, start), (x, y)), arc(x, y, 46, start + 4, start + 356, thin=True),
                  path(polar(x, y, 53, start + back), tip, polar(x, y, 39, start + back), thin=True))


def slanted(a, b, lean):
    """Two pairs of parallel sides, a and b long, with this angle between them."""
    x, y = polar(0, 0, b, lean)
    return [(0, 0), (a, 0), (a + x, -y), (x, -y)]


def lean(r):
    return r.choice([-1, 1]) * r.randrange(52, 90 - OFF) % 180


def trapezoid(r):
    foot, top, high = 100, r.randrange(40, 72), r.randrange(45, 75)
    left = r.choice([0, (foot - top) / 2, r.randrange(-15, 30)])
    return [(0, 0), (foot, 0), (left + top, high), (left, high)]


def scalene(r):
    while True:
        a, b = r.randrange(28, 120), r.randrange(28, 120)
        if 28 <= 180 - a - b:
            return triangle(a, b, 180 - a - b)


def isosceles(r):
    foot = r.choice([r.randrange(28, 52), r.randrange(68, 77)])
    return triangle(foot, foot, 180 - 2 * foot)


FACTS = {
    "anglename:<": lambda r: angle(r.randrange(25, 91 - OFF), r),
    "anglename:=": lambda r: angle(90, r),
    "anglename:>": lambda r: angle(r.randrange(90 + OFF, 160), r),
    "sidename:0": lambda r: shape(scalene(r), r),
    "sidename:1": lambda r: shape(isosceles(r), r),
    "sidename:3": lambda r: shape(triangle(60, 60, 60), r),
    "shapename:one pair": lambda r: shape(trapezoid(r), r),
    "shapename:two pairs": lambda r: shape(slanted(100, r.randrange(45, 80), lean(r)), r),
    "shapename:two pairs, equal sides": lambda r: shape(slanted(100, 100, lean(r)), r),
    "shapename:two pairs, equal sides, right corners": lambda r: shape(slanted(100, 100, 90), r),
    "shapename:two pairs, right corners": lambda r: shape(slanted(100, r.randrange(40, 80), 90), r),
    "turn:right": lambda r: angle(90, r),
    "turn:straight": lambda r: angle(180, r),
    "turn:full": full,
}


def measured(fig):
    """What the drawing shows, measured on it: its sides' lengths, its corners and how many pairs of sides are parallel."""
    p = fig["marks"][0]["path"]
    n = len(p)
    sides = [dist(p[i], p[(i + 1) % n]) for i in range(n)]
    way = [degrees(atan2(p[(i + 1) % n][1] - p[i][1], p[(i + 1) % n][0] - p[i][0])) for i in range(n)]
    corners = [180 - abs((way[i] - way[i - 1] + 180) % 360 - 180) for i in range(n)]
    apart = [min(d, 180 - d) for d in ((way[i] - way[i + 2]) % 180 for i in range(2))] if n == 4 else []
    return sides, corners, apart


def clear(fact, fig):
    """Whether the drawing shows what the fact says, and nothing that is nearly so."""
    if not fact.startswith(("sidename", "shapename")):
        return True
    sides, corners, apart = measured(fig)
    pairs = [(min(a, b) / max(a, b)) for i, a in enumerate(sides) for b in sides[:i]]
    equal, near = sum(v > .99 for v in pairs), any(LESS < v <= .99 for v in pairs)
    right, almost = sum(abs(c - 90) < 1 for c in corners), any(1 <= abs(c - 90) < OFF for c in corners)
    if fact.startswith("sidename"):
        return not near and equal == int(fact[-1]) and min(sides) > 45
    parallel, off = sum(v < 1 for v in apart), any(1 <= v < OFF for v in apart)
    want = dict(pairs=2 if "two pairs" in fact else 1, equal="equal sides" in fact, right="right corners" in fact)
    if fact == "shapename:one pair":                     # its other sides and its corners can be anything
        return parallel == 1 and not off and not almost and min(sides) > 45
    return not (near or almost or off) and (parallel, equal == 6, right == 4) == (want["pairs"], want["equal"], want["right"]) and min(sides) > 45


def figures(fact):
    r, out = random.Random(fact), []
    while len(out) < MANY:
        fig = FACTS[fact](r)
        if clear(fact, fig):
            out.append(fig)
    return out


if __name__ == "__main__":
    out = ROOT / "content/grade4/figures.json"
    out.write_text("{\n" + ",\n".join(f"{json.dumps(k)}: [\n" + ",\n".join(json.dumps(f, separators=(",", ":")) for f in figures(k)) + "]" for k in FACTS) + "\n}\n")
    print(f"{out.relative_to(ROOT)}: {MANY} drawings for each of {len(FACTS)} facts", file=sys.stderr)
