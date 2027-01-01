"""The deck to shoot from, with its line to toe."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    k.box("lightwood", -.45, -1.55, 0, 3.2, 1.45, .14)
    k.box("red", -.45, -1.3, .14, 3.2, .28, .02)
    for x in (-1.95, .98):
        k.box("darkwood", x, -1.6, 0, .25, 1.5, .2)
