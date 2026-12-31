"""Snail Race: a raised rectangle of running track with white lanes, and a chequered arch to start from and come home to."""


def draw(k):
    x0, x1, y0, y1, z = 1.45, 4.2, -2.0, -.45, .2
    for mat, inset, top in (("white", 0, 0), ("orange", .1, .02), ("white", .5, .04), ("lightleaf", .6, .06)):
        k.box(mat, (x0 + x1) / 2, y0 + inset, 0, x1 - x0 - 2 * inset, y1 - y0 - 2 * inset, z + top)
    for x in (x0 + .05, x0 + .8):                    # the arch, over the left side of the track
        k.box("darkwood", x, -1.3, z, .14, .14, 1.15)
    for i in range(7):
        for j in range(2):
            k.box("black" if (i + j) % 2 else "white", x0 - .02 + i * .15, -1.34, 1.05 + j * .22, .15, .1, .22)
    for i, mat in enumerate(("lettuce", "lightleaf", "lettuce")):      # the prize, in the middle
        k.ball(mat, 2.95 + .3 * i, -1.2, z + .25 + .1 * (i == 1), .25, .8)
