"""The great scoop: a deep bucket with a thick back and big teeth, holding all fifteen blocks."""
ORANGE = "#ff9a1f"


def shape(k, mat, pts, y, d, **kw):
    """A flat shape, its corners anticlockwise as we see them."""
    n = len(pts)
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for i in range(n):
        (ax, az), (bx, bz) = pts[i], pts[(i + 1) % n]
        nx, nz = bz - az, ax - bx
        l = (nx * nx + nz * nz) ** .5
        planes.append(((nx / l, 0, nz / l), (nx * ax + nz * az) / l))
    xs, zs = [p[0] for p in pts], [p[1] for p in pts]
    k.poly(mat, planes, (min(xs), y, min(zs)), (max(xs), y + d, max(zs)), **kw)


def draw(k):
    # the belly: a lip at the left, a deep heel at the right
    shape(k, "yellow", [(1.0, 3.35), (1.05, 2.8), (3.0, 1.9), (4.25, 1.65), (4.8, 2.15), (4.99, 3.35)], -.66, .95, colour=ORANGE)
    # the back, rising behind the blocks to the arm
    shape(k, "yellow", [(4.83, 3.35), (4.99, 3.35), (4.99, 5.5), (4.83, 5.95)], -.62, .8, colour=ORANGE)
    k.box("metal", 2.99, -.7, 3.1, 4.0, .05, .28)
    # three great teeth along the lip and under it
    shape(k, "cream", [(1.15, 3.55), (.12, 2.95), (1.15, 2.6)], -.76, .25)
    for x, z in ((1.55, 2.6), (2.45, 2.18)):
        shape(k, "cream", [(x - .48, z + .3), (x - .55, z - .7), (x + .45, z - .2)], -.76, .25)
