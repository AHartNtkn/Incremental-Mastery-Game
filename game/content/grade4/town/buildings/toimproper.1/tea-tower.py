"""A two-roofed tea tower behind the big roll."""


def draw(k):
    x = -.45
    k.box("cream", x, 3.2, 3.85, 1.3, .4, 2.0)
    k.pyramid("navy", x, 2.95, 5.75, 2.3, .9, .9)
    k.box("cream", x, 3.2, 6.3, .9, .4, .7)
    k.window(x, 3.2, 6.35, .4, .45)
    k.pyramid("navy", x, 2.95, 7.0, 1.9, .9, .9)
    k.ball("brass", x, 3.4, 7.95, .2)
