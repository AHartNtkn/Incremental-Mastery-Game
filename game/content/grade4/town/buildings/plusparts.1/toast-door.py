"""The door gets a porch shaped like a great slice of bread."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
H, D, W, SLOTS, RED, BLUE, CRUMB = (B[n] for n in ("H", "D", "W", "SLOTS", "RED", "BLUE", "CRUMB"))


def draw(k):
    B["slab"](k, "crust", 0, -.2, 0, 1.96, 2.3, 1.75, .56, .2)
    B["slab"](k, "cream", 0, -.27, 0, 1.66, 2.0, 1.72, .46, .1, colour=CRUMB)
    k.door(0, -.2, 0, mat="door", step=False)
