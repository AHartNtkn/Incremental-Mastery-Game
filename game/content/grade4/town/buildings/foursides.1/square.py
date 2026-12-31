"""Sam: a square block with a face, going into the square slot."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    z = s["SQUARE"]
    s["slot"](k, "square", 0, z, rim="yellow", nearer=.003)
    s["prism"](k, "red", s["shape"]("square", 0, z + .15, .76), -.5, -.18)
    s["face"](k, 0, -.5, z + .15)
