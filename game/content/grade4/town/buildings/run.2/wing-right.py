"""The trophy room: a low wing on the right, a golden cup in its window."""


def draw(k):
    x = 1 * 3.3
    k.box("teal", x, .4, 0, 1.2, 1.6, 2.1)
    k.box("cream", x + 1 * .03, .32, 1.9, 1.26, .2, .3)
    k.box("cream", x + 1 * .57, .5, 2.1, .18, 1.5, .12)
    k.box("cream", x, 1.85, 2.1, 1.2, .2, .12)
    k.box("cream", x, .34, .36, 1.0, .1, 1.3)
    k.box("navy", x, .28, .46, .76, .1, 1.1)
    k.box("yellow", x, .2, .56, .46, .1, .16)
    k.box("yellow", x, .2, .72, .14, .1, .24)
    k.box("yellow", x, .2, .96, .5, .1, .42)
