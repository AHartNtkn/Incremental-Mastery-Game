"""The teal trim every crayon box has: a wiggle along the foot and an edge on each shoulder."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for a, b in ((-3.5, -1.47), (1.47, 3.5)):
        k.box("teal", (a + b) / 2, -.09, 0, b - a, .06, .55)
        n = 3
        step = (b - a) / n
        for i in range(n):
            x = a + i * step
            k.leaning("cream", x + .05, .14, x + step / 2, .42, -.12, .16, .03, no_shadow=True)
            k.leaning("cream", x + step / 2, .42, x + step - .05, .14, -.12, .16, .03, no_shadow=True)
    for s in (-1, 1):
        k.box("teal", s * 2.73, -.09, p["H"] - .5, 1.53, .08, .48)
