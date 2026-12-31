"""A great wooden bread board for the toaster to stand on."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
H, D, W, SLOTS, RED, BLUE, CRUMB = (B[n] for n in ("H", "D", "W", "SLOTS", "RED", "BLUE", "CRUMB"))


def draw(k):
    def board():
        k.box("lightwood", 0, -1.9, 0, 5.6, 1.3, .16)
        for side in (-1, 1):
            k.box("lightwood", side * 2.0, -.62, 0, 1.6, .42, .16)
        for x in (-1.9, 0, 1.9):
            k.box("wood", x, -1.91, 0, .1, .08, .17)
    k.on_ground(board)
