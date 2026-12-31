"""The plain canvas over the door becomes a red and white striped awning."""
import runpy
from pathlib import Path

T = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    T["repaint"](k, "awning-card", "red")
    T["repaint"](k, "awning-tape", "white")
