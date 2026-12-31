"""A baby kangaroo riding along, peeping over its mum's or dad's shoulder."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x, z = .95, B["ROO"] + 2.6
    k.at(0, .6)
    k.ball("bread", x, -.3, z, .58)
    for dx in (-.25, .25):
        k.leaning("bread", x + dx, z + .35, x + dx * 1.9, z + 1.2, -.35, .32, .2)
        k.leaning("pink", x + dx * 1.2, z + .55, x + dx * 1.7, z + 1.0, -.45, .14, .1)
    k.ball("white", x - .15, -.7, z - .2, .25)
    for dx in (-.3, .12):
        k.ball("black", x + dx, -.85, z + .08, .14)
    k.ball("black", x - .12, -.9, z - .24, .11)
