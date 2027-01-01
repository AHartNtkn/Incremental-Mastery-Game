"""The plain entrance is tiled sea blue, with a ship's porthole."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    x = P["TOWER"]
    k.box("blue", x, .15, 3.2, 2.02, .05, 1.7)
    k.disc("white", x, .08, 4.1, .72, .1)
    k.disc("window", x, .02, 4.1, .5, .08)
    k.box("white", x, -.02, 3.62, .12, .04, .96)
    k.box("white", x, -.02, 4.03, 1.0, .04, .15)
