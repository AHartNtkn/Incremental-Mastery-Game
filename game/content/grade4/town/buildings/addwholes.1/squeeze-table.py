"""The table where oranges are squeezed: two tall glasses of juice and a cut orange."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.cyl("darkwood", 4.05, -1.4, 0, .18, .45)
    k.cyl("white", 4.05, -1.4, .45, .6, .16)
    for x in (3.8, 4.35):
        k.cyl("orange", x, -1.45, .61, .2, .5, colour=B["RIND"])
        k.cyl("glass", x, -1.45, 1.11, .22, .1)
    k.disc("orange", 4.08, -1.9, .66, .3, .1, colour=B["RIND"])
    k.disc("orange", 4.08, -1.95, .66, .2, .05, colour=B["FLESH"])
