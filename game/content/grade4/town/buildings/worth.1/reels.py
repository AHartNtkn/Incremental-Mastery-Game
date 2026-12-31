"""Two great film reels on top of the screen."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))

def reel(k, x, z, r):
    k.disc("metal", x, .7, z, r, .45)
    k.disc("yellow", x, .66, z, r * .2, .05)
    for dx, dz in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        k.disc("navy", x + dx * r * .58, .64, z + dz * r * .58, r * .2, .05)


def draw(k):
    for s in (-1, 1):
        reel(k, s * .68, B["TOP"] + .64, .63)
