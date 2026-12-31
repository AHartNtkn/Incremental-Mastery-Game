"""The 12 on a golden sun with an orange rim."""
import math


def draw(k):
    def half(mat, r, y, d, **kw):
        sides = [((math.cos(a), 0, math.sin(a)), r + math.sin(a) * 2.65) for a in (i * math.pi / 12 for i in range(24))]
        k.poly(mat, sides + [((0, 0, -1), -2.15), ((0, -1, 0), -y), ((0, 1, 0), y + d)], (-r, y, 2.15), (r, y + d, 2.65 + r), **kw)
    half("orange", 1.25, -.3, .1, colour="#ffb04a")
    half("yellow", .98, -.34, .04, colour="#ffff66")
    k.box("yellow", 0, -.37, 2.15, 1.5, .03, 1.45, text="12", ink="navy", letter=2, colour="#ffff66")
