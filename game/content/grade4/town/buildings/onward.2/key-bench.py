"""The bench where a new key is cut."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x in (2.5, 3.7):
        k.box("darkwood", x, -1.85, 0, .26, .35, .65)
    k.box("red", 3.1, -1.95, .65, 1.6, .55, .26)
    k.disc("yellow", 2.65, -1.98, 1.25, .38, .1)
    k.disc("black", 2.65, -2.0, 1.25, .14, .04)
    k.box("yellow", 3.3, -1.97, 1.1, 1.05, .1, .24)
    k.box("yellow", 3.65, -1.97, .9, .26, .1, .22)
