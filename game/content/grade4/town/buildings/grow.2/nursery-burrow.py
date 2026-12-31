"""A second burrow on the other side: the nursery, with a turf roof, round windows and a chimney."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    cx = -P["MOUND"]
    hill = P["mound"](cx, ry=26)
    pic = {at: P["shade"](*v, P["EARTH"], sum(at) % 2 * 2 - 1) for at, v in hill.items()}
    pic.update(P["turf"](hill, -10, 17))
    for x in (cx - 9, cx + 7):
        pic.update(P["porthole"](x, -1))
    for row in range(14, 22):
        for i, colour in enumerate(("#7c2938", "#e16052", "#c34a48", "#7c2938")):
            pic[cx - 9 + i, row] = colour
    for i in range(-1, 5):
        pic[cx - 9 + i, 22] = "#faf3e0"
    P["sprite"](k, pic, P["MOUND_Y"])
    for row in range(-9, 16):
        xs = [px for px, r in hill if r == row]
        P["shadow"](k, row, min(xs), max(xs) + 1, P["MOUND_Y"])
