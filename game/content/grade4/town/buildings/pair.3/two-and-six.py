"""Two and six: the second band, with a room at each foot."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    Z0 = B["Z0"]
    for side, n in ((-1, 2), (1, 6)):
        k.box("navy", side * 3.5, 0, 0, 1.7, 1.2, Z0 - .2)
        k.box("cream", side * 3.5, -.1, Z0 - .2, 1.7, .4, .2)
        k.box("cream", side * 3.5, .3, Z0 - .2, 1.7, .9, .2)
        B["tile"](k, "lamp", side * 3.5, n)
    B["arch"](k, "lamp", 3.5)
