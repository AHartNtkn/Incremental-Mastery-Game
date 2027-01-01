"""A wafer floor across the whole front between the baths, leaving the step before the door its place."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("wafer.py")))


def draw(k):
    k.on_ground(lambda: [W["wafer"](k, -2.48, -.62, -1.95, -.45), W["wafer"](k, -.62, .62, -1.95, -.9), W["wafer"](k, .62, 2.48, -1.95, -.45)])
