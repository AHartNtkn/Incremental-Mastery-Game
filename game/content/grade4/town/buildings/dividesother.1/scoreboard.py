"""A cream scoreboard: two dots, three dots, five dots, each under its target."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("cream", -1.05, -.21, 2.45, 4.5, .06, .7)
    for n in (2, 3, 5):
        B["dots"](k, n, -.27)
