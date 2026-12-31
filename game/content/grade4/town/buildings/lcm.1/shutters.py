"""Red shutters at both windows."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for side in (-1, 1):
        for edge in (-1, 1):
            k.box("red", side * 2.5 + edge * .95, -.14, .55, .42, .12, 1.15)
            k.box("cream", side * 2.5 + edge * .95, -.17, 1.05, .18, .08, .18)
