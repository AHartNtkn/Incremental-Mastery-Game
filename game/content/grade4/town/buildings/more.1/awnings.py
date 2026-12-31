"""Sunny striped awnings over the two front windows."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x in (-1.9, 1.9):
        k.awning(x * 1.01, 0, 2.3, 1.4, "yellow", "white", .45)
