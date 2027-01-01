"""A giant sheet with giant digits and a giant hop from the done one to the next."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["paper"](k, 3.5, 5.0, 5.38, 8.0, 3, 1.55, 5.75, 1.4, 2.2)

    def red(x, z, w, h):
        k.box("red", x, 3.45, z, w, .1, h, colour=P["FACE"], no_shadow=True)
    red(-1.4, 8.0, .4, 1.3)
    red(-.7, 9.0, 1.8, .4)
    red(.02, 8.85, .4, .45)
    for i, w in enumerate((1.3, 1.0, .7, .4)):
        red(.02, 8.7 - i * .17, w, .18)
