"""The right tin of paint, as tall as the house and brimming over."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    H["tin"](k, 1)
