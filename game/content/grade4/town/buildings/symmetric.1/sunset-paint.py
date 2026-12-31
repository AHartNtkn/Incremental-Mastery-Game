"""The upper wings painted orange, both at once."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W["paint"](k, "orange", W["UPPER"], 3.32, 8)
