"""A flower box under each window."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x in P["WINDOWS"]:
        k.box("wood", x, -.4, .28, 1.3, .3, .3)
        k.flowers(x, -.35, .3, ("yellow", "pink"), 1.2)
