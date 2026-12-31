"""Both claws glazed shiny red, and the piece on the hoist with them."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["crab"](k, S["CLAWS"], "#f4705c", "#9e3443", -.08)
