"""A splash pool each side of the door, a rubber duck in one and a swim ring in the other."""


def draw(k):
    def water():
        for s in (-1, 1):
            k.box("white", s * 2.8, -1.95, 0, 3.5, 1.45, .12)
            k.box("water", s * 2.8, -1.75, 0, 3.1, 1.05, .18)
    k.on_ground(water)
    for s in (-1, 1):
        for x in (3.5, 4.1):
            k.box("metal", s * x, -1.9, 0, .14, .14, .7)
        k.box("metal", s * 3.8, -1.9, .65, .74, .14, .14)
    k.ball("yellow", -2.3, -1.3, .38, .36)
    k.ball("yellow", -2.05, -1.4, .75, .25)
    k.box("orange", -1.8, -1.45, .65, .25, .15, .15)
    for i in range(12):
        import math
        a = i * math.pi / 6
        k.ball("red" if (i // 2) % 2 else "white", 2.3 + .5 * math.cos(a), -1.2 + .34 * math.sin(a), .25, .17)
