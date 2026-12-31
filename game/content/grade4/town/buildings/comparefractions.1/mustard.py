"""A squiggle of mustard along each dog."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for y, z, parts, n in B["LANES"]:
        a, b = B["X0"] + .6, B["nose_of"](parts, n) - 2.05
        zc = z + 1.0 + .95
        count = int((b - a) / .22) + 1
        for i in range(count):
            k.ball("yellow", a + i * (b - a) / max(1, count - 1), y + .25 - .44, zc + .2 + .18 * (i % 2), .17, no_shadow=True)
