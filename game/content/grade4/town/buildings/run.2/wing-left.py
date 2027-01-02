"""The changing room: a low wing on the left, with a window to puff your cheeks at."""


def draw(k):
    x = -1 * 3.3
    k.box("teal", x, .4, 0, 1.2, 1.6, 2.1)
    k.box("cream", x + -1 * .03, .32, 1.9, 1.26, .2, .3)
    k.box("cream", x + -1 * .57, .5, 2.1, .18, 1.5, .12)
    k.box("cream", x, 1.85, 2.1, 1.2, .2, .12)
    k.window(x, .4, .5, .7, .9)
