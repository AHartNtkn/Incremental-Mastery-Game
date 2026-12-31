"""A scalloped yellow and white frill under each side roof."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x in (B["X"][0], B["X"][2]):
        k.box("yellow", x, -.16, B["B"] + .03, 2.3, .08, .24, no_shadow=True)
        for i in range(5):
            k.disc("white" if i % 2 else "yellow", x - .9 + .45 * i, -.22, B["B"] + .02, .26, .1, no_shadow=True)
