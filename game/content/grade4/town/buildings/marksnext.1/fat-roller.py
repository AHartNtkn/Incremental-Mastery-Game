"""The fat black roller that carries the paper along."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.rod("black", 0, 3.0, 5.1, .55, 5.6)
