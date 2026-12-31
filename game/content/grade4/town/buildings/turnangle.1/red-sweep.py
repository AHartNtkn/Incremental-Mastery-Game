"""The thin red line made into a great band of paint, in three equal quarters."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    ring = H["ring"]
    ring(k, "red", 1.9, 2.66, 0, 270, -.46)
    for a in (90, 180):     # equal quarters
        ring(k, "cream", 1.9, 2.66, a - 1.5, a + 1.5, -.52, colour=H["CANVAS"])
