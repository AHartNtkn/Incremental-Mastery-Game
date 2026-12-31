"""Yellow dabs on all four wings, each with its partner across the fold."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for dot in W["DOT_SHAPES"]:
        W["fill"](k, "yellow", dot)
