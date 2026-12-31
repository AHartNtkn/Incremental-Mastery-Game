"""The right wing of the weigh house."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    s = 1
    x = s * 3.5
    k.box("purple", x, -.02, 0, 2.6, 2.0, 2.47)
    k.box("cream", s * 3.55, -.1, 2.4, 2.7, 2.14, .24)
    k.box("purple", s * 3.5, .15, 2.64, 2.3, 1.7, .08)
    k.window(x, -.02, .5, 1.5, 1.15)
    k.awning(x, -.02, 2.15, 1.9, "red", "cream", d=.45)
