# The lab's front, painted purple.
from pathlib import Path
import runpy

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    for x in (-2.05, 2.05):
        k.box("purple", x, -.012, 0, 1.9, .05, 1.8)
    for x in (-2.0, 2.0):
        k.window(x, -.012, .55, 1.1, 1.0)
