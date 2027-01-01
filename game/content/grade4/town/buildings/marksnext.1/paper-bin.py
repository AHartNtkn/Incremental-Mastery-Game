"""The bin for spoiled sheets, with the ones that missed."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.cyl("teal", 3.4, -1.48, 0, .45, .85)
    k.cyl("black", 3.4, -1.48, .85, .5, .1)
    for x, y, z in ((3.25, -1.48, 1.05), (3.6, -1.5, 1.1), (2.65, -1.7, .28), (4.25, -1.65, .28)):
        k.ball("white", x, y, z, .28)
