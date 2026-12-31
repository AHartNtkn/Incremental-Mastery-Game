"""The white rim all along the top of the hull."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["shape"](k, "white", [(-3.62, 2.25), (3.62, 2.25), (3.76, 2.75), (-3.76, 2.75)], -.12, .2)
