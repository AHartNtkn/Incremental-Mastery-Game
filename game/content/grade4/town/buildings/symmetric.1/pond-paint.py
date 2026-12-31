"""The lower wings painted teal, both at once."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W["paint"](k, "teal", W["LOWER"], .5, 3.3)
