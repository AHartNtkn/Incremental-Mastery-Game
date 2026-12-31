"""A red and cream awning over the door."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.awning(0, -.12, 2.8, 2.3, "red", "cream", d=.4)
    for s in k.solids[-8:]:
        s["no_shadow"] = True
