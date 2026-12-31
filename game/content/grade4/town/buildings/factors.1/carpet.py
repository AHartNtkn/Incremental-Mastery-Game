"""A red carpet up to the door."""
import runpy
from pathlib import Path

m = runpy.run_path(str(Path(__file__).with_name("parts.py")))
P = m["P"]


def draw(k):
    def roll():
        k.box("brass", 0, -1.95, 0, 1.4, 1.75, .15)
        k.box("red", 0, -1.95, 0, 1.05, 1.75, .18)
    k.on_ground(roll)
