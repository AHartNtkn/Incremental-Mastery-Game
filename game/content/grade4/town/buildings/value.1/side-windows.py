"""A window in each side room's ground floor."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for s in (-1, 1):
        S["window"](k, s * S["ROOMS"], .7, .6, .9, 1.05)
