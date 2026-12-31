"""Splash Floor: the painted paper runs out across the ground, with a print of each fish, the same on both sides of the fold."""
import math
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def flat(mat, side, pts, top):
        """A shape lying on the ground, its corners (x, y) on the right half; `side` mirrors it."""
        pts = [(side * x, y) for x, y in pts]
        if sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])) < 0:
            pts = pts[::-1]
        planes = [((0, 0, -1), 0), ((0, 0, 1), top)]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            length = math.hypot(x1 - x0, y1 - y0)
            a, b = (y1 - y0) / length, -(x1 - x0) / length
            planes.append(((a, b, 0), a * x0 + b * y0))
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        k.poly(mat, planes, (min(xs), min(ys), 0), (max(xs), max(ys), top))

    def lay():
        for side in (-1, 1):
            flat("mat", side, [(0, -1.55), (2.95, -1.98), (2.95, .8), (0, 2.2)], .05)
            flat("teal", side, [(0, -1.3), (2.7, -1.7), (2.7, .65), (0, 1.9)], .08)
            fish = [(.55 + .5 * (1 - math.cos(2 * math.pi * i / 16)), -.55 + .5 * math.sin(2 * math.pi * i / 16)) for i in range(16)]
            flat("pink", side, fish, .1)
            flat("pink", side, [(1.35, -.55), (2.3, -.05), (2.3, -1.05)], .1)
            flat("black", side, [(.8, -.48), (1.0, -.48), (1.0, -.28), (.8, -.28)], .12)
        k.box("white", 0, -1.55, 0, .14, 3.6, .11)
    k.on_ground(lay)
