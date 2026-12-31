"""Diamond Kite: four sides, two short and two long, flying over the garden on a string from its reel."""


def diamond(k, mat, x, y, z, w, top, foot, d):
    """A flat diamond facing us, its widest point at height z."""
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for sx in (-1, 1):
        for sz, h in ((1, top), (-1, foot)):
            n = (sx * h, 0, sz * w / 2)
            length = (n[0] ** 2 + n[2] ** 2) ** .5
            planes.append(((n[0] / length, 0, n[2] / length), (n[0] * x + n[2] * z + w / 2 * h) / length))
    k.poly(mat, planes, (x - w / 2, y, z - foot), (x + w / 2, y + d, z + top), no_shadow=True)


def draw(k):
    x, y, z = -4.75, 4.2, 6.2
    diamond(k, "navy", x, y, z, 2.3, 1.3, 2.0, .1)
    for sx, sz, mat in ((-1, 1, "red"), (1, 1, "yellow"), (1, -1, "red"), (-1, -1, "yellow")):
        h = 1.3 if sz > 0 else 2.0
        k.poly(mat, [((0, -1, 0), -(y - .08)), ((0, 1, 0), y), ((-sx, 0, 0), -sx * x - .07), ((0, 0, -sz), -sz * z - .07),
                     ((sx * h, 0, sz * 1.15), sx * h * x + sz * 1.15 * z + .82 * 1.15 * h)],
               (x - 1.2, y - .08, z - 2), (x + 1.2, y, z + 1.3), no_shadow=True, **({"colour": "#ffe66a"} if mat == "yellow" else {}))
    k.rope(x, z - 2.0, x + .65, 2.8, y, "black", .25, .09)
    for bx, bz, mat in ((-4.45, 3.8, "pink"), (-4.1, 3.3, "teal"), (-4.1, 2.7, "pink")):
        for side in (-.2, .2):
            k.ball(mat, bx + side, y - .1, bz, .2, .8, no_shadow=True)
    # the string, down to a reel on a peg
    k.rope(x, z - 1.0, -5.55, 1.0, y - .15, "white", .2, .055)
    k.cyl("darkwood", -5.55, y - .15, 0, .12, 1.0)
    k.disc("red", -5.5, y - .35, 1.0, .45, .2)
    k.disc("cream", -5.5, y - .4, 1.0, .27, .1)
    k.disc("darkwood", -5.5, y - .45, 1.0, .1, .1)
