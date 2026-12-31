"""The protractor painted tangerine, the stretch between the arms bright yellow."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W["rim"](k, -.09, "#ffaa00", "#ffe000")
