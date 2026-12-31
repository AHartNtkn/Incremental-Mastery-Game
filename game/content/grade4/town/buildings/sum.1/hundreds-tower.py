"""The hundreds tower grows: a tall yellow block, a red one on it, and a trampoline on top."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x, z = B["X"][0], B["B"] + .25
    k.box("yellowblock", x, .05, z, 2.3, 1.8, 1.3)
    k.box("redblock", x, .15, z + 1.3, 2.0, 1.7, .9)
    k.box("cream", x, .07, z + 1.25, 2.3, 1.8, .14)
    k.box("cream", x, .07, z + 2.15, 2.1, 1.85, .16)
    k.window(x, .05, z + .3, 1.0, .75)
    B["trampoline"](k, x, z + 2.3)
    B["springs"](k, x, z + 2.3)
