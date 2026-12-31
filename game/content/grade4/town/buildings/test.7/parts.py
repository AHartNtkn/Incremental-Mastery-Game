"""What the gumball lab's pieces share: where the octopus, its arms and its jars are, and how paint is laid round other things.
A place on the picture is (x, v): x to the right and v the height as we see it, which is z + y."""
import math

H = (0, 1.2, 6.5)     # the middle of its head
R = 2.0
C = .7071
PIXEL = .14142        # a row of the picture, in v
HALF = 3.0            # the walls' half width
PORT = (1.8, 1.5, .85)             # the portholes: x either side, v, radius
ARCH = (2.0, 1.15)                 # over the door: v where its round top begins, and its radius

ARMS = [  # the jar's place (x, v, y), and the arm's way to it
    ((3.0, 8.1, 1.8), ((1.3, 6.5), (2.0, 5.6), (3.1, 6.0), (2.9, 7.4))),
    ((4.05, 6.2, .6), ((1.3, 6.1), (2.2, 4.9), (3.2, 5.1), (3.8, 5.7))),
    ((4.05, 3.7, -.3), ((1.1, 5.8), (2.4, 4.6), (2.8, 3.3), (3.7, 3.3))),
    ((4.05, 1.2, -.9), ((.8, 5.6), (2.6, 4.4), (2.8, .6), (3.7, .9))),
]


def along(side, jar, pts, t):
    """The arm's middle at t, from the head (0) to its tip (1): x, v, y and how thick."""
    s = 1 - t
    x, v = (s ** 3 * pts[0][i] + 3 * s * s * t * pts[1][i] + 3 * s * t * t * pts[2][i] + t ** 3 * pts[3][i] for i in (0, 1))
    return side * x, v, .6 + (jar[2] + .15 - .6) * min(1, 1.6 * t), .42 + (.27 - .42) * t


def face(k, mat, dx, dv, r, out=0.0):
    """A ball on the head's near side, dx right and dv up of its middle as we see it."""
    d = max(0, R * R - dx * dx - dv * dv) ** .5 + out
    k.ball(mat, H[0] + dx, H[1] + C * (dv - d), H[2] + C * (dv + d), r, no_shadow=True)


def paint(k, mat, inside, x0, x1, v0, v1, z=None, y=-.02):
    """Paints the pixels whose (x, v) `inside` accepts: on the wall at y, or, given z, flat on a roof at that height."""
    row = int(round(v0 / PIXEL))
    while (row + .5) * PIXEL < v1:
        v = (row + .5) * PIXEL
        start = None
        for col in range(int(round(x0 * 10)), int(round(x1 * 10)) + 1):
            on = col < round(x1 * 10) and inside((col + .5) / 10, v)
            if on and start is None:
                start = col
            if not on and start is not None:
                mid, w = (start + col) / 20, (col - start) / 10
                if z is None:
                    k.box(mat, mid, y, row * PIXEL - y, w, .02, PIXEL, no_shadow=True)
                else:
                    k.box(mat, mid, v - z - PIXEL / 2, z - .02, w, PIXEL, .02, no_shadow=True)
                start = None
        row += 1


def wave(x):
    """The top of the sea stripe at x."""
    return .6 + .2 * math.sin(x * 4.2)


def doorway(x, v):
    """The round-topped place for the front door and its shell."""
    return (abs(x) < ARCH[1] and v < ARCH[0]) or math.hypot(x, v - ARCH[0]) < ARCH[1]


def porthole(x, v, more=0.0):
    return min(math.hypot(abs(x) - PORT[0], v - d - PORT[1]) for d in (0, .14)) < PORT[2] + more


def jar_room(x, v):
    """Where a jar or the grip on it will be."""
    for (jx, jv, _), _pts in ARMS:
        if math.hypot(abs(x) - jx, v - jv) < 1.2 or math.hypot(abs(x) - (jx - .62), v - (jv - .9)) < .55:
            return True
    return False
