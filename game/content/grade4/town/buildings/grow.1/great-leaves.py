"""The first great pair of leaves."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["great_leaves"](k, 0, 2.2)
