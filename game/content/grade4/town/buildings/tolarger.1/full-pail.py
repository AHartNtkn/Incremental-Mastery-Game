"""A red pail full to the brim, on a spade handle."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["stand"](k, 1)
    S["little"](k, S["SIDE"], S["TOPSHELF"] + .22, "red", "blue")
