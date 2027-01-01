"""A red box of fat white marshmallows under each window."""


def draw(k):
    for x in (-1.65, 1.65):
        k.box("red", x, -.4, .42, 1.5, .3, .24)
        for i in range(3):
            k.cyl("white", x - .5 + i * .5, -.25, .66, .24, .46)
