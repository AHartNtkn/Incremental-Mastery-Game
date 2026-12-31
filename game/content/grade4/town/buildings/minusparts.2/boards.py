"""Scrubbed wooden boards all along the front."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.on_ground(lambda: k.box("lightwood", 0, -1.9, 0, 6.5, 1.4, .1))
    for i in range(1, 8):
        x = -B["W"] / 2 - .1 + i * (B["W"] + .2) / 8
        k.on_ground(lambda: k.box("wood", x, -1.9, .1, .1, 1.4, .02))
