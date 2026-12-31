"""The back half of the roof that was, drawn in the air."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    far = B["HALF"] + B["OVER"]
    B["line"](k, 0, B["PEAK"] + .1, far, B["LOW"], 2.3, .38)
    for x in (1.66, far - .14):                              # rafters, from the front line to the back one
        B["stroke"](k, x, .05, B["roof_z"](x) - .1, .24, .22, 2.2)
