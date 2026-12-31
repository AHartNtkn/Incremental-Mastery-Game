"""Fairground bulbs along both station platforms."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for side in (-1, 1):
        for i in range(6):
            x = side * B["STATION"] - 1.15 + i * .46
            k.ball("lamp", x, -.66, B["FOOT"] - .12, .17, no_shadow=True)
