"""Big red shutters and a red hood for both windows."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x in P["WINDOWS"]:
        k.box("red", x, -.18, 1.82, 2.34, .2, .12)
        for a in (-1.03, 1.03):
            k.box("red", x + a, -.16, .7, .36, .1, 1.12)
            for z in (.85, 1.5):
                k.box("white", x + a, -.18, z, .36, .04, .14)
