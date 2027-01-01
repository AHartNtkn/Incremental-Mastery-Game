"""The lower row of big round keys."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x in (-1.8, -.6, .6, 1.8):
        P["big_key"](k, x, 1.25, 2.6)
