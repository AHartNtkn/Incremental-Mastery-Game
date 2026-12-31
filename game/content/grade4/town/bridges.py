"""The bridges of the classroom city: each its own, made of what the two neighborhoods it joins are made of.

plan.py says where each one crosses, how it is turned and how high it climbs (BRIDGES). ground.py draws all of a bridge but its
near side, with its footings, its shadow and its reflection. The near side is scenery (scenery/bridge-*.py), a half to each
sprite, so that people crossing pass behind it.
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools/art")]
import plan   # noqa: E402

STEP = .2


class Span:
    """Draws on a bridge in its own measure: `a` along it from its middle (to the east), `b` across it (away from us), z up from the water."""

    def __init__(self, k, name):
        self.k, self.b = k, plan.BRIDGES[name]
        self.c, self.s = math.cos(self.b.turn), math.sin(self.b.turn)

    def spot(self, a, b):
        return a * self.c - b * self.s, a * self.s + b * self.c

    def top(self, a):
        return self.b.top(a)

    def box(self, mat, a, b, z, w, d, h, **kw):
        """Its middle at (a, b), its foot at z."""
        self.k.turned(mat, *self.spot(a, b), z, w, d, h, self.b.turn, **kw)

    def ball(self, mat, a, b, z, r, tall=1, **kw):
        self.k.ball(mat, *self.spot(a, b), z, r, tall, **kw)

    def cyl(self, mat, a, b, z, r, h, **kw):
        self.k.cyl(mat, *self.spot(a, b), z, r, h, **kw)

    def cone(self, mat, a, b, z, r0, r1, h, **kw):
        self.k.cone(mat, *self.spot(a, b), z, r0, r1, h, **kw)

    def line(self, mat, a0, z0, a1, z1, b, thick, d=.2, sag=0.0, **kw):
        """A bar, or a cord that sags, from one point of a side to another."""
        n = max(2, round(math.hypot(a1 - a0, z1 - z0) / (thick * .7)))
        for i in range(n + 1):
            t = i / n
            self.box(mat, a0 + (a1 - a0) * t, b, z0 + (z1 - z0) * t - 4 * sag * t * (1 - t) - thick / 2, thick, d, thick, **kw)

    def deck(self, thick, boards, wide=.4, over=0.0):
        """Boards laid across, climbing with the bridge. Each is a (material, colour)."""
        n = round(2 * self.b.long / wide)
        for i in range(n):
            a = -self.b.long + (i + .5) * 2 * self.b.long / n
            mat, colour = boards[i % len(boards)]
            for j in (-.25, .25):
                at = a + j * wide
                self.box(mat, at, 0, max(0, self.top(at) - thick), wide / 2 + .02, 2 * self.b.half + over, min(thick, self.top(at)) + .02, colour=colour)

    def arch(self, mat, colour, reach, high, thick=.3, facing=None):
        """Masonry under the deck, open to the water within `reach` of the middle."""
        n = round(2 * self.b.long / STEP)
        for i in range(n):
            a = -self.b.long + (i + .5) * STEP
            foot = high * math.sqrt(max(0, 1 - (a / reach) ** 2))
            h = self.top(a) - thick - foot
            if h > .05:
                self.box(mat, a, 0, foot, STEP + .02, 2 * self.b.half - .1, h, colour=colour)
                if facing and foot:
                    self.box(mat, a, -self.b.half, foot, STEP + .02, .1, .22, colour=facing)

    def pads(self):
        """The threshold stone at each end, let into the quay."""
        for side in (-1, 1):
            self.box("cream", side * (self.b.long + .35), 0, 0, .8, 2 * self.b.half + .7, .1, colour="#d8ccb0")


def bands(s, b, near):
    """Science and the Supply Shelves: a deck hung on rubber bands between laboratory stands, its ends held by bulldog clips."""
    L = s.b.long
    if not near:
        s.pads()
        s.deck(.35, [("cream", "#d8ab6e"), ("cream", "#e4bd83"), ("cream", "#d7ae76")], .42)
        for side in (-1, 1):      # the feet the stands are planted on
            s.box("metal", side * 2.35, 0, 0, .9, 2 * s.b.half + 1.3, .34)
        for side in (-1, 1):
            s.box("black", side * (L - .1), 0, 0, .42, 2 * s.b.half + .3, .14)
            for u in (-1, 1):
                s.box("black", side * (L - .1), u * s.b.half, .1, .6, .7, .55)
                s.line("metal", side * (L + .1), .6, side * (L + .75), 1.1, u * s.b.half, .13, .5)
    for side in (-1, 1):
        a = side * 2.35
        s.cyl("metal", a, b, 0, .17, 4.3)
        s.box("orange", a, b, 3.75, .5, .5, .42)
        s.ball("black", a, b, 4.4, .2)
        s.cyl("orange", a, b, .3, .3, .22)
    for lift, mat in ((0, "red"), (.28, "yellow")):
        s.line(mat, -2.35, 3.95 - lift, 2.35, 3.95 - lift, b, .15, .15, sag=2.1 - lift * .4)
        for side in (-1, 1):
            s.line(mat, side * 2.35, 3.95 - lift, side * (L - .1), .5, b, .15, .15)
    for a in (-1.6, -.8, 0, .8, 1.6):
        t = (a + 2.35) / 4.7
        z = 3.95 - 4 * 2.1 * t * (1 - t)
        s.box("blue", a, b, s.top(a), .1, .1, max(.1, z - s.top(a)))
    n = 24
    for i in range(n):
        a = -L + (i + .5) * 2 * L / n
        s.box("teal", a, b, max(0, s.top(a) - .4), 2 * L / n + .02, .16, .55 if s.top(a) > .4 else s.top(a) + .15)


def protractor(s, b, near):
    """The hall and Measuring Corner: a stone arch with a ruler's edge, under two brass protractors."""
    L = s.b.long
    if not near:
        s.pads()
        s.arch("cream", "#d8ccb0", 2.15, 1.15, facing="#c39d63")
        s.deck(.3, [("cream", "#f4e8cc"), ("cream", "#e9dabc")], .5, over=.1)
        for side in (-1, 1):
            for u in (-1, 1):
                s.box("cream", side * 2.45, u * (s.b.half + .1), 0, .7, .6, 1, colour="#c8c1c8")
    n = 30
    for i in range(n):       # the ruler
        a = -L + (i + .5) * 2 * L / n
        s.box("yellow", a, b, max(0, s.top(a) - .25), 2 * L / n + .02, .2, .85, colour="#f0c95c")
        if i % 2 == 0:
            s.box("black", a, b - .11, s.top(a) + (.12 if i % 4 else -.02), .1, .06, .5 if i % 4 else .64)
    r, foot = 2.5, s.top(2.5) + .3
    for i in range(41):      # the protractor
        t = math.pi * i / 40
        s.box("brass", r * math.cos(t), b, foot + r * 1.02 * math.sin(t), .34, .16, .34)
    for i in range(1, 12):
        t = math.pi * i / 12
        long = .5 if i % 3 else .85
        s.line("darkwood" if i % 3 else "red", (r - .1) * math.cos(t), foot + (r - .1) * math.sin(t) + .17, (r - long) * math.cos(t), foot + (r - long) * math.sin(t) + .17, b, .1, .1)
    for side in (-1, 1):
        s.box("cream", side * (L - .1), b, 0, .55, .55, 1.5)
        s.ball("brass", side * (L - .1), b, 1.75, .3)


