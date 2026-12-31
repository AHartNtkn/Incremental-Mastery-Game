"""Lamps all round the wheel, set into its rim."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for i in range(24):
        x, z = W["at"](15 * i)
        k.ball("lamp" if i % 2 else "pink", x, W["Y"] + .05, z, .19)
