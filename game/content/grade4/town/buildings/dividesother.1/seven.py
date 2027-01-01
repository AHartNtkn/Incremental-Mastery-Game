"""The great wing, with the biggest target of all and its seven dots."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    left, right = B["SPLIT"], B["RIGHT"]
    middle, wide = (left + right) / 2, right - left
    k.box("blue", middle, 0, 0, wide, 1.5, 2.4)
    k.box("cream", middle, -.15, 2.35, wide, 1.8, .85)
    k.box("grass", middle - .03, -.02, 3.2, wide - .04, 1.55, .08)
    k.window(2.5, 0, .65, 1.4, 1.1)
    B["dots"](k, 7, -.21)
    B["post"](k, 7)
    x, r, foot = B["TARGETS"][7]
    k.disc("red", x, B["Y"], foot + r, r, .4)
    B["rings"](k, 7)
    k.pencil(3.67, -.45, 0, 4.3, "yellow", .32)
