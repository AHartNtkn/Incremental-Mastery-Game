"""A silver foil balcony under the wrapper's torn mouth, and a door out of the chocolate onto it."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
FOIL = B["FOIL"]


def draw(k):
    k.box("cream", 1.59, .36, 3.45, 1.1, .14, 1.75)                # the bathers' door
    k.box("red", 1.59, .3, 3.45, .8, .12, 1.55)
    k.box("metal", 1.38, -.6, 3.08, 2.24, .56, .2, **FOIL)             # the ledge
    k.box("red", 1.38, -.64, 3.68, 2.24, .1, .14)                      # and its rail
    for i in range(5):
        k.box("red", .32 + i * .53, -.62, 3.28, .12, .1, .42)
