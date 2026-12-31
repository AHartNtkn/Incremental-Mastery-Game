"""The trapezoid room, with its block half posted."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x = -s["WING"]
    k.box("blue", x, 0, 0, 2.4, 2.0, 3.9)
    s["rounded"](k, "red", x, 3.9, 2.4, .7, -.2, 2.0)
    k.box("cream", x, -.24, 3.9, 2.4, .08, .2)
    z = s["WING_Z"]
    s["slot"](k, "trapezoid", x, z, rim="yellow", rs=.9, s=.74)
    s["prism"](k, "green", s["shape"]("trapezoid", x, z + .2, .64), -.6, -.18)
    s["face"](k, x, -.6, z + .2)
