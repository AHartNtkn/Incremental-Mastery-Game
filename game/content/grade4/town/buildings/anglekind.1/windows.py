"""Two front windows with red stage curtains."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for x in (-1.34, 1.34):
        S["curtains"](k, x, .74)
