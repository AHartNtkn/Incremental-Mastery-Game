"""Bubblegum pink for the front, either side of the doorway."""


def draw(k):
    for s in (-1, 1):
        x = s * 1.5
        k.box("pink", x, -.02, .55, 1.16, .02, 2.0, no_shadow=True)
        k.window(s * 1.65, -.01, .75, .5, .9)
