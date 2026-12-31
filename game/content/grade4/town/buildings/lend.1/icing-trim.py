"""A white edge all round the roof."""


def draw(k):
    k.box("cream", 0, -.14, 3.63, 6.3, .34, .3)
    k.box("cream", 0, 3.8, 3.63, 6.3, .34, .3)
    for x in (-3.02, 3.02):
        k.box("cream", x, .2, 3.63, .26, 3.6, .3)
