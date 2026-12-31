"""Two big lanterns, one each side of the door."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    f = B["FRONT"]
    for x in (-1.26, 1.26):
        k.box("red", x, f - .24, 1.75, .38, .24, .22)
        k.box("lamp", x, f - .22, .95, .32, .2, .8)
        k.box("red", x, f - .24, .75, .38, .24, .2)
