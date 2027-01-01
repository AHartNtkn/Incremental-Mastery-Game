"""The long cream space bar."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("cream", 0, .3, 2.5, 4.4, .45, .3)
