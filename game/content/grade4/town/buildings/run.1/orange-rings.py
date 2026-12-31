"""An orange ring for the flask to stand on."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    R, CY = B["radius"], B["CY"]
    k.cone("orange", 0, CY, 0, B["BASE"] + .04, R(.45), .45)
