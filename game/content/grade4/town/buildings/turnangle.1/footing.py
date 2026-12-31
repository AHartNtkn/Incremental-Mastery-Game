"""A footing of red bricks along the front, either side of the door."""
import runpy
from pathlib import Path



H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.at(0, -H["FWD"])
    for s in (-1, 1):
        k.box("redblock", s * 2.11, -.1, 0, 2.0, .14, .4)
