"""Red shutters beside both windows."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x in P["WINDOWS"]:
        for s in (-1, 1):
            k.box("red", x + s * .9, -.2, .8, .3, .08, 1.15)
