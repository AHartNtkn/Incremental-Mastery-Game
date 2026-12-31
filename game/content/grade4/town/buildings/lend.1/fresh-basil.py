"""Basil leaves on every quarter."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["topping"](k, "leaf", .65, 11, .12, .32)
    P["topping"](k, "leaf", .65, 79, .12, .32)
