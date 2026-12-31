"""A wooden stair that climbs the carrot's side from the burrow roof, with a post at the top."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    pic = {}
    for n in range(7):
        row = 18 + 4 * n
        x = int(max(P["half"](r) for r in range(row - 2, row + 3)) + 1.5)
        for i in range(-1, 12):
            for j, colour in enumerate(("#4e2c2f", "#8b5846", "#f9cc69", "#ffeea2", "#4e2c2f")):
                pic[x + i, row - 1 + j] = "#4e2c2f" if i in (-1, 11) else colour
    top = 18 + 4 * 6
    for j in range(3, 12):
        for i, colour in enumerate(("#4e2c2f", "#f9cc69", "#8b5846", "#4e2c2f")):
            pic[x + 7 + i, top + j] = colour
    for i in range(5):
        for j in range(12, 15):
            pic[x + 6 + i, top + j] = "#c34a48" if j < 14 else "#e16052"
    for (px, row), colour in pic.items():
        P["dot"](k, px, row, colour, P["lean"](row) - .18)
