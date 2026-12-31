"""Fraction to decimal: a ruler standing on end through a low wooden house, six of its ten tenths filled, the pointer reading 0.6."""

YELLOW = "#ffe13a"
Z0, T = 2.2, .8   # the ruler's zero, and one tenth


def draw(k):
    for s in (-1, 1):
        x = s * 2.9
        k.box("lightwood", x, 0, 0, 2.6, 2.0, 2.4)
        k.box("wood", x, -.08, 2.4, 2.7, 2.1, .22)
        k.window(x, 0, .55, .7, .75)

    # the ruler, standing through the middle of the house
    top = Z0 + 10 * T + .2
    k.box("yellow", 0, -.45, 0, 3.2, 1.2, top, colour=YELLOW)
    k.box("wood", 0, -.55, top, 3.3, 1.4, .25)
    k.door(0, -.45, w=1.3, h=1.7, mat="blue")
    # ten tenths in their channel: six filled red, four still empty
    k.box("darkwood", .7, -.5, Z0 - .08, 1.4, .1, 10 * T + .16)
    for i in range(10):
        k.box("red" if i < 6 else "white", .7, -.54, Z0 + i * T + .1, 1.1, .08, T - .2)
    for i in (0, 5, 10):
        k.box("darkwood", -1.55 + .45, -.52, Z0 + i * T - .07, .9, .08, .15)

    # the pointer at the top of the sixth tenth, and what it reads
    z = Z0 + 6 * T + .2
    k.box("red", .05, -.8, z, 3.5, .25, .35)
    k.sign("0.6", -2.9, -.75, 6.1, 2.4, 1.65, mat="white", letter=2)
