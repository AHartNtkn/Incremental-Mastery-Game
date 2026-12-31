"""Red shutters on both ground-floor windows."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for s in (-1, 1):
        for side in (-.69, .69):
            k.box("red", s * S["ROOMS"] + side, .55, .48, .3, .12, 1.3)
