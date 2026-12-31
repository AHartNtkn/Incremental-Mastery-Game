"""Upstairs: the upper floor in yellow blocks, with red-shuttered windows and a clock that says ten."""


def draw(k):
    k.box("yellowblock", -.05, -.03, 2.48, 6.8, .03, 1.12, colour="#ffee80")
    k.box("cream", -.05, -.08, 2.48, 6.8, .06, .12)
    for x in (.45, 2.1):
        k.window(x, 0, 2.66, .8, .7)
        for s in (-.64, .64):
            k.box("red", x + s, -.1, 2.54, .2, .08, .94)
    k.box("redblock", -2.0, -.08, 2.52, 1.4, .08, 1.06)
    k.disc("white", -2.0, -.14, 3.06, .52, .08)
    k.box("black", -2.0, -.17, 3.02, .14, .03, .5)
    k.leaning("black", -2.0, 3.04, -2.38, 3.25, -.18, .14, .03)
