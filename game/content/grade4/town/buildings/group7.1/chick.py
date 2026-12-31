"""The egg left over has hatched: a big yellow chick sitting in the bottom half of its shell."""


def draw(k):
    k.at(0, 0, .5)
    k.cyl("white", 0, 1.3, 3.3, 1.2, .9)
    for i in range(-2, 3):
        a = i * .46
        k.cone("white", a, 1.3 - (1.44 - a * a) ** .5 + .18, 4.1, .26, 0, .55)
    k.ball("yellow", 0, 1.35, 4.55, 1.08)
    k.ball("yellow", 0, 1.1, 5.65, 1.05)
    k.ball("yellow", .1, 1.1, 6.7, .24, 1.5)
    for a in (-.44, .44):
        k.ball("black", a, .12, 5.85, .19, 1.2, no_shadow=True)
    k.box("orange", 0, -.12, 5.15, .56, .35, .36)
    for a in (-1.04, 1.04):
        k.ball("yellow", a, .8, 4.8, .38, .9)
