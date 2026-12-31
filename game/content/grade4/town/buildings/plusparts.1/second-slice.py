"""A second strawberry slice pops up: two strawberry quarters and one blueberry."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
H, D, W, SLOTS, RED, BLUE, CRUMB = (B[n] for n in ("H", "D", "W", "SLOTS", "RED", "BLUE", "CRUMB"))


def draw(k):
    B["toast"](k, 1, RED)
