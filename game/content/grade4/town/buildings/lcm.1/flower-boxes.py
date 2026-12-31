"""A box of flowers under each window."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for side in (-1, 1):
        k.box("cream", side * 2.5, -.55, .08, 1.9, .42, .3)
        for i in range(5):
            x = side * 2.5 - .72 + i * .36
            k.ball("lightleaf", x, -.42, .46, .24)
            k.ball(("pink", "yellow")[i % 2], x, -.55, .6, .2)
