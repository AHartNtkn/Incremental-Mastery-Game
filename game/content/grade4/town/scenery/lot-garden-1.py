"""A bed of seedlings in rows."""


def draw(k):
    k.box("lightwood", 0, .4, 0, 6.6, 3.8, .6)
    k.box("soil", 0, .6, .5, 6.2, 3.4, .14)
    for i in range(6):
        for j in range(3):
            k.ball("lightleaf" if (i + j) % 2 else "leaf", -2.5 + i, 1.1 + j * 1.1, .95, .34, 1.2)
    k.box("white", 2.7, .2, .5, .7, .1, 1)
