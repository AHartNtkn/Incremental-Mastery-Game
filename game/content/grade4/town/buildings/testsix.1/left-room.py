# A round room on the left end of the foot.
from pathlib import Path
import runpy

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    x = -1 * 3.0
    k.cyl("purple", x, 1.3, 0, 1.25, 1.7)
    k.cyl("cream", x, 1.3, 1.7, 1.27, .2)
    k.cyl("purple", x, 1.3, 1.9, 1.0, .08)
    k.disc("cream", -1 * 3.62, -.05, 1.0, .5, .5)
    k.disc("window", -1 * 3.62, -.12, 1.0, .33, .2)
