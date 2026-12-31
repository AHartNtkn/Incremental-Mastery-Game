"""A black and white checkerboard round the toaster's foot, as in a diner."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
H, D, W, SLOTS, RED, BLUE, CRUMB = (B[n] for n in ("H", "D", "W", "SLOTS", "RED", "BLUE", "CRUMB"))


def draw(k):
    for side in (-1, 1):
        for i in range(5):
            for j in range(2):
                k.box("black" if (i + j) % 2 else "cream", side * (1.28 + i * .36), -.08, .14 + j * .28, .36, .08, .28)
