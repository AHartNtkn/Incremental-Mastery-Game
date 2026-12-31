"""A step-on scale for weighing yourself."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("red", 3.85, -1.9, 0, 2.0, 1.0, .3)
    k.box("yellow", 3.95, -1.8, .3, 1.5, .8, .08)
    k.box("red", 3.05, -1.8, .3, .25, .2, .8)
    k.disc("brass", 3.15, -1.9, 1.15, .6, .15)
    k.disc("white", 3.15, -1.95, 1.15, .42, .06)
    k.box("black", 3.15, -1.98, 1.12, .14, .02, .42, no_shadow=True)
