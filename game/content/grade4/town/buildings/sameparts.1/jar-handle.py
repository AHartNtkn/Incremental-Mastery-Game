"""The blender jar's big handle."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("smoothie.py")))


def draw(k):
    foot = S["FOOT"]
    for z in (foot + 1.1, foot + 3.5):
        k.box("black", 1.75, .4, z, 1.0, .35, .55, no_shadow=True)
    k.box("black", 2.05, .35, foot + 1.1, .48, .35, 2.95, no_shadow=True)
