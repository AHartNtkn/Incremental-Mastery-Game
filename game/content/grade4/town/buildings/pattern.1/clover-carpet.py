"""A soft carpet of clover over the toadstools' bed."""


def draw(k):
    k.box("lightleaf", -1.6, .45, 3.2, 6.4, 1.95, .06)
    for i in range(24):
        x, y = -4.6 + (i * 1.37) % 6.0, .65 + (i * .73) % 1.5
        k.ball("leaf", x, y, 3.26, .13)
