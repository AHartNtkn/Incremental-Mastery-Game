"""Its number, large on the label: twelve to a box."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("teal", 0, -.11, 2.15, 2.74, .12, 1.68)
    k.box("white", 0, -.17, 2.29, 2.5, .12, 1.4, text="12", ink="navy", letter=2)
