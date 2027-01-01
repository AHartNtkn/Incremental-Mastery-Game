"""A scalloped green and white trim right along the eaves."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for i in range(20):
        x = -3.705 + i * .39
        k.box("purple" if i % 2 else "white", x, -.2, 3.0 if i % 2 else 2.93, .39, .1, .3 if i % 2 else .37)
