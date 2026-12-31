"""A red box of pink marshmallow flowers under each window."""


def draw(k):
    for x in (-1.65, 1.65):
        k.box("red", x, -.4, .42, 1.25, .26, .28)
        for i in range(3):
            k.ball("pink", x - .4 + i * .4, -.34, .76, .14)
