"""A roof of green blocks, grown over the planks."""


def draw(k):
    for i in range(4):
        k.box("greenblock", 0, -.08 + i * .84, 2.55, 6.8, .84, .28 + i * .03)
    k.box("cream", 0, -.11, 2.55, 6.8, .1, .1)
