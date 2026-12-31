"""A candy-stripe awning over the ticket hut's door."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.awning(0, W["HUT"] - .06, 2.95, 2.9, "red", "white", d=.66)
