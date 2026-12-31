"""The ones left over, too few to fill another box."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.cyl("purple", 4.27, -1.0, 0, .66, 1.1)
    k.cyl("cream", 4.27, -1.0, 1.05, .71, .18)
    for dx, mat, h in ((-.38, "red", 1.5), (.08, "teal", 1.95), (.48, "purple", 1.25)):
        p["crayon"](k, mat, 4.27 + dx, -.9, .8, h, .22)
