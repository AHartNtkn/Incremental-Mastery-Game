"""A stepping-stone path to the door."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.on_ground(lambda: k.box("tape", S["DOOR"], -1.95, 0, 1.5, 1.85, .08))
    for i, dx in enumerate((-.22, .22, -.22)):
        k.on_ground(lambda: k.box("metal", S["DOOR"] + dx, -1.82 + i * .6, .08, .6, .42, .05))
