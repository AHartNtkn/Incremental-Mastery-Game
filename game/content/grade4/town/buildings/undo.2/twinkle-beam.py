"""The plain wooden beam turns into the teal pin machine, with its row of lamps."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("teal", 0, 1.299, B["BEAM"], 2 * B["SEAM"], .501, .65)
    B["lamps"](k, (-1.8, -.9, 0, .9, 1.8))
