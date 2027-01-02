"""A sandy path set with shells leads to the door."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    x = P["TOWER"]

    def path():
        k.box("card", x - .05, -1.95, 0, 1.9, 1.15, .06)
        for dx, dy, mat in ((-.65, -1.8, "pink"), (.55, -1.6, "white"), (-.5, -1.2, "white"), (.55, -1.05, "red"), (0, -1.5, "orange")):
            k.box(mat, x + dx, dy, .06, .4, .3, .06)
    k.on_ground(path)
