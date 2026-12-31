"""The straight slide, painted sunny yellow."""
U = 1.4                               # one flowerpot's height
XS = (2.1, 3.2, 4.3, 5.4)               # the stacks, from the tower outward
TOP = 4 * U


def straight():
    """Down the left stacks in one even line."""
    return [(-1.7, TOP), (-2.1, TOP), (-5.4, U), (-5.77, .93)]


def swoop():
    """Down the right stacks, halving from each to the next, and a flick up at the end."""
    pts = [(1.7, TOP), (2.1, TOP)]
    pts += [(2.1 + 1.1 * i / 8, TOP * 2 ** (-i / 8)) for i in range(1, 25)]
    return pts + [(5.6, .74), (5.72, .95), (5.82, 1.18)]


def bars(k, mat, pts, lift, y, thick, depth):
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        if x1 < x0:
            x0, z0, x1, z1 = x1, z1, x0, z0
        k.leaning(mat, x0, z0 + lift, x1, z1 + lift, y, thick, depth, no_shadow=True)


def draw(k):
    bars(k, "yellow", straight(), .47, -.04, .36, 1.04)
    bars(k, "teal", straight(), .34, -.1, .18, .1)
    bars(k, "teal", straight(), .83, .94, .34, .2)
