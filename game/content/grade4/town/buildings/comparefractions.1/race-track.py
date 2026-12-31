"""A running track along the front of the house."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    def track():
        k.box("terracotta", 0, -2.0, 0, 7.8, .46, .08, no_shadow=True)
        for i in range(10):
            k.box("white", -3.5 + i * .78, -1.84, .08, .4, .14, .02, no_shadow=True)

    k.on_ground(track)
