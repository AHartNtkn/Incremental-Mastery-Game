"""Wide red double doors with golden knobs."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("cream", 0, -.2, 0, 1.9, .06, 1.45)
    W["half_round"](k, "cream", 0, -.2, 1.45, .9, .06)
    k.box("red", 0, -.28, 0, 1.6, .08, 1.45)
    W["half_round"](k, "red", 0, -.28, 1.45, .75, .08)
    k.box("cream", 0, -.32, 0, .14, .04, 2.15)
    for x in (-.35, .35):
        k.ball("yellow", x, -.42, .9, .17)
