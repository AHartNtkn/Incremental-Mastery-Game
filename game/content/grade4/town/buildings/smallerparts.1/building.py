"""The first day of the waffle house: a little shop under a giant waffle iron, with a waffle two thirds full of jam."""

def flat(k, mat, x, y, z, w, d, h, c=.4, **kw):
    """A slab lying down with its corners cut."""
    for i in range(3):
        inset = c * (1 - i / 2) ** 2
        k.box(mat, x, y + i * c / 2, z, w - 2 * inset, d - i * c, h, **kw)


def draw(k):
    H, top = 3.2, 3.7
    k.box("teal", 0, 0, 0, 3.4, 4.2, H)
    k.box("cream", 0, -.06, 0, 3.5, .1, .25)
    k.door(0, 0)
    # the iron stands on its black feet until there are rooms under it
    for x in (-2.75, 2.75):
        for y in (.55, 3.6):
            k.cyl("black", x, y, 0, .28, H)
            k.cyl("black", x, y, 0, .42, .25)
    flat(k, "metal", 0, -.4, H, 7.5, 4.9, .5, .8)
    # the waffle: three golden thirds with deep grooves between, jam in two of them
    flat(k, "crust", 0, -.05, top, 7.1, 4.2, .3, .7)
    for t in range(3):
        cx = (t - 1) * 2.25
        k.box("card" if t == 2 else "crust", cx, .3, top + .3, 1.7, 3.6, .04)
        if t < 2:
            k.box("red", cx, .45, top + .34, 1.66, 3.2, .04, colour="#9e3443")
        for dx in (-.83, .83):
            k.box("bread", cx + dx, .15, top + .3, .26, 3.8, .3)
        for y in (.15, 3.65):
            k.box("bread", cx, y, top + .3, 1.92, .3, .3)
    for x in (-1.125, 1.125):
        k.box("chocolate", x, .1, top + .3, .34, 3.9, .1)
    for x in (-2.1, 2.1):
        k.rod("black", x, 4.55, top + .2, .32, 1.1)
