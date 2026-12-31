"""The eight lights light up, one under another, to the puck."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    s["cells"](k, s["GOLD"], -.02)
