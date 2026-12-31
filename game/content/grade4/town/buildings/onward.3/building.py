"""Try the next prime on both: the pencil archery lodge. Two pencil arrows fly together past the little targets to the next
one, and the dots under each say which number it is: two, three, five, and on the great wing, seven."""
import math

# Each target: its middle from left to right, its radius, its lowest point, and the dots under it.
TARGETS = {2: (-3.0, .52, 3.28), 3: (-1.75, .66, 3.28), 5: (-.05, 1.02, 5.35), 7: (2.55, 1.36, 5.25)}
Y = .25                       # where the tall targets stand on the roof
AT = {2: -.05, 3: -.05, 5: Y, 7: Y}      # the two little ones sit at its front edge, under the arrows' way
LEFT, SPLIT, RIGHT = -3.7, 1.2, 3.8     # the first day's lodge runs from LEFT to SPLIT; the great wing on to RIGHT


def flat(k, mat, points, y, d=.3, **kw):
    """A flat shape seen from the front: the convex outline `points` of (x, z), standing at y."""
    cx, cz = (sum(p[i] for p in points) / len(points) for i in (0, 1))
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for (ax, az), (bx, bz) in zip(points, points[1:] + points[:1]):
        length = math.hypot(bx - ax, bz - az)
        nx, nz = (bz - az) / length, (ax - bx) / length
        far = nx * ax + nz * az
        if nx * cx + nz * cz > far:
            nx, nz, far = -nx, -nz, -far
        planes.append(((nx, 0, nz), far))
    xs, zs = [p[0] for p in points], [p[1] for p in points]
    k.poly(mat, planes, (min(xs), y, min(zs)), (max(xs), y + d, max(zs)), **kw)


def arrow(k, x0, z0, x1, z1):
    """A pencil arrow from its tail to its point: blue feathers, yellow shaft, a broad black head."""
    y = Y - .6
    length = math.hypot(x1 - x0, z1 - z0)
    ux, uz = (x1 - x0) / length, (z1 - z0) / length
    def at(along, side):
        return (x0 + ux * along - uz * side, z0 + uz * along + ux * side)
    flat(k, "yellow", [at(.2, .17), at(length - .7, .17), at(length - .7, -.17), at(.2, -.17)], y)
    flat(k, "black", [at(length - .85, .52), at(length + .05, .03), at(length + .05, -.03), at(length - .85, -.52)], y - .04)
    for side in (1, -1):
        flat(k, "blue", [at(0, .55 * side), at(.5, .55 * side), at(1.0, .1 * side), at(.4, .1 * side)], y - .03)


def post(k, n):
    x, r, foot = TARGETS[n]
    if n > 3:
        k.box("darkwood", x, Y + .3, 3.2, .3, .25, foot + r - 3.2)


def boss(k, n):
    """A target still in its bare straw."""
    x, r, foot = TARGETS[n]
    post(k, n)
    for i, (f, mat) in enumerate(((1.0, "wheat"), (.66, "card"), (.48, "wheat"), (.22, "red"))):
        k.disc(mat, x, AT[n] - .01 * i, foot + r, r * f, .4, no_shadow=i > 0)


def rings(k, n):
    x, r, foot = TARGETS[n]
    for i, (f, mat) in enumerate(((1.0, "red"), (.72, "white"), (.46, "red"), (.21, "yellow"))):
        k.disc(mat, x, AT[n] - .04 - .01 * i, foot + r, r * f - .05, .4, no_shadow=True)


def dots(k, n, y):
    x = TARGETS[n][0]
    for i in range(n):
        k.box("navy", x + (i - (n - 1) / 2) * .34, y, 2.6, .2, .06, .4)


def draw(k):
    middle, wide = (LEFT + SPLIT) / 2, SPLIT - LEFT
    k.box("lightwood", middle, 0, 0, wide, 1.5, 2.4)
    k.box("wood", middle, -.15, 2.35, wide, 1.8, .85)
    k.door(0, 0, 0)
    k.box("darkwood", 0, -.55, 1.95, 1.7, .5, .25)      # a plain hood over the door
    k.window(-2.35, 0, .65, 1.4, 1.1)
    for n in (2, 3, 5):
        boss(k, n)
    arrow(k, -3.55, 8.0, -1.0, 7.05)          # both, on their way to the third
    arrow(k, -3.55, 6.35, -1.0, 5.4)
    k.box("darkwood", -2.8, Y + .2, 3.2, .26, .25, 4.3)   # the rest they are shot from
