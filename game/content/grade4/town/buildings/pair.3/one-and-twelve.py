"""One and twelve: the outside band, with a room at each foot."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    Z0 = B["Z0"]
    for side, n in ((-1, 1), (1, 12)):
        k.box("navy", side * 5.2, 0, 0, 1.6, 1.2, Z0 - .2)
        k.box("cream", side * 5.2, -.1, Z0 - .2, 1.6, .4, .2)
        k.box("cream", side * 5.2, .3, Z0 - .2, 1.6, .9, .2)
        B["tile"](k, "apple", side * 5.2, n)
    B["arch"](k, "apple", 5.2)