def brushes(s, b, near):
    """The Art Table and Lunchbox Row: a wafer laid over a tin of paint and a jar of jam, with paintbrushes for rails."""
    L = s.b.long
    if not near:
        s.pads()
        for a, mat, band in ((-1.25, "metal", "blue"), (1.25, "filling", "white")):
            s.cyl(mat, a, 0, 0, s.b.half * .8, s.top(a) - .3)
            s.cyl(band, a, 0, .25, s.b.half * .83, .45)
        for x, z in ((-1.7, .5), (-1.2, .15), (-.8, .4)):
            s.box("blue", x, -s.b.half * .72, z, .22, .2, .7)
        s.deck(.5, [("cream", "#c39d63"), ("cream", "#e4bd83"), ("cream", "#d7ae76"), ("cream", "#e4bd83")], .36)
        n = 26
        for i in range(n):   # the filling between its layers
            a = -L + .4 + (i + .5) * (2 * L - .8) / n
            s.box("pink", a, 0, max(.02, s.top(a) - .34), (2 * L - .8) / n + .02, 2 * s.b.half + .12, .16)
    n = 34
    for i in range(n):
        t = (i + .5) / n
        a = -L - .2 + t * (2 * L + .3)
        z, w = max(s.top(a), 0) + .62, (2 * L + .3) / n + .02
        if t < .17:          # bristles, wet with paint
            s.box("red" if t < .08 else "darkwood", a, b, z - .24 * (.5 + t * 3), w, .34, .48 * (.5 + t * 3))
        elif t < .3:
            s.box("metal", a, b, z - .22, w, .34, .44)
        else:
            fat = .19 + .1 * math.sin((t - .3) / .7 * math.pi)
            s.box("teal" if b < 0 else "purple", a, b, z - fat, w, .3, 2 * fat)
    for a in (-2.2, -1.1, 0, 1.1, 2.2, 3.1):
        if abs(a) < L:
            s.box("bread", a, b, s.top(a) - .1, .2, .2, .6)


