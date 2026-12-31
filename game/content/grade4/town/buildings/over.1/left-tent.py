"""A pointed red tent top for the left tower, with a gold knob."""


def draw(k):
    x = -1 * 5.15
    k.box("cream", x, .02, 3.2, 1.7, .1, .2)
    k.pyramid("red", x, .1, 3.3, 1.7, 2.0, 2.2)
    k.ball("yellow", x, 1.1, 5.6, .26)
