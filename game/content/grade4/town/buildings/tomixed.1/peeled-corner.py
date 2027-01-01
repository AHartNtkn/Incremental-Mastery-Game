"""The wrapper's top corner folded back: the chocolate shows where it was, and the flap hangs down, silver side out."""


def triangle(k, mat, points, y, d, **kw):
    """A flat three-cornered piece facing us, its corners (x, z) given anticlockwise."""
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for (x0, z0), (x1, z1) in zip(points, points[1:] + points[:1]):
        n = (z1 - z0, 0, x0 - x1)
        L = (n[0] ** 2 + n[2] ** 2) ** .5
        planes.append(((n[0] / L, 0, n[2] / L), (n[0] * x0 + n[2] * z0) / L))
    xs, zs = [p[0] for p in points], [p[1] for p in points]
    k.poly(mat, planes, (min(xs), y, min(zs)), (max(xs), y + d, max(zs)), **kw)


def draw(k):
    a, b, c, tip = (-2.62, 4.15), (-1.2, 4.15), (-2.62, 2.9), (-1.35, 2.9)
    triangle(k, "cocoa", [a, c, b], -.14, .1, colour="#5e3b32")          # the corner it came from
    triangle(k, "blue", [(-2.72, 2.84), (-1.23, 2.84), (-1.1, 4.2)], -.24, .08)     # the flap's blue edge
    triangle(k, "metal", [c, tip, b], -.3, .06, colour="#e6e3e3")
