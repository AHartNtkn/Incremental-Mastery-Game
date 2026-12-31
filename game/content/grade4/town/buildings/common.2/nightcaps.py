"""Striped nightcaps for the six sleepers."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    z = P["BED"] + 1.45
    for x in P["SLEEPERS"]:
        k.cone("teal", x, .735, z, .37, .30, .16)
        k.cone("white", x, .735, z + .16, .30, .23, .16)
        k.cone("teal", x, .735, z + .32, .23, .13, .23)
        k.cone("white", x, .735, z + .55, .13, 0, .28)
