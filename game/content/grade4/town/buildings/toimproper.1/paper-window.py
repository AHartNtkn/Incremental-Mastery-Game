"""A wide paper window, lit from inside."""


def draw(k):
    k.box("darkwood", 2.45, -.16, .95, 1.7, .14, 1.1)
    k.box("lamp", 2.45, -.22, 1.05, 1.46, .1, .9)
    for dx in (-.36, .36):
        k.box("darkwood", 2.45 + dx, -.27, 1.05, .1, .06, .9)
    k.box("darkwood", 2.45, -.27, 1.43, 1.46, .06, .1)
