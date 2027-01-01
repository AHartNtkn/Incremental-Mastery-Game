"""A beanstalk up the right-hand corner."""


def draw(k):
    k.cyl("pine", 4.62, -.2, 0, .14, 4.3)
    for i in range(9):
        s = 1 if i % 2 else -1
        k.ball("lightleaf" if i % 2 else "leaf", 4.62 + s * .08, -.3, .35 + i * .5, .3)
    for x, z in ((4.74, 1.1), (4.45, 2.1), (4.74, 3.1), (4.45, 4.1)):
        k.ball("red", x, -.58, z, .18)
    k.ball("lightleaf", 4.62, -.2, 4.6, .28)
