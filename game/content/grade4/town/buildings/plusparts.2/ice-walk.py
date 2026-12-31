"""A slippery path of ice tiles up to the door."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def lay():
        for i in range(4):
            for j in range(2):
                k.box("white", -1.02 + i * .68, -1.95 + j * .85, .14, .63, .79, .03, colour=S["PALE"] if (i + j) % 2 else "#7bb4e0")
    k.on_ground(lay)
