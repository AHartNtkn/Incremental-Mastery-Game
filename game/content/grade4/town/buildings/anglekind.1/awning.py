"""A stripy awning over the door."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.awning(0, -.1, 2.62, 1.6, "red", "cream", d=.45)
