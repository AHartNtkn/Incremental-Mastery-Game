"""Flowering vines climbing both sides of the pot."""


def draw(k):
    for side in (-1, 1):
        for i in range(5):
            z = 2.1 + i * .19
            k.ball("lightleaf" if i % 2 else "lettuce", side * (1.76 + (.22 if i % 2 else 0)), -.06, z, .32)
        for x, z in ((1.82, 2.3), (1.98, 2.8)):
            k.ball("pink", side * x, -.5, z, .18)
