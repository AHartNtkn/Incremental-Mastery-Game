"""Rosie: the block in the top slot gets her paint and her face."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    z = s["RHOMBUS"]
    s["slot"](k, "rhombus", 0, z, rim="red", rs=1.02, s=.82, nearer=.003)
    s["prism"](k, "yellow", s["shape"]("rhombus", 0, z + .25, .8), -.605, -.18, colour="#ffff60")
    s["face"](k, 0, -.605, z + .25)
