"""Make a whole from parts: the orange shop. Five sixths of a giant orange slice stand on its roof and a hoist lets the
last sixth down into them. Its upgrades give it a wing for the slice already whole and a wing for the sixth left over."""
import math

H = 3.6          # the middle block's wall
W = 1.8          # half its width
SIDE = 2.8       # a wing's wall
R = 1.6          # an orange slice's radius
Y = .5           # where the slices stand
Z = H + .35 + R  # the middle slice's centre
LIFT = .75       # how far above its place the last sixth hangs
HOOK = Z + LIFT + R
RIND, PITH, FLESH = "#ff8a1c", "#ffffff", "#fff000"
POST = 1.5


def wedge(k, x, z, y, a0, a1, r=R, gap=.09, deep=.4):
    """A piece of an orange slice standing and facing us, between two angles (degrees, 0 right, 90 up)."""
    for rad, colour, dy, inner in ((r, RIND, 0, 0), (r - .26, PITH, -.05, 0), (r - .42, FLESH, -.1, gap)):
        a, b = math.radians(a0), math.radians(a1)
        planes = [((math.sin(a), 0, -math.cos(a)), math.sin(a) * x - math.cos(a) * z - inner),
                  ((-math.sin(b), 0, math.cos(b)), -math.sin(b) * x + math.cos(b) * z - inner)]
        n = max(2, int((a1 - a0) / 10))
        for i in range(n):
            m = a + (b - a) * (i + .5) / n
            c, s = math.cos(m), math.sin(m)
            planes.append(((c, 0, s), c * x + s * z + rad * math.cos((b - a) / n / 2)))
        planes += [((0, -1, 0), -(y + dy)), ((0, 1, 0), y + deep)]
        pts = [(0, 0)] + [(rad * math.cos(math.radians(a)), rad * math.sin(math.radians(a))) for a in range(int(a0), int(a1) + 1, 5)]
        xs, zs = [p[0] for p in pts], [p[1] for p in pts]
        k.poly("orange", planes, (x + min(xs), y + dy, z + min(zs)), (x + max(xs), y + deep, z + max(zs)), colour=colour)


def draw(k):
    k.box("green", 0, 0, 0, 2 * W, 3, H)
    k.box("cream", 0, -.15, H, 2 * W + .1, 3.15, .35)
    for i in range(6):
        if i != 1:
            wedge(k, 0, Z, Y, 60 * i, 60 * i + 60)
    wedge(k, 0, Z + LIFT, Y, 60, 120)
    k.box("darkwood", POST, .9, H + .35, .28, .3, HOOK + .2 - H - .35)
    k.box("darkwood", POST / 2, .55, HOOK - .05, POST + .3, .45, .28)
    k.door(0, 0, mat="door")
