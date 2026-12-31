"""Two more great pairs, each one equal step higher."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["great_leaves"](k, 1, 2.15)
    P["great_leaves"](k, 2, 1.85)
