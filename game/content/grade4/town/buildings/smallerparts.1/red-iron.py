"""The whole iron gets cherry-red enamel, with its heat knob and two ready lamps."""

def flat(k, mat, x, y, z, w, d, h, c=.4, **kw):
    """A slab lying down with its corners cut."""
    for i in range(3):
        inset = c * (1 - i / 2) ** 2
        k.box(mat, x, y + i * c / 2, z, w - 2 * inset, d - i * c, h, **kw)


def draw(k):
    H = 3.2
    flat(k, "red", 0, -.43, H + .1, 7.54, 4.94, .42, .8)
    k.disc("black", 2.35, -.55, H + .34, .22, .12)
    k.box("white", 2.35, -.68, H + .34, .1, .05, .18)
    for x in (-2.55, -2.1):
        k.disc("lamp", x, -.55, H + .34, .17, .12, no_shadow=True)
