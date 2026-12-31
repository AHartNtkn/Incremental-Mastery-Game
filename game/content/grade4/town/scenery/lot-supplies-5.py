"""A ball of rubber bands, big enough to climb."""


def draw(k):
    k.ball("teal", -.8, 2, 1.7, 1.8)
    for i, m in enumerate(("red", "yellow", "purple", "orange", "green", "pink")):
        t = -1.25 + i * .5
        r = (1.86 ** 2 - t * t) ** .5
        k.disc(m, -.8, 2 - .11 + t * .55, 1.7 + t * .5, r * .98, .22) if i % 2 else k.cyl(m, -.8, 2, 1.7 + t - .1, r, .2)
    for x, y, m in ((2, .7, "red"), (2.9, 1.7, "yellow")):
        k.on_ground(lambda: (k.cyl(m, x, y, 0, .8, .14)))
        k.on_ground(lambda: (k.cyl("mat", x, y, 0, .58, .16)))
    k.tree(3, 3.2, kind="tall", size=.8)
