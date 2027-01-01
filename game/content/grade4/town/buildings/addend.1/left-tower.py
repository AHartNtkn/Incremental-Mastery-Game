"""The left box tower, with its red roof and lamp."""


def draw(k):
    x = -1 * 5.2
    k.box("wood", x, .2, 0, 1.4, 2.2, 6.0)
    k.box("cream", x, .1, 6.0, 1.5, 2.4, .3)
    k.pyramid("red", x, .1, 6.3, 1.5, 2.4, 1.5)
    k.ball("lamp", x, 1.3, 7.8, .28)
    for z in (.9, 3.7):
        k.window(x, .2, z, .7, 1.2)
