"""Fold Kite: two halves that match, flying from a post."""

LIFE = dict(does="fly kite", out=True)


def draw(k):
    x, y, z = 3.95, 3.9, 4.7
    k.cyl("lightwood", x + .2, y, 0, .2, 1.2)
    k.cyl("red", x + .2, y, 1.2, .3, .25)
    k.rope(x + .2, 1.45, x, z - 1.15, y, "darkwood", sag=.2, r=.07)

    def half(mat, side, top, out):
        # a triangle from the middle line out to the wing corner, above or below the corner
        pts = [(0, 0), (side * out, 0), (0, top)]
        area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))
        if area < 0:
            pts.reverse()
        planes = [((0, -1, 0), -y), ((0, 1, 0), y + .12)]
        for (x0, z0), (x1, z1) in zip(pts, pts[1:] + pts[:1]):
            nx, nz = z1 - z0, x0 - x1
            L = (nx * nx + nz * nz) ** .5
            planes.append(((nx / L, 0, nz / L), (nx * (x + x0) + nz * (z + z0)) / L))
        k.poly(mat, planes, (x - .75, y, z - 1.3), (x + .75, y + .12, z + 1.0), no_shadow=True)

    for side in (-1, 1):
        half("lamp", side, .95, .74)
        half("red", side, -1.25, .74)
    k.box("white", x, y - .06, z - 1.2, .1, .06, 2.1, no_shadow=True)
    k.box("white", x, y - .06, z - .05, 1.3, .06, .1, no_shadow=True)
    for i, mat in enumerate(("teal", "pink")):
        k.box(mat, x - .2 - .2 * i, y, z - 1.55 - .36 * i, .4, .1, .2, no_shadow=True)
