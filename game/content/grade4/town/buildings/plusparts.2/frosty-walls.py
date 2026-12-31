"""Frosty blue walls with big windows full of lollies."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    half = S["W"] / 2
    for side in (-1, 1):
        k.box("white", side * (half + .83) / 2, -.1, .5, half - .83, .08, .96, colour=S["BLUE"])
        x = side * 1.8
        k.box("white", x, -.16, .53, 1.5, .08, .91, colour=S["SNOW"])
        k.box("white", x, -.2, .62, 1.3, .08, .73, colour="#233461")
        for i, c in enumerate((S["STRAW"], S["LIME"], S["STRAW"])):
            a = x - .42 + i * .42
            k.box("lightwood", a, -.23, .62, .1, .04, .25, no_shadow=True)
            k.box("white", a, -.24, .82, .3, .04, .45, colour=c, no_shadow=True)
