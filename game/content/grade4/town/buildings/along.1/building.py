"""The Times-Three Nursery: a great watering can waters along the roof, three streams at a time, over crates that hold 243."""
import math


def draw(k):
    k.box("lamp", 0, 0, 0, 6.4, 3.4, 4.6)
    k.box("lightwood", 0, -.08, 4.6, 6.5, 3.56, .35)
    k.door(-2.1, 0, 0, 1.5, 2.3)
    # the number to be multiplied: a seed crate to each digit
    for x, n in zip((-.4, .95, 2.3), "243"):
        k.box("wood", x, -.35, 2.85, 1.2, .35, 1.5)
        k.box("white", x, -.43, 2.89, 1.0, .1, 1.42, text=n, ink="black", letter=2)
        for dx in (-.35, 0, .35):
            k.ball("lightleaf", x + dx, -.2, 4.38, .13)
    # the can, on its rail
    y, base = 2.0, 5.2
    k.box("metal", 0, y - .7, 4.95, 6.3, .14, .2)
    for x in (0, 1.8):
        k.disc("brass", x, y - 1.25, base, .36, .3)
        k.disc("black", x, y - 1.3, base, .13, .1)
    k.cyl("teal", .9, y, base, 1.45, 2.5)
    k.cyl("teal", .9, y, base + 2.5, 1.55, .22)
    k.cyl("navy", .9, y, base + 2.72, 1.1, .02)
    for i in range(36):
        a = math.pi * i / 35
        k.ball("teal", 2.1 + .9 * math.sin(a), y, base + .5 + (1 - math.cos(a)), .24)
    k.box("white", .9, y - 1.6, base + .85, 1.7, .12, 1.45, text="x3", ink="black", letter=2)
    # the spout and its great yellow rose
    k.leaning("teal", -.3, base + .6, -2.65, base + 1.5, y - .8, .6, .5)
    k.cone("yellow", -2.75, y - .9, base + .9, .82, .3, .85)
    k.cyl("brass", -2.75, y - .9, base + .72, .86, .2)
    # three fat streams: times three
    for end, rise in ((-3.9, .3), (-2.75, .05), (-1.6, .3)):
        start = -2.75 + (end + 2.75) * .4
        for i in range(14):
            t = i / 13
            k.ball("white" if i % 3 == 0 else "bluechalk", start + (end - start) * t, .7 - .8 * t, base + .6 - (base + .6 - 5.05) * t + 4 * rise * t * (1 - t), .21, no_shadow=True)
