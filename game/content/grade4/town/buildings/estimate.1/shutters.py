"""Purple shutters and little red drapes at the windows."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["shutters"](k, "purple", .02)
    for x in (-2.6, 2.6):
        for side in (-.36, .36):
            k.box("red", x + side, -.14, .65, .3, .02, 1.2, no_shadow=True)
        k.box("red", x, -.14, 1.6, 1.0, .02, .25, no_shadow=True)
