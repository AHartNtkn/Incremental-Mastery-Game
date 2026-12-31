"""The hut painted teal, with cream panels left round its door and windows."""


def draw(k):
    for x0, x1 in ((-4.25, -2.9), (-1.12, -.95), (.95, 1.12), (2.9, 4.25)):
        k.box("teal", (x0 + x1) / 2, -.04, .25, x1 - x0, .05, 2.05)
    k.box("teal", 0, -.05, 2.25, 8.5, .05, .2)
