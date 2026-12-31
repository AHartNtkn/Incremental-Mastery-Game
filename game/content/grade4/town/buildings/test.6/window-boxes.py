"""Flower boxes under the two windows."""


def draw(k):
    for x in (-1.55, 1.55):
        k.box("darkwood", x, -.34, .2, 1.1, .24, .28)
        for i, dx in enumerate((-.36, 0, .36)):
            k.ball("lightleaf", x + dx + .18, -.3, .46, .13)
            k.ball("yellow" if i != 1 else "pink", x + dx, -.34, .6, .18)
