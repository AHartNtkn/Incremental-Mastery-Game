"""The starting post, where both lanes begin, with its green light for go."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = -3.69
    for j in range(13):
        k.box("green" if j % 2 == 0 else "white", x, -.3, j * .45, .4, .3, .45, no_shadow=True)
    k.box("black", x, -.34, 5.85, .42, .3, 1.1, no_shadow=True)
    k.ball("lightleaf", x, -.5, 6.4, .3, colour="#a6e060", no_shadow=True)
