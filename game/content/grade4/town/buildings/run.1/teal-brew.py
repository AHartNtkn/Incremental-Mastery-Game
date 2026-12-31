"""The flask fills with teal brew up to its shoulders, with a white line at the top."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    R, CY = B["radius"], B["CY"]
    k.cone("teal", 0, CY, 1.9, R(1.9) + .003, R(3.7) + .003, 1.8)
    k.cone("white", 0, CY, 3.7, R(3.7) + .02, R(3.9) + .02, .2)
