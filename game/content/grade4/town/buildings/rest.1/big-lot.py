"""The lift now brings down a whopper: a crate as wide as the rack, heaped with balls."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("card", 0, -.2, 4.65, 3.1, 1.0, 1.25)
    for x in (-1.05, 1.05):
        k.box("darkwood", x, -.24, 4.65, .2, .08, 1.25)
    k.box("cream", 0, -.24, 4.95, 1.1, .08, .6)
    for y, z, n in ((0, 6.05, 5), (.4, 6.08, 4)):
        for i in range(n):
            k.ball("red", (i - (n - 1) / 2) * .58, y, z, .32)
