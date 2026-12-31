"""A wooden dance stage with a red carpet and a row of footlights."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def boards():
        for side in (-1, 1):
            k.box("lightwood", side * 1.77, -1.45, 0, 2.3, 1.3, .14)
        k.box("lightwood", 0, -1.45, 0, 1.24, 1.3, .12)
    k.on_ground(boards)
    k.on_ground(lambda: k.box("red", 0, -1.46, 0, 1.2, 1.3, .16))
    for x in (-2.6, -1.56, -.52, .52, 1.56, 2.6):
        k.box("darkwood", x, -1.82, 0, .34, .2, .2)
        k.ball("lamp", x, -1.72, .34, .2, no_shadow=True)
