"""A giant pencil for a gatepost."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    k.pencil(-3.67, -.45, 0, 4.3, "yellow", .32)
