"""The first day: a narrow wooden shape tower, a block half posted in the rhombus slot."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    z = s["H"]
    k.box("lightwood", 0, 0, 0, 2.66, 2.6, z)
    # the handle it was carried here by
    for x in (-.6, .6):
        k.box("wood", x, 1.0, z, .3, .4, .7)
    k.box("wood", 0, 1.0, z + .7, 1.5, .4, .35)
    s["slot"](k, "square", 0, s["SQUARE"])
    s["slot"](k, "rhombus", 0, s["RHOMBUS"], rs=1.02, s=.82)
    s["prism"](k, "crust", s["shape"]("rhombus", 0, s["RHOMBUS"] + .25, .8), -.6, -.18)
    k.door(0, 0, 0)
    k.ball("wood", 0, -.25, 2.17, .28)
