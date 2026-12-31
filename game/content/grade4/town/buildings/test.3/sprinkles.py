"""Sprinkles all over the nine scoops."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    mats = ("yellow", "blue", "green", "red", "white")
    i = 0
    for x, _, _ in P["CONES"]:
        for n, (a, y, z, r) in enumerate(P["scoops"](x)):
            for dx, dz in ((-.45, .2), (.45, -.14), (.46, .1), (-.2, -.1))[4 * (n == 2):]:   # the cherry has the top one
                k.box(mats[i % 5], a + dx * r, y - r * .9, z + dz * r, .24, .08, .18, no_shadow=True)
                i += 1
