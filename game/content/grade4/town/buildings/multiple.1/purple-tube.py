# A purple coat and a brass band for the looking tube.
from pathlib import Path
import runpy

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    B["bar"](k, "purple", B["TUBE"], .74, 1.3, 1.0)
    k.leaning("yellow", -.45, 9.29, -.54, 9.57, .68, 1.34, .2)
    # The nosepiece stays in front.
    k.disc("metal", B["HUB"][0], .15, B["HUB"][1], .9, .9)
    k.disc("black", B["HUB"][0], .05, B["HUB"][1], .28, .2)
