"""A sandy path along the whole front, set with round carrot slices."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))
SLICE = ["..ooooo..", ".oaaaaao.", ".oaayaao.", "..ooooo.."]
INK = {".": "#e9dabc", "o": "#d57c47", "a": "#f4964c", "y": "#ffeea2"}


def draw(k):
    def path():
        for row in range(-14, -10):
            for px in range(-53, 54):
                i = (px + 53) % 12 - 1
                c = SLICE[-11 - row][i] if 0 <= i < 9 else "."
                P["dot"](k, px, row, INK[c], row * P["PX"])

    k.on_ground(path)
