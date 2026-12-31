"""A band of blackcurrant tiles along the roof, behind the eave."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    ROOF = J["ROOF"]
    for j in range(2):
        for i in range(20):
            k.box("purple", -4.3 + (i + .5) * .43, .2 + j * .32, ROOF, .43, .32, .06, colour="#461c7a" if (i // 2 + j) % 2 else "#ac98c4")