def pencils(s, b, near):
    """The Art Table and Sharpener Yard, by way of Lunchbox Row: pencils side by side, bent over the river, and a rope on pencil stubs."""
    L, half = s.b.long, s.b.half
    colours = ("red", "yellow", "blue", "green", "orange", "purple")
    if not near:
        s.pads()
        w = 2 * half / 6
        for j, mat in enumerate(colours):
            at, shift = -half + (j + .5) * w, (.0, .5, .15, .65, .3, .45)[j]
            n = 36
            for i in range(n):
                a = -L - .5 + (i + .5) * (2 * L + 1) / n
                part = (a + L + .5 - shift)
                if part < 0:
                    continue
                m, g = ("black", .3) if part < .35 else ("bread", min(1, .3 + part * .7)) if part < 1 else ("pink", 1) if a > L + .2 - shift * .5 else ("metal", 1.04) if a > L - .15 - shift * .5 else (mat, 1)
                z = max(s.top(a), .12)
                s.box(m, a, at, max(0, z - .42), (2 * L + 1) / n + .02, w * g - .03, min(.42, z) + (.03 if j % 2 else 0))
        for a in (-1.5, 1.5):       # trestles of crossed pencils
            for u in (-1, 1):
                s.cyl("lightwood", a, u * (half - .3), 0, .2, s.top(a) - .3)
            s.box("darkwood", a, 0, s.top(a) - .62, .26, 2 * half + .4, .24)
    posts = [-L + .2, -L * .36, L * .36, L - .2]
    for i, a in enumerate(posts):
        mat, foot = colours[(i * 2 + (0 if b < 0 else 1)) % 6], s.top(a)
        s.cyl(mat, a, b, max(0, foot - .5), .24, 1.2 + min(.5, foot))
        s.cone("bread", a, b, foot + 1.2, .24, .08, .36)
        s.cone("black", a, b, foot + 1.5, .09, 0, .16)
    for a0, a1 in zip(posts, posts[1:]):
        s.line("cream", a0, s.top(a0) + .95, a1, s.top(a1) + .95, b, .12, .12, sag=.28)


