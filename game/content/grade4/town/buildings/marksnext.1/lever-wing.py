"""The left wing, with the big carriage return lever."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["wing"](k, -1)
    k.leaning("metal", -3.6, 5.3, -4.5, 7.4, 2.9, .28, .2)
    k.ball("black", -4.55, 3.0, 7.55, .4)
