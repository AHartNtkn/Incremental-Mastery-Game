"""A cream stage edge with a row of footlights."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["ledge"](k, "cream", .02)
    for i in range(9):
        k.ball("lamp", -3.6 + i * .9, -.22, 2.82, .18, no_shadow=True)
