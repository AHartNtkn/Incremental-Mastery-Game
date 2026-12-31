"""Somebody is home: the three little triangle doorways in the tents light up."""
import runpy
from pathlib import Path

T = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    T["repaint"](k, "flap", "lamp", colour="#ffd45e")
