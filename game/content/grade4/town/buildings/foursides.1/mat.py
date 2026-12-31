"""A red welcome mat before the door."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.on_ground(lambda: k.box("red", 0, -1.0, 0, 1.7, .8, .18))
    k.on_ground(lambda: k.box("cream", 0, -.85, .18, 1.3, .5, .02))
