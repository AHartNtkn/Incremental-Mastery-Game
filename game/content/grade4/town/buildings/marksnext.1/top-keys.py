"""The upper row of big round keys."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x in (-1.2, 0, 1.2):
        P["big_key"](k, x, 2.25, 3.3)
