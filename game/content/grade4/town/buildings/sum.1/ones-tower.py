"""The ones tower grows: a green block with a round window, and a trampoline on top."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x, z = B["X"][2], B["B"] + .25
    k.box("greenblock", x, .05, z, 2.3, 1.8, 1.45)
    k.box("cream", x, .02, z + 1.4, 2.45, 1.9, .16)
    k.disc("cream", x, -.04, z + .72, .56, .1)
    k.disc("window", x, -.1, z + .72, .4, .1)
    B["trampoline"](k, x, z + 1.56)
    B["springs"](k, x, z + 1.56)
