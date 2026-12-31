"""The empty fourth slot glows, hot and ready."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
H, D, W, SLOTS, RED, BLUE, CRUMB = (B[n] for n in ("H", "D", "W", "SLOTS", "RED", "BLUE", "CRUMB"))


def draw(k):
    for y in (.36, .76):
        k.box("orange", SLOTS[3], y, H + .07, .9, .16, .05, no_shadow=True, colour="#f4964c")
