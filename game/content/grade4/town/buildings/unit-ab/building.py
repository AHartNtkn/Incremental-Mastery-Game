"""How many make one: the three-foot boot shop. Three great boots, heel to toe, stand on one yardstick. On the first day
they are plain brown leather on a pale shop; upgrades polish, lace and line them."""
import math

H = 2.9                       # the shop's walls
R = 1.5                       # the yardstick's height
TOP = H + R
BOOTS = (-3.6, -1.1, 1.4)     # each boot's heel; the first heel and the last toe are the yardstick's ends
Y = .2                        # the boots' fronts
D = .8


def upper(k, x0, mat, grow=0.0):
    """A boot's foot and leg in `mat`; `grow` puts a new coat over an old one."""
    y, z = Y - grow, TOP
    a, b = x0 + .02, x0 + 2.2
    z0, z1 = z + .55, z + 1.7 + grow
    w, h = 1.2, z1 - z0
    toe = [((math.sin(t), 0, math.cos(t)), math.sin(t) * (b - w) + math.cos(t) * z0 + math.hypot(w * math.sin(t), h * math.cos(t)))
           for t in (.25, .5, .75, 1.0, 1.25)]
    k.poly(mat, [((-1, 0, 0), -a), ((1, 0, 0), b), ((0, -1, 0), -y), ((0, 1, 0), Y + D), ((0, 0, -1), -z0), ((0, 0, 1), z1)] + toe,
           (a, y, z0), (b, Y + D, z1))
    k.box(mat, x0 + .55, y, z0, 1.06, D + grow, 3.0 - .55 + grow)


def trim(k, x0):
    """The leather that stays brown whatever colour the boot is: its tongue and its collar."""
    k.box("darkwood", x0 + .66, Y - .05, TOP + 1.15, .72, .05, 1.5)
    k.box("darkwood", x0 + .55, Y - .05, TOP + 2.7, 1.1, D + .05, .32)
    k.box("black", x0 + .55, Y + .1, TOP + 3.02, .76, D - .25, .02, no_shadow=True)   # the boot's mouth


def draw(k):
    # the shop, pale and plain
    k.box("bluechalk", 0, 0, 0, 6.8, 2.2, H)
    k.box("bluechalk", 0, .05, H, 7.2, 2.15, R)
    # the yardstick: a yard long, and marked in its three feet
    k.box("lamp", 0, -.3, H, 7.2, .35, R, colour="#ffd840")
    for x in (-1.2, 1.2):
        k.box("black", x, -.35, H, .2, .06, R)
    for x in (-2.4, 0, 2.4):                                                # and in half feet
        k.box("darkwood", x, -.33, TOP - .9, .2, .03, .9, no_shadow=True)
    # three boots, a foot each
    for x0 in BOOTS:
        k.box("darkwood", x0 + .42, Y - .06, TOP, .84, D + .1, .57)         # heel
        k.box("darkwood", x0 + 1.5, Y - .06, TOP + .18, 1.4, D + .1, .39)   # sole
        upper(k, x0, "crust")
        trim(k, x0)
    # door, a blank shop board over it, and two windows
    k.door(0, 0, 0, w=1.3, h=1.9)
    k.box("cream", 0, -.1, 2.0, 2.3, .1, .6)
    for x in (-2.35, 2.35):
        k.box("cream", x, -.06, .5, 1.9, .1, 1.7)
        k.box("window", x, -.12, .65, 1.6, .1, 1.4)
        k.box("cream", x, -.14, 1.3, 1.6, .02, .1)
