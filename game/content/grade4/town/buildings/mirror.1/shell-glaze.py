"""The shell, legs and eye stalks glazed shiny red."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["crab"](k, S["SHELL"], "#f4705c", "#9e3443", -.08)
