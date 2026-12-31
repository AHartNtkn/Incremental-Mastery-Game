"""A small square garden inside its hedge."""


def draw(k):
    k.on_ground(lambda: k.box("grass", 0, 0, 0, 7, 4.6, .06))
    for x0, x1, y in ((-3.4, -1, .1), (1, 3.4, .1), (-3.4, 3.4, 4.2)):
        n = round((x1 - x0) / .6)
        for i in range(n + 1):
            k.bush(x0 + i * (x1 - x0) / n, y, r=.42)
    for side in (-1, 1):
        for i in range(1, 6):
            k.bush(side * 3.4, .1 + i * .68, r=.42)
        k.flowers(side * 1.9, 1.5, w=1.7)
    k.tree(0, 2.8, size=.9)
