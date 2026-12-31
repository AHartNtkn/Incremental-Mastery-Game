"""The shop front iced pink, with two big windows full of jars of bright sweets."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        k.box("ham", s * 1.45, -.03, 0, 1.1, .03, 1.5)
        x = s * 1.42
        k.box("white", x, -.16, .34, .96, .08, 1.2)
        k.box("window", x, -.19, .45, .8, .05, .98)
        for row, mats in enumerate((("red", "yellow", "green"), ("yellow", "white", "red"))):
            for i, m in enumerate(mats):
                k.ball(m, x - .25 + i * .25, -.24, .65 + row * .46, .15)
        k.box("white", x, -.24, .86, .82, .06, .08)
