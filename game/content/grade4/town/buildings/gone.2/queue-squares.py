"""A pavement of twelve big squares to queue on, three of one colour and then three of the next."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    def squares():
        k.box("cream", 0, -1.95, 0, 7.3, 1.05, .08)
        for i in range(12):
            k.box(("yellow", "pink")[i // 3 % 2], -3.3 + .6 * i, -1.95, 0, .5, 1.05, .1)
    k.on_ground(squares)
