"""A striped awning over each window."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x in (-2.35, 2.35):
        k.awning(x, 0, 3.35, 1.7, "teal", "white", d=.45)
