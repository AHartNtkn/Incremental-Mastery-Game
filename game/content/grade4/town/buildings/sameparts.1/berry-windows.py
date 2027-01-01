"""Bigger windows, each with a box of strawberries."""

def draw(k):
    for x in (-1.75, 1.75):
        k.window(x, -.05, .72, 1.15, 1.2)
        k.box("wood", x, -.5, .2, 1.45, .4, .36)
        for i in range(3):
            a = x + (i - 1) * .45
            k.ball("leaf", a, -.35, .68, .24)
            k.ball("red", a, -.55, .6, .17)
