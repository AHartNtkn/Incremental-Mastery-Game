"""Red shutters for both windows."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x in (-2.05, 2.05):
        for s in (-1, 1):
            a = x + s * .9
            k.box("red", a, -.14, .46, .38, .1, 1.28, no_shadow=True)
            for z in (.66, .98, 1.3):
                k.box("pink", a, -.18, z, .24, .05, .12, no_shadow=True)
