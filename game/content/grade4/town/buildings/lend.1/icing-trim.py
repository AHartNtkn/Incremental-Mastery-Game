"""A white edge all round the roof."""


def draw(k):
    k.box("cream", 0, -.14, 3.63, 6.3, .34, .3)
    k.box("cream", 0, 2.85, 3.63, 6.3, .34, .3)
    for x in (-3.02, 3.02):
        k.box("cream", x, .2, 3.63, .26, 2.65, .3)
