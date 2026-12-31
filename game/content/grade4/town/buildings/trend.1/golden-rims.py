"""A golden band painted round every pot's rim."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x, z in W["pots"]():
        W["rim"](k, x, z, "#f9cc69", lift=.03)
        k.box("yellow", x, W["FRONT"] + .02, z + .42, .85, .03, .12, colour="#ffeea2", no_shadow=True)
