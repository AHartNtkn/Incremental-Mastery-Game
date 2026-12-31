"""The left tower, with its pointed purple roof and golden knob."""


def draw(k):
    x = -1 * 4.2
    k.box("red", x, .1, 0, 1.3, 1.8, 4.7, colour="#ff8468")
    k.box("teal", x, -.02, 4.6, 1.55, 2.0, .3)
    k.pyramid("purple", x, 0, 4.9, 1.5, 2.0, 1.5)
    k.ball("brass", x, 1.0, 6.5, .28)
    k.window(-4.15, .1, .6, .7, 1.0)
    k.window(-4.15, .1, 2.9, .7, 1.0)
