"""A grand round-headed red front door with a golden knob and a doorstep."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    x = P["MOUND"] - 2
    pic = P["door"](x, -10, 14, 17, "#faf3e0", "#c34a48", "#9e3443")
    for at in ((x + 2, -3), (x + 3, -3), (x + 2, -2), (x + 3, -2)):
        pic[at] = "#f9cc69"
    for px in range(x - 8, x + 8):
        pic[px, -10] = "#e9dabc"
    P["sprite"](k, pic, P["MOUND_Y"] - .06)
