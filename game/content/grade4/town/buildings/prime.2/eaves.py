"""A deep drip of whipped cream along the whole front of the roof."""


def draw(k):
    # middle, front, foot, height, width, drips (where, how far down)
    for x, y, z, h, w, drips in ((0, -.18, 2.58, .48, 4.34, ((-1.6, .14), (-.55, .06), (.55, .06), (1.6, .14))),
                                 (-2.95, .22, 2.12, .42, 1.9, ((-.45, .08), (.45, .02))),
                                 (2.95, .22, 2.12, .42, 1.9, ((-.45, .02), (.45, .08)))):
        k.box("cream", x, y, z, w, .1, h)
        for dx, down in drips:
            k.box("cream", x + dx, y, z - down, .5, .1, down)
            k.disc("cream", x + dx, y, z - down, .22, .1)
