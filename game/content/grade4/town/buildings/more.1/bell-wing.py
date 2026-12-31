"""The right wing, with the brass bell that dings."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["wing"](k, 1)
    k.cyl("metal", 3.5, 3.1, 5.6, .16, .4)
    k.cyl("brass", 3.5, 3.1, 5.95, .7, .22)
    k.cone("brass", 3.5, 3.1, 6.17, .62, .42, .45)
    k.ball("brass", 3.5, 3.1, 6.6, .42, .7)
    k.cyl("black", 3.5, 3.1, 6.85, .12, .22)
