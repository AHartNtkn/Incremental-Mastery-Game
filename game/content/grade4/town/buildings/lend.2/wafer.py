"""A wafer biscuit lying flat: two golden leaves with cream between, pressed into a grid."""


def wafer(k, x0, x1, y0, y1, ridges=None):
    x, w = (x0 + x1) / 2, x1 - x0
    k.box("bread", x, y0, 0, w, y1 - y0, .14)
    k.box("cocoa", x, y0 + .02, .14, w - .04, y1 - y0 - .02, .12)
    k.box("bread", x, y0, .26, w, y1 - y0, .14)
    n = max(1, round(w / .7))
    for i in range(n + 1):                                   # the pressed grid
        a = min(max(x0 + i * w / n, x0 + .06), x1 - .06)
        k.box("crust", a, y0 + .06, .4, .11, y1 - y0 - .12, .012, colour="#c39d63", no_shadow=True)
    for i in range(int((y1 - y0 - .2) / .75) + 1):
        k.box("crust", x, y0 + .1 + i * .75, .4, w - .06, .11, .012, colour="#c39d63", no_shadow=True)
