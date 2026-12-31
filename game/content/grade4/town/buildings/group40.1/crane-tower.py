"""Crane Tower: a sturdy red house of blocks round the crane's foot."""


def draw(k):
    k.box("redblock", 4.1, .1, 0, 1.5, 2, 3.5)
    k.box("cream", 4.1, 0, 3.5, 1.7, 2.2, .2)
    for z in (.6, 2.1):
        k.window(4.1, .1, z, .8, .9)
