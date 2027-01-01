"""A picnic basket the ants live in: half a cake lay on the plate, two ants march off along the rim with a third of the cake between them, a sixth is left."""
import math

TOP = 3.0   # the lid, where the plate lies and the ants march


def slab(k, mat, x, y, z0, z1, r=1.7, a0=0, a1=60, **kw):
    """A slice of a round thing: its point at (x, y), from a0 to a1 degrees, between z0 and z1."""
    a0, a1 = math.radians(a0), math.radians(a1)
    step = (a1 - a0) / 4
    sides = [((math.sin(a0), -math.cos(a0), 0), 0), ((-math.sin(a1), math.cos(a1), 0), 0)]
    sides += [((math.cos(a0 + (i + .5) * step), math.sin(a0 + (i + .5) * step), 0), r * math.cos(step / 2)) for i in range(4)]
    xs = [x] + [x + r * math.cos(a0 + i * step) for i in range(5)]
    ys = [y] + [y + r * math.sin(a0 + i * step) for i in range(5)]
    planes = [(n, d + n[0] * x + n[1] * y) for n, d in sides] + [((0, 0, -1), -z0), ((0, 0, 1), z1)]
    k.poly(mat, planes, (min(xs), min(ys), z0), (max(xs), max(ys), z1), **kw)


def ant(k, x, y):
    """Side on, marching right: a big tail, a thin waist, a round head with feelers, three little legs, its slice on two more."""
    z = TOP
    for top, foot in ((-.25, -.55), (-.02, .0), (.2, .55)):
        k.leaning("black", x + top, z + .9, x + foot, z, y - .3, .16, .16)
    k.ball("black", x - .68, y, z + 1.0, .5, .92)
    k.ball("black", x - .02, y, z + .98, .25)
    k.ball("black", x + .62, y, z + 1.3, .47)
    k.ball("white", x + .74, y - .45, z + 1.42, .23)
    k.ball("black", x + .83, y - .68, z + 1.4, .11)
    for dx, lean in ((.55, .18), (.84, .24)):
        k.leaning("black", x + dx, z + 1.65, x + dx + lean, z + 2.0, y, .12, .12)
        k.ball("black", x + dx + lean, y, z + 2.01, .13)
    for dx in (-.55, .02):
        k.box("black", x + dx, y - .1, z + 1.2, .14, .14, 1.0)


def cake(k, x, y, z):
    """A sixth of a round cake: sponge, jam, sponge, icing."""
    for mat, lo, hi in (("cheese", 0, .28), ("red", .28, .5), ("cheese", .5, .7), ("white", .7, .92)):
        slab(k, mat, x, y, z + lo, z + hi)


def draw(k):
    # the basket: plain fawn wicker, wider at its rim than its foot
    lean = math.hypot(2.6, .25)
    k.poly("bread", [((-2.6 / lean, 0, -.25 / lean), (2.6 * 3.45) / lean), ((2.6 / lean, 0, -.25 / lean), (2.6 * 3.45) / lean),
                     ((0, -1, 0), 0), ((0, 1, 0), 2.8), ((0, 0, -1), 0), ((0, 0, 1), 2.6)],
           (-3.7, 0, 0), (3.7, 2.8, 2.6), colour="#d7ae76")
    k.box("crust", 0, -.2, 2.6, 7.6, 3.1, .4, colour="#a57c5f")
    k.box("bread", 0, 0, TOP - .1, 7.3, 2.75, .11, colour="#d7ae76")
    for i in range(101):                                        # the handle
        a = math.pi * i / 100
        k.ball("crust", -3.45 * math.cos(a), 2.85, TOP + 4.6 * math.sin(a) ** .8, .25)

    k.door(0, -.06, 0)
    for x in (-2.25, 2.25):
        k.window(x, -.1, 1.0, .7, .8)

    # the plate, with the one slice left
    k.cyl("white", -2.65, 1.4, TOP, 1.15, .14)
    cake(k, -3.5, .45, TOP + .14)

    for x in (-.1, 2.6):
        ant(k, x, .45)
        cake(k, x - .9, .4, TOP + 2.15)
