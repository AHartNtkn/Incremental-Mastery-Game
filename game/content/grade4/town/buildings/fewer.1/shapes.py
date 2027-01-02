"""The strength hall's measures and parts, shared by the first day and its twelve upgrades."""

GOLD, LIGHT, NIGHT, BRIGHT = "#ffff70", "#ffef7a", "#4d2b73", "#ffffff"
FOOT, STEP = 2.6, 2 / 3          # nine steps: eight lights, and the puck on the ninth
PUCK = FOOT + 8 * STEP
SIDES = (-1, 1)
WINDOW = dict(x=2.2, z=.85, w=1.0, h=1.25)


def cells(k, colour, y):
    for i in range(8):
        k.box("yellow", 0, y, FOOT + i * STEP + .2, 1.3, .03, STEP - .2, colour=colour, no_shadow=True)


def roof(k, side):
    """A pointed striped tent top with a golden knob."""
    c, half, high, z = side * 2.15, 1.05, 1.6, 3.1
    n = (high * high + half * half) ** .5
    for i in range(5):
        left, right = c - half + i * .42, c - half + (i + 1) * .42
        k.poly("cream" if i % 2 else "purple", [((high / n, 0, half / n), (high * (c + half) + half * z) / n), ((-high / n, 0, half / n), (-high * (c - half) + half * z) / n),
                                                ((-1, 0, 0), -left), ((1, 0, 0), right), ((0, -1, 0), -.05), ((0, 1, 0), 2.45), ((0, 0, -1), -z)],
               (left, .05, z), (right, 2.45, z + high))
    k.ball("brass", c, 2.3, z + high + .2, .3, colour=GOLD)


def bell(k, z, r, **kw):
    """A round dome on a flared lip, with a shine on it."""
    k.cyl("brass", 0, .95, z, r * 1.3, .22, **kw)
    k.ball("brass", 0, .95, z + .2 + r * .5, r, **kw)
    k.ball("brass", 0, .95, z + .2 + r * 1.55, r * .26, **kw)
    k.ball("white", -r * .42, .95 - r * .85, z + .2 + r * .85, r * .24, colour=BRIGHT, **kw)


def star(k, x, y, z, r=.3):
    k.box("yellow", x, y, z - r / 3, 2 * r, .04, r * .66, colour=GOLD, no_shadow=True)
    k.box("yellow", x, y - .01, z - r, r * .66, .04, 2 * r, colour=GOLD, no_shadow=True)
