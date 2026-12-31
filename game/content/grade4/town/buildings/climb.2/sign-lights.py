"""Little lamps along the tops of both numbers."""


def draw(k):
    for x, h in ((-4.8, 3.4), (4.85, 1.0)):
        k.box("darkwood", x, .06, h + 2.5, 2.3, .3, .12)
        for i in range(4):
            k.ball("lamp" if i % 2 else "pink", x - .84 + i * .56, .15, h + 2.86, .27)
