"""The back half of the roof that was, drawn in the air."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    far = B["HALF"] + B["OVER"]
    B["line"](k, 0, B["PEAK"] + .1, far, B["LOW"], 2.3, .28)
    for i in range(3):
        B["stroke"](k, far - .1, .35 + i * .9, B["LOW"] - .1, .24, .2, .55)
