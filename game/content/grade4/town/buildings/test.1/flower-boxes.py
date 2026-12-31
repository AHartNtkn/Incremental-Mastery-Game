"""A box of flowers under each window."""


def draw(k):
    for x in (-4.55, -1.15):
        k.box("lightwood", x, -.42, .3, .9, .3, .3)
        for i, dx in enumerate((-.27, 0, .27)):
            k.ball("orange" if i != 1 else "yellow", x + dx, -.32, .72, .18)
