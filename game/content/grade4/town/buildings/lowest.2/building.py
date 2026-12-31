"""Lowest terms: a pencil castle of three floors, 8 of 12 red, then 4 of 6, then 2 of 3, which nothing more comes off."""
import math


def draw(k):
    def shaving(mat, x, y, z, r, start, sweep, upright=False):
        """Off a sharpener: a thin fan of wood, open on one side, its pencil's paint scalloped round the edge."""
        def dab(colour, q, a, size, lift):
            u, v = q * math.cos(a), q * math.sin(a)
            if upright:
                k.ball(colour, x + u, y - lift, z + v, size)
            else:
                k.ball(colour, x + u, y + v, z + lift, size)

        for i in range(41):
            a = math.radians(start + sweep * i / 40)
            for j, q in enumerate((.3, .5, .7)):
                dab("lightwood" if i % 8 < 2 else "bread", q * r, a, .17 * r, .04 + .02 * j)
        for i in range(8):
            for t in (.25, .5, .75):
                dab(mat, r * (.86 + .09 * math.sin(math.pi * t)), math.radians(start + sweep * (i + t) / 8), .14 * r, .14)

    def crown(red, all_, y, z):
        for i in range(all_):
            k.pencil((i - (all_ - 1) / 2) * .74, y, z, 2.3, "red" if i < red else "yellow", .31)

    def floor(w, y, z, h):
        k.box("blue", 0, y, z, w, 4.2 - y, h)
        k.box("cream", 0, y - .1, z + h - .25, w + .2, 4.3 - y, .25)

    floor(9.1, 0, 0, 2.6)
    floor(5.0, 1.5, 2.6, 2.4)
    floor(2.8, 2.9, 5.0, 2.2)
    crown(8, 12, .5, 2.6)
    crown(4, 6, 2.0, 5.0)
    crown(2, 3, 3.4, 7.2)
    k.door(0, 0, w=1.3, h=1.8, mat="red")
    k.windows((-3.1, -1.7, 1.7, 3.1), 0, .7, .8, 1.1)
    shaving("red", 0, -.22, 2.02, .98, 0, 180, True)
    shaving("red", -3.45, 2.6, 2.75, 1.05, 60, 285)
    shaving("yellow", 3.5, 2.6, 2.8, 1.05, -165, 285)
    k.flag(0, 3.9, 7.2, "red", 3.3)
