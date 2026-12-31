"""The whole upper floor becomes the stage: a night-dark wall, giant cards and velvet curtains over the last digits."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def curtain(k, x, w):
    n = 5
    for i in range(n):
        a, out = x - w / 2 + (i + .5) * w / n, i % 2 == 0
        k.box("red", a, -.5 if out else -.4, 3.4, w / n, .1, 2.6, colour=P["RED"] if out else P["DEEP"], no_shadow=True)
    k.box("brass", x, -.56, 3.75, w, .08, .18, no_shadow=True)


def draw(k):
    k.box("purple", 0, -.1, 2.9, 8.0, .1, 2.75, colour=P["NIGHT"])
    xs = {"1": -3.15, "5": -1.88, "6": -.61, "÷": .66, "3": 1.93, "2": 3.2}
    for d, x in xs.items():
        k.box("white", x, -.25, 3.1, 1.15, .1, 2.7, text=d, ink="black", letter=3)
    for d in ("6", "2"):
        curtain(k, xs[d], 1.34)
    k.box("brass", 0, -.56, 5.94, 7.9, .1, .16, no_shadow=True)
