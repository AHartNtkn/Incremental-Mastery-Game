"""What the two mugs share: the wafer each stands on, the mug, its handle and its swirl of cream."""
import math
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("wafer.py")))


def mug(k, s):
    """s is its side: -1 left, 1 right."""
    W["wafer"](k, min(s * 2.54, s * 5.96), max(s * 2.54, s * 5.96), -1.95, 1.5)
    x, y, r, h = s * 3.87, -.25, 1.32, 1.7
    k.cyl("white", x, y, 0, r, h)
    k.cyl("blue", x, y, .66, r + .02, .42)
    k.cyl("cocoa", x, y, h, r - .2, .03, no_shadow=True)
    for i in range(25):   # the handle, a round loop
        t = -math.pi / 2 + math.pi * i / 24
        k.ball("white", x + s * (r - .08 + .69 * math.cos(t)), y, .98 + .6 * math.sin(t), .19)
    for i in range(16):   # a swirl of cream
        t = .6 + i * .26
        q = .25 + i * .035
        k.ball("cocoa", x + q * math.cos(t), y + q * math.sin(t), h - .05, .13, no_shadow=True, colour="#c39d63")


def mallow(k, x, y, mat):
    k.cyl(mat, x, y, 1.7, .34, .36)
