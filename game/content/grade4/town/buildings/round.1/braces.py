"""Criss-cross braces between the supports, as a real coaster has."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    xs = (-2.5, -1.25, 0, 1.25, 2.5)
    for a, b in zip(xs, xs[1:]):
        for p, q in (((a, B["hilltop"](a) + .12), (b, B["rail"](b) - .2)), ((a, B["rail"](a) - .2), (b, B["hilltop"](b) + .12))):
            k.leaning("darkwood", p[0], p[1], q[0], q[1], -.06, .16, .06, no_shadow=True)
