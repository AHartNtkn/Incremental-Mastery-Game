"""One more lane on the right, where a second knocked-down pin is on its way back."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
wing = runpy.run_path(str(Path(__file__).with_name("left-wing.py")))["wing"]


def draw(k):
    wing(k, 1)
    B["ring"](k, 2.97)
    k.cyl("lightwood", 2.97, 1.2, B["ROOF"] + .03, .44, .09)
    B["rising"](k, 2.97, 1.2, B["ROOF"] + .95)
