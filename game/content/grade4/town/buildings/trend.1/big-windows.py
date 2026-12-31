"""Two big arched windows with red shutters' worth of trim."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x in (-2.0, 2.0):
        k.box("red", x, -.2, .4, 1.6, .08, 1.05)
        W["half_round"](k, "red", x, -.2, 1.45, .8, .08)
        k.box("window", x, -.28, .55, 1.2, .08, .9)
        W["half_round"](k, "window", x, -.28, 1.45, .6, .08)
        k.box("cream", x, -.34, .55, .14, .05, 1.45)
        k.box("cream", x, -.34, 1.35, 1.2, .05, .14)
