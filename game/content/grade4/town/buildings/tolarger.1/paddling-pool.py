"""A paddling pool by the door, with a ball in it."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def lay():
        k.box("cream", 2.65, -1.9, 0, 2.6, 1.55, .2)
        k.box("water", 2.65, -1.75, .02, 2.25, 1.22, .22)
    k.on_ground(lay)
    k.ball("yellow", 3.1, -1.2, .55, .38)
    k.ball("red", 3.02, -1.45, .65, .2)
