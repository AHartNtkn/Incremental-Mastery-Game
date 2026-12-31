"""A cherry-red front door."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("red", 0, -.19, 0, 1.2, .08, 1.7)
    k.box("yellow", .35, -.22, .75, .18, .06, .2)
