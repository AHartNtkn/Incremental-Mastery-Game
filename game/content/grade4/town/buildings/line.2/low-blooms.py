"""The same three flowers below, each one place along."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for p in S["LOWER"]:
        S["bloom"](k, *p)
