"""A red flag with a cherry knob on top of the handle."""

TOP = 3.0


def draw(k):
    k.box("black", 0, 2.85, TOP + 4.7, .14, .14, 1.5)
    k.box("red", .66, 2.85, TOP + 5.35, 1.2, .08, .75)
    k.ball("yellow", 0, 2.85, TOP + 6.3, .2)
