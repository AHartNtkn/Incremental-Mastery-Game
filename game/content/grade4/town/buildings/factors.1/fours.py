"""The same twelve as three rows of four."""
import runpy
from pathlib import Path

m = runpy.run_path(str(Path(__file__).with_name("parts.py")))
P = m["P"]


def draw(k):
    m["diamonds"](k, 2)
