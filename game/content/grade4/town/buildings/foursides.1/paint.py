"""The tower painted blue."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.box("blue", 0, -.02, 0, 2.1, .02, s["H"] - .35, no_shadow=True)
