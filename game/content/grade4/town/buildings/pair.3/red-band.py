"""The outside band, down to 1 and 12."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["arch"](k, "apple", 4.65, 5.75)
