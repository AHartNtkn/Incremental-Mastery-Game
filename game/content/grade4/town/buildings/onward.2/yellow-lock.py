"""The right padlock grows big and yellow."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = 1 * B["LOCK"]
    B["padlock"](k, x, -.22, "yellow", 2.5, 4.0, 1.9, .75, 1.3, .29, "cream", 2.5, "#fff000")
    k.box("metal", x, -.32, 3.55, 2.5, .1, .22, colour=B["STEEL"])
    k.window(x, -.22, .55, 1.3, .85)
