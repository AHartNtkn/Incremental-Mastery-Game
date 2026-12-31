"""The left edge of the screen becomes a strip of film, sprocket holes and all."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))

def draw(k):
    k.box("black", -1 * 2.78, .8, B["Z"], .44, .1, B["H"])
    for i in range(6):
        k.box("white", -1 * 2.78, .76, B["Z"] + .3 + i * .81, .3, .05, .45, no_shadow=True)
