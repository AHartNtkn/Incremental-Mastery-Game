"""A big yellow anchor hung on the bow."""


def draw(k):
    x, y = -2.56, -.3
    k.box("yellow", x, y, .85, .16, .12, 1.2, no_shadow=True)
    k.box("yellow", x, y, 1.65, .72, .12, .15, no_shadow=True)
    k.box("yellow", x, y, 2.0, .36, .12, .22, no_shadow=True)
    for s in (-1, 1):
        k.leaning("yellow", x, .95, x + s * .36, 1.3, y, .18, .12, no_shadow=True)
