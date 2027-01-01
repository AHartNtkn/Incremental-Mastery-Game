"""A fat plait of willow all along the front of the rim, dark and golden by turns."""


def draw(k):
    for i in range(18):
        x = -3.63 + i * 7.26 / 18
        k.leaning("crust", x + .06, 2.64, x + .34, 2.94, -.34, .26, .14, colour="#f9cc69")
