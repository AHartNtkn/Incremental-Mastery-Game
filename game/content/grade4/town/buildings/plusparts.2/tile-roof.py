"""A midnight-blue roof of rounded tiles."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W, D, H = S["W"], S["D"], S["H"]
    k.box("navy", 0, .22, H + .28, W, D - .22, .08)
    for j in range(4):
        y = .7 + j * .7
        k.box("white", 0, y, H + .36, W, .12, .02, colour="#5b86c2", no_shadow=True)
