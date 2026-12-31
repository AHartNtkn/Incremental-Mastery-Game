# The full-sized stage, with brass clips to hold the slide.
from pathlib import Path
import runpy

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    k.box("black", -.35, .22, 2.3, 5.1, 1.5, .37)
    for x in (-1.75, 1.45):
        k.box("yellow", x, .35, 2.67, 1.15, .45, .22)
        k.disc("yellow", x + (-.45 if x < 0 else .45), .25, 2.9, .24, .3)
    k.sign("45", 0, .2, 2.65, 2.0, 1.45, mat="glass", ink="navy", letter=2)
