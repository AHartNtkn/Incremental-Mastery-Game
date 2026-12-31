"""A little orange pennant on top of the hoist."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x, z = B["POST"], B["HOOK"] + .2
    k.box("black", x, 1.0, z, .12, .12, 1.5)
    for i, w in enumerate((1.2, .85, .45)):
        k.box("orange", x - w / 2, 1.0, z + 1.25 - i * .25, w, .1, .25, colour=B["RIND"])
