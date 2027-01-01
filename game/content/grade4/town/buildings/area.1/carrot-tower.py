"""A little tower at the left, crowned by a great carrot."""


def draw(k):
    k.box("blue", -3.37, 2.7, 3.0, 1.25, 1.6, 2.0)
    k.box("cream", -3.37, 2.65, 4.85, 1.35, 1.7, .18)
    k.window(-3.37, 2.7, 3.75, .6, .7)
    k.cone("orange", -3.37, 3.4, 5.03, .68, .2, 2.5)
    for z, r in ((5.6, .59), (6.3, .45), (6.95, .32)):
        k.box("crust", -3.55, 3.4 - r - .03, z, .4, .1, .12)
    for dx, dz in ((-.72, .9), (0, 1.35), (.72, .9)):
        k.leaning("lightleaf" if not dx else "leaf", -3.37, 7.45, -3.37 + dx, 7.45 + dz, 3.3, .36, .2)
