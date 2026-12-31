"""The second row's cabbages grown fat."""

C = 1.3


def draw(k):
    for i in range(4):
        x = (i - 1.5) * C
        k.ball("lightleaf", x, 1.7, 3.75, .54, .82)
        k.ball("leaf", x, 1.5, 3.92, .26)
