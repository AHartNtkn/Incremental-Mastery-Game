"""One of the two wings: green walls, a cream edge, a grass roof and a wide window."""


def wing(k, B, s):
    x0, x1 = B["W"] * s, 4.6 * s
    x, w, h = (x0 + x1) / 2, abs(x1 - x0), B["SIDE"]
    k.box("green", x, 0, 0, w, 3, h)
    k.box("cream", x + .08 * s, -.15, h, w + .16, 3.15, .35)
    k.box("green", x, .2, h + .35, w - .35, 2.45, .12)
    for dx in (-.52, .52):
        k.window(x + dx, 0, .75, w=.85, h=1.25)
