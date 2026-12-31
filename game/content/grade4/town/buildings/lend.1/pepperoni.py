"""Pepperoni on every quarter."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["topping"](k, "red", .55, 45, .24, .28)
