"""A chequered floor before the door."""
from pathlib import Path
import runpy

doll = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    def floor():
        for i in range(5):
            for j in range(3):
                k.box("white" if (i + j) % 2 else "teal", -1.16 + i * .58, -1.9 + j * .6, 0, .58, .6, .15)
    k.on_ground(floor)
