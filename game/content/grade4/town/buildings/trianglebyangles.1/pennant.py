"""The flag at the masthead: three sharp corners, its widest one patched."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["sail"](k, [(.19, 11.0), (.19, 9.4), (1.32, 10.2)], 1, 1.05, -.7)
