"""A box of strawberry plants under each window."""


def draw(k):
    for x in (-2.2, 2.2):
        k.box("crust", x, -.55, .14, 1.3, .4, .32)
        for i in range(3):
            k.ball("lightleaf", x - .46 + i * .46, -.5, .5, .24)
            k.ball("apple", x - .46 + i * .46, -.78, .42, .17)
