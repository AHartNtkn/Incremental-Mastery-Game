"""The set square, turned to sea-blue glass."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["set_square"](k, "yellow", .18, "navy", colour="#a8f0e4")
