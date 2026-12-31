"""The great white portico, round everything, with the one number left at its heart."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["court"](k, "chalk", .2, 2.9, "chalk", 6.5, 2.7, .34)
    k.box("board", 0, -.45, 7.05, 1.5, .1, 1.45, text="=7", ink="chalk", letter=2)
