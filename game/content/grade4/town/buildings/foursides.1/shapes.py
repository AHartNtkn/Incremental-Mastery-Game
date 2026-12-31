"""What the shape post house's drawings share: the four shapes, their slots and blocks, and the measures of the house."""
import math

H = 8.8                        # the tower's wall
SQUARE, RHOMBUS = 3.8, 6.9     # the heights of the tower's two slots
WING, WING_Z = 2.55, 2.3       # where a wing's slot is

SHAPES = {"square": [(-8, -8), (8, -8), (8, 8), (-8, 8)],
          "rhombus": [(0, -10), (10, 0), (0, 10), (-10, 0)],
          "trapezoid": [(-13, -8), (13, -8), (6, 8), (-6, 8)],
          "parallelogram": [(-13, -8), (6, -8), (13, 8), (-6, 8)]}


def shape(name, x, z, s=1.0):
    """The corners of a shape about (x, z), its sizes in pixels."""
    return [(x + a * s / 10, z + b * s / 7) for a, b in SHAPES[name]]


def prism(k, mat, pts, y0, y1, **kw):
    """Corners in the front plane, counter-clockwise, as (x, z), pushed from y0 back to y1."""
    planes = [((0, -1, 0), -y0), ((0, 1, 0), y1)]
    for (ax, az), (bx, bz) in zip(pts, pts[1:] + pts[:1]):
        dx, dz = bx - ax, bz - az
        l = math.hypot(dx, dz)
        planes.append(((dz / l, 0, -dx / l), (dz * ax - dx * az) / l))
    xs, zs = [p[0] for p in pts], [p[1] for p in pts]
    k.poly(mat, planes, (min(xs), y0, min(zs)), (max(xs), y1, max(zs)), **kw)


def tile(k, mat, pts, h, **kw):
    """Lying flat: corners on the ground as (x, y), counter-clockwise."""
    planes = [((0, 0, -1), 0), ((0, 0, 1), h)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
        dx, dy = bx - ax, by - ay
        l = math.hypot(dx, dy)
        planes.append(((dy / l, -dx / l, 0), (dy * ax - dx * ay) / l))
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    k.poly(mat, planes, (min(xs), min(ys), 0), (max(xs), max(ys), h), **kw)


def slot(k, name, x, z, rim="cream", rs=1.15, s=.92, nearer=0):
    """`nearer`: an upgrade's slot over the first day's stands a hair before it."""
    """A rim round a deep hole: its floor catches the light below and to the right."""
    prism(k, rim, shape(name, x, z, rs), -.14 - nearer, 0)
    prism(k, "darkwood", shape(name, x, z, s), -.16 - nearer, -.14)
    prism(k, "black", shape(name, x - .12, z + .17, s * .84), -.18 - nearer, -.16)


def face(k, x, y, z):
    """Two eyes, a smile and two rosy cheeks on a block's front, at y."""
    for side in (-1, 1):
        k.box("black", x + side * .3, y - .03, z + .05, .2, .03, .3, no_shadow=True)
        k.box("pink", x + side * .55, y - .03, z - .25, .2, .03, .15, no_shadow=True)
        k.box("black", x + side * .2, y - .03, z - .22, .1, .03, .15, no_shadow=True)
    k.box("black", x, y - .03, z - .37, .3, .03, .15, no_shadow=True)


def rounded(k, mat, x, z, w, h, y0, y1):
    """A toy's lid: flat below, its shoulders rounded."""
    half = w / 2
    prism(k, mat, [(x - half, z), (x + half, z), (x + half, z + h * .4), (x + half - .2, z + h * .72), (x + half - .6, z + h * .93), (x + half - 1.0, z + h),
                   (x - half + 1.0, z + h), (x - half + .6, z + h * .93), (x - half + .2, z + h * .72), (x - half, z + h * .4)], y0, y1)
