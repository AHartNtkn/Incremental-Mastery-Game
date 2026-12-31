"""A tall striped tower with a pointed roof at the left end of the wheel."""


def draw(k):
    x = -1 * 4.43
    for i in range(6):
        k.box("cream" if i % 2 else "red", x, .2, i * .7, 1.1, 1.0, .7)
    k.window(x, .2, 2.95, .44, .6)
    k.cone("blue", x, .7, 4.2, .56, .03, 1.7)
    k.ball("yellow", x, .7, 6.0, .2)
