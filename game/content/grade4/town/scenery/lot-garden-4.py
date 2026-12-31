"""Beans climbing a frame of canes."""


def draw(k):
    for x in (-2.7, -.9, .9, 2.7):
        k.leaning("lightwood", x - .5, 0, x + .1, 4, 1, .15, .15)
        k.leaning("lightwood", x + .7, 0, x + .1, 4, 1.4, .15, .15)
        for i in range(6):
            k.ball("lightleaf" if i % 2 else "leaf", x + (.35 if i % 2 else -.25), 1.1, .5 + i * .55, .42)
        k.ball("red", x, .8, 2.2, .16)
    k.rod("lightwood", 0, 1.2, 3.9, .1, 6.6)
    k.on_ground(lambda: k.box("soil", 0, .6, 0, 7, 1.4, .1))
