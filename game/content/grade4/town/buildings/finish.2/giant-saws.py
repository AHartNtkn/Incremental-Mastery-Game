"""The three thin saws become giant ones, with teeth and great red grips."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    z = B["TOP"] + 1.75
    for x in B["CUTS"]:
        k.box("metal", x - .08, .4, z, .34, 3.1, .14)
        y = .55
        while y < 3.1:
            k.poly("metal", [((-1, 0, 0), -(x + .08)), ((.707, .707, 0), .707 * (x + .34) + .707 * y), ((0, -1, 0), -y), ((0, 0, -1), -z), ((0, 0, 1), z + .14)],
                   (x + .08, y, z), (x + .34, y + .34, z + .14))
            y += .45
        for y in (.1, 3.4):
            k.box("red", x, y, z - .15, .66, .4, .46)
