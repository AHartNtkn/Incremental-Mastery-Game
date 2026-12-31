"""The thin red line made into a great band of paint, in three equal quarters."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.at(0, -H["FWD"])
    ring = H["ring"]
    ring(k, "red", 1.8, 2.42, 0, 270, -.46)
    for a in (90, 180):     # equal quarters
        ring(k, "cream", 1.8, 2.42, a - 1.5, a + 1.5, -.52, colour=H["CANVAS"])
