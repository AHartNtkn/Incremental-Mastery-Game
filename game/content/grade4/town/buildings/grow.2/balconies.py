"""A white balcony under every row of windows, so each floor shows."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for n, row in enumerate(P["ROWS"]):
        lefts = P["places"](2 ** n)
        x0, x1 = lefts[0] - 1, lefts[-1] + 8
        for px in range(x0, x1):
            P["dot"](k, px, row - 1, "#faf3e0", P["lean"](row - 1) - .15)
            P["dot"](k, px, row - 2, "#faf3e0" if (px - x0) % 3 == 0 else "#b47a8f", P["lean"](row - 2) - .15)
            P["dot"](k, px, row - 3, "#7c2938", P["lean"](row - 3) - .15)
