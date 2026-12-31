"""A plank boardwalk along the whole front, with a red carpet up to the door."""
import runpy
from pathlib import Path

T = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def floor():
        k.box("lightwood", 0, -1.3, 0, 8.3, 1.2, .1)
        k.box("red", 0, -1.3, 0, 1.6, 1.25, .14)
    k.on_ground(floor)
