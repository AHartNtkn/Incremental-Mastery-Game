"""A cherry-red front door with a lamp on each side."""


def draw(k):
    k.door(0, -.1, w=1.3, h=1.7, mat="red", step=False)
    for side in (-1, 1):
        k.ball("lamp", side * .8, -.4, 1.4, .13)