def squares(s, b, near):
    """The Art Table and Sharpener Yard: set squares braced into a truss between two pocket sharpeners."""
    L, half = s.b.long, s.b.half
    if not near:
        s.pads()
        for side in (-1, 1):       # the sharpeners it rests on
            s.box("metal", side * (L - .75), 0, 0, 1.3, 2 * half + .9, .62)
            s.box("metal", side * (L - .75), -half - .47, .1, 1.2, .1, .4, colour="#b4abc2")
            s.k.disc("brass", *s.spot(side * (L - .75), -half - .62), .32, .17, .12)
        s.deck(.3, [("cream", "#c8c1c8"), ("cream", "#e6e3e3"), ("cream", "#c8c1c8")], .4)
    n = 26
    for i in range(n):
        a = -L + .3 + (i + .5) * (2 * L - .6) / n
        s.box("orange", a, b, max(0, s.top(a) - .32), (2 * L - .6) / n + .02, .2, .55 if s.top(a) > .32 else s.top(a) + .23)
    tall = 2.5
    for side in (-1, 1):           # their right angles stand back to back in the middle
        s.line("orange", side * .22, s.top(0) + .2, side * .22, s.top(0) + tall, b, .3)
        s.line("orange", side * .22, s.top(0) + tall, side * (L - .5), s.top(L - .5) + .25, b, .3)
        s.line("yellow", side * .75, s.top(.75) + .35, side * .75, s.top(0) + 1.45, b, .14, .14)
        s.line("yellow", side * .75, s.top(0) + 1.45, side * 1.95, s.top(1.95) + .35, b, .14, .14)
    s.ball("brass", 0, b, s.top(0) + tall + .1, .26)


DESIGNS = {"bands": bands, "protractor": protractor, "brushes": brushes, "pencils": pencils, "squares": squares}


def draw(k, name):
    """All of the bridge but its near side."""
    s = Span(k, name)
    DESIGNS[name](s, s.b.half, False)


def draw_near(k, name, end):
    """Its near side: the west half for end -1, the east for 1. The foot of the half's middle is at the origin."""
    s = Span(k, name)
    x, y = s.spot(end * s.b.long / 2, -s.b.half)
    base, before = k.base, len(k.solids)
    k.base = (base[0] - x, base[1] - y, base[2])
    k.at(0, 0)
    DESIGNS[name](s, -s.b.half, True)
    made = k.solids[before:]
    along = lambda p: (((p["lo"] + p["hi"]) / 2 - k.o)[:2] @ (s.c, s.s))
    k.solids[before:] = [p for p in made if (along(p) >= 0) == (end > 0)]
    k.base = base
    k.at(0, 0)


def near_foot(name, end):
    """Where that half stands in the town."""
    b = plan.BRIDGES[name]
    return b.place(end * b.long / 2, -b.half)


# What of each bridge shows in the water before it: (how far along, how wide, colour).
REFLECTED = {
    "bands": ((-2.35, .4, "#8b7cac"), (2.35, .4, "#8b7cac"), (0, 4.2, "#2d717f"), (-1.2, .3, "#745f99"), (1, .3, "#745f99")),
    "protractor": ((-2.5, 1, "#ac98c4"), (2.5, 1, "#ac98c4"), (0, 3.6, "#8b7cac"), (-1.6, .4, "#ac98c4"), (1.6, .4, "#ac98c4")),
    "brushes": ((-1.25, 1.8, "#745f99"), (1.25, 1.8, "#745f99"), (0, .8, "#8b7cac"), (-2.4, .5, "#745f99")),
    "pencils": ((-1.5, .4, "#8b7cac"), (1.5, .4, "#8b7cac"), (-.6, .8, "#745f99"), (.5, .9, "#745f99"), (2.3, .5, "#2d717f"), (-2.4, .5, "#2d717f")),
    "squares": ((0, .6, "#745f99"), (-1.5, 1.6, "#745f99"), (1.5, 1.6, "#745f99"), (-2.8, .7, "#745f99"), (2.8, .7, "#745f99")),
}
