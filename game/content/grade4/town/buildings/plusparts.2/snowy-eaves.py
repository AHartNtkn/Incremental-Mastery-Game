"""Snow along the whole edge of the roof, with icicles."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W, H = S["W"], S["H"]
    k.box("white", 0, -.2, H - .02, W + .1, .4, .34, colour=S["SNOW"])
    for i in range(10):
        x = -W / 2 + .3 + i * (W - .6) / 9
        k.disc("white", x, -.21, H + .02, .2 if i % 2 else .28, .14, colour=S["SNOW"], no_shadow=True)
