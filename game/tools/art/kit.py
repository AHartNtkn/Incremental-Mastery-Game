"""What every building maker draws with: scene.py's solids, and the parts the whole town shares, so that a door or a lamp is
the same door or lamp everywhere. Lengths are units of ten pixels; a door is 1.2 wide and 1.8 tall.
"""
import math
import random

import numpy as np

from scene import Scene


class Kit(Scene):
    def __init__(self, seed="town"):
        super().__init__()
        self.random = random.Random(seed)

    def on_ground(self, draw):
        """What draw() adds lies flat on the ground: a building's lies under everything that stands, an upgrade's stays the upgrade's."""
        self.tag, tag = "ground" if self.tag == "building" else self.tag, self.tag
        draw()
        self.tag = tag

    # Parts of a building. y is the wall's front.
    def door(self, x=0, y=0, z=0, w=1.2, h=1.8, mat="door", step=True):
        self.box("cream", x, y - .08, z, w + .4, .12, h + .2)
        self.box(mat, x, y - .16, z, w, .12, h)
        if step and z == 0:
            self.on_ground(lambda: self.box("tape", x, y - .85, 0, w + .5, .72, .14))

    def window(self, x, y, z, w=.9, h=1.1):
        self.box("cream", x, y - .06, z - .14, w + .3, .1, h + .28)
        self.box("window", x, y - .12, z, w, .1, h)

    def windows(self, xs, y, z, w=.9, h=1.1):
        for x in xs:
            self.window(x, y, z, w, h)

    def awning(self, x, y, z, w, a="red", b="white", d=1):
        """A striped cloth awning, its top at z, reaching d toward us."""
        n = max(3, int(w / .6))
        k = w / n
        for i in range(n):
            left = x - w / 2 + i * k
            self.poly(b if i % 2 else a, [((0, -.6, .8), -.6 * (y - d) + .8 * (z - .75 * d)), ((0, 1, 0), y), ((0, 0, -1), .95 * d - z), ((-1, 0, 0), -left), ((1, 0, 0), left + k)],
                      (left, y - d, z - .95 * d), (left + k, y, z))

    def flag(self, x, y, z, mat="red", h=1.3):
        self.box("black", x, y, z, .12, .12, h)
        self.box(mat, x + .5, y, z + h - .6, .9, .08, .55)

    def sign(self, text, x, y, z, w, h, mat="white", ink="black", letter=None):
        """A board with writing on it as large as fits, or `letter` pixels to a dot. Writing people should read from the street needs 2."""
        self.box("darkwood", x, y - .1, z, w + .24, .12, h + .28)
        self.box(mat, x, y - .16, z + .14, w, .12, h, text=text, ink=ink, letter=letter)

    def block(self, mat, x, y, z, w, d, h):
        """A sound square block standing on another, joined to it by a cream line."""
        self.box(mat, x, y, z, w, d, h)
        self.box("cream", x, y - .04, z, w + .04, d + .08, .12)

    # Things that stand about.
    def tree(self, x, y, z=0, kind="round", size=1):
        s = size
        self.cyl("wood", x, y, z, .2 * s, 1.3 * s)
        if kind == "round":
            self.ball("leaf", x, y, z + 2.2 * s, 1.25 * s)
            self.ball("lightleaf", x - .5 * s, y - .45 * s, z + 2.75 * s, .75 * s)
        elif kind == "fir":
            for i, (r, h) in enumerate(((1.35, 1.7), (1.05, 1.5), (.7, 1.3))):
                self.cone("pine", x, y, z + (.9 + i * .95) * s, r * s, .02, h * s)
        else:
            self.ball("lightleaf", x, y, z + 2.1 * s, 1.05 * s, 1.3)
            self.ball("leaf", x + .5 * s, y + .1, z + 1.7 * s, .7 * s)

    def bush(self, x, y, z=0, r=.6, mat="leaf"):
        self.ball(mat, x, y, z + r * .6, r)

    def flowers(self, x, y, z=0, mats=("pink", "yellow", "red"), w=1.6):
        """A row of flowers in their leaves."""
        n = max(2, round(w / .55))
        for i in range(n):
            a = x - w / 2 + (i + .5) * w / n
            self.ball("lightleaf" if i % 2 else "leaf", a, y, z + .2, .32)
            self.ball(mats[i % len(mats)], a, y - .12, z + .55 + .12 * (i % 2), .19)

    def lamp(self, x, y, z=0):
        self.cyl("black", x, y, z, .28, .2)
        self.cyl("yellow", x, y, z, .13, 2.6)
        self.cyl("pink", x, y, z + 2.5, .17, .2)
        self.ball("lamp", x, y, z + 3, .38)

    def bench(self, x, y, z=0):
        self.box("lightwood", x, y, z + .35, 1.7, .55, .14)
        self.box("lightwood", x, y + .5, z + .55, 1.7, .12, .5)
        for side in (-.6, .6):
            self.box("black", x + side, y + .1, z, .16, .4, .4)

    def fence(self, x0, x1, y, z=0, mat="lightwood"):
        n = round((x1 - x0) / .55)
        self.box(mat, (x0 + x1) / 2, y + .05, z + .45, x1 - x0, .08, .14)
        for i in range(n + 1):
            self.box(mat, x0 + i * (x1 - x0) / n, y, z, .24, .1, .95)

    def book(self, x, y, z, mat, w=2.4, d=1.6, thick=.45, angle=0.0):
        """Lying flat, its spine toward us."""
        self.turned("cream", x, y, z + .06, w - .1, d - .2, thick - .12, angle)
        self.turned(mat, x, y, z, w, d, .07, angle)
        self.turned(mat, x, y, z + thick - .07, w, d, .07, angle)
        self.turned(mat, x + (d / 2 - .05) * math.sin(angle), y - (d / 2 - .05) * math.cos(angle), z, w, .1, thick, angle)

    def books(self, x, y, z=0, n=3):
        for i in range(n):
            self.book(x, y, z + i * .45, self.random.choice(("red", "blue", "green", "purple", "orange", "teal")), 2.5 - .22 * i, angle=self.random.uniform(-.12, .12))

    def pencil(self, x, y, z, h, mat="yellow", r=.4):
        """Standing, point up."""
        self.cyl(mat, x, y, z, r, h - r * 2.6)
        self.cone("bread", x, y, z + h - r * 2.6, r, r * .3, r * 2)
        self.cone("black", x, y, z + h - r * .6, r * .3, 0, r * .6)

    def pencil_lying(self, x, y, z, length, mat="yellow", r=.3):
        """Lying left to right, point to the right."""
        self.rod("pink", x - length / 2 + r, y, z + r, r, 2 * r)
        self.rod("metal", x - length / 2 + 2.5 * r, y, z + r, r * 1.05, r)
        self.rod(mat, x + r * .2, y, z + r, r, length - 6.4 * r)
        for i in range(4):   # the sharpened end, in steps
            self.rod("bread" if i < 3 else "black", x + length / 2 - 3 * r + i * r * .75, y, z + r, r * (1 - .27 * i), r * .76)

    def rope(self, x0, z0, x1, z1, y, mat="black", sag=0.0, r=.07):
        """A line between two points, hanging `sag` in its middle."""
        n = max(3, int(math.hypot(x1 - x0, z1 - z0) / .12))
        for t in np.linspace(0, 1, n):
            self.ball(mat, x0 + (x1 - x0) * t, y, z0 + (z1 - z0) * t - 4 * sag * t * (1 - t), r)
