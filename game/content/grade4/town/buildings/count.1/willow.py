"""A weeping willow leaning over the back of the duck stream."""


def draw(k):
    k.cyl("wood", -3.35, 2.9, 0, .24, 3.0)
    k.ball("leaf", -3.25, 2.9, 3.15, .72)
    for dx, z, r, tall in ((-.45, 2.45, .24, 3.0), (.0, 2.35, .22, 2.6), (.45, 2.7, .24, 2.4)):
        k.ball("leaf", -3.25 + dx, 2.5, z, r, tall)
    k.ball("lightleaf", -3.45, 2.5, 3.25, .5)
    for dx, z in ((-.25, 2.7), (.25, 2.9)):
        k.ball("lightleaf", -3.25 + dx, 2.2, z, .14, 3.4)
