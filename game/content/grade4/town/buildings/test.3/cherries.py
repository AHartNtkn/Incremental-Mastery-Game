"""A fat cherry on top of each of the three cones."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x, _, _ in P["CONES"]:
        a, y, z, r = list(P["scoops"](x))[-1]
        k.ball("red", a, y - r * .75, z + r * .15, .27)
        k.leaning("leaf", a, z + r * .2, a + .28, z + r * .2 + .2, y - r * .75, .14, .1)
