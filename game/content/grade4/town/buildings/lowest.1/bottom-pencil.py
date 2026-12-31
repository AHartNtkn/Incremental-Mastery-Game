"""The giant pencil striking off the bottom nought, lying along its stroke: point, sharpened wood, six-sided body, rubber."""
import math


def draw(k):
    x0, z0, x1, z1 = .72, 3.36 + .12, 3.46, 3.36 + 1.34       # from the point, the way the pencil lies
    L = math.hypot(x1 - x0, z1 - z0)
    ux, uz = (x1 - x0) / L, (z1 - z0) / L

    def seg(mat, a, b, t, off=0.0, y=-.45, **kw):
        """A length of the pencil from a to b along it, t thick, `off` above its middle."""
        low, high = off - t / 2, off + t / 2          # a tight box, so that the pencil can reach the plot's edge
        xs = [x0 + ux * s - uz * o for s in (a, b) for o in (low, high)]
        zs = [z0 + uz * s + ux * o for s in (a, b) for o in (low, high)]
        foot, side = ux * x0 + uz * z0, ux * z0 - uz * x0
        k.poly(mat, [((ux, 0, uz), foot + b), ((-ux, 0, -uz), -foot - a), ((-uz, 0, ux), side + high), ((uz, 0, -ux), -side - low),
                     ((0, -1, 0), -y), ((0, 1, 0), y + .3)], (min(xs), y, min(zs)), (max(xs), y + .3, max(zs)), **kw)

    for i, t in enumerate((.18, .3)):                      # the red point
        seg("red", i * .16, (i + 1) * .16, t, colour="#e2604f")
    for i, t in enumerate((.38, .5, .62, .74, .86)):       # the pale cone
        seg("cream", .32 + i * .13, .32 + (i + 1) * .13, t)
    seg("red", .97, 2.45, .94, colour="#e2604f")
    seg("pink", .97, 2.45, .27, .32, -.47, colour="#f08a78")     # the body's three faces
    seg("red", .97, 2.45, .27, -.34, -.47, colour="#9e3040")
    seg("metal", 2.45, 2.7, 1.0)
    seg("pink", 2.7, 2.95, .94)
    seg("pink", 2.95, 3.06, .66)
