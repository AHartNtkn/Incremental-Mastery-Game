"""The right side of the shop is built, with its window, shutters and cupcakes."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["room"](k, 1)
