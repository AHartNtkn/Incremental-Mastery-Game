"""A roof of teal tiles under the canvas."""
import runpy
from pathlib import Path



H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.at(0, -H["FWD"])
    k.box("teal", 0, -.14, 2.55, 6.22, 2.48, .4)
