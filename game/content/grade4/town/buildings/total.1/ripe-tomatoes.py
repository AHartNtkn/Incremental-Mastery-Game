"""The first row's tomatoes grown ripe."""

C = 1.3


def draw(k):
    for i in range(4):
        x = -C + (i - 1.5) * C
        k.ball("red", x, .42, 3.55, .53, .82)
        k.box("leaf", x, .3, 3.9, .46, .26, .16)
