"""How many times it fits: a chest of same-sized drawers, one pulled out to count what went in."""


def draw(k):
    k.box("teal", 0, 0, 0, 5.6, 3.6, 7.8)
    k.box("lightwood", 0, -.15, 7.8, 6, 3.9, .4)
    for j in range(4):
        z = 1.95 + j * 1.45
        for side in (-1, 1):
            out = .9 if (j, side) == (1, 1) else 0
            x = side * 1.32
            k.box("cream", x, -.14 - out, z, 2.4, .2 + out, 1.2)
            k.box("brass", x, -.32 - out, z + .5, .7, .2, .2)
            if out:
                k.box("darkwood", x, -.98, z + 1.12, 2.1, .8, .1)
                for i, mat in enumerate(("red", "yellow", "blue")):
                    k.ball(mat, x - .65 + i * .65, -.6, z + 1.35, .3)
    k.door(0, 0, w=1.4, h=1.55)
    k.windows((-2, 2), 0, .45, .7, .8)
    k.cyl("purple", -1.6, 1.8, 8.2, .75, 1.3)
    for x, h, mat in ((-1.95, 2.6, "red"), (-1.55, 3, "yellow"), (-1.2, 2.4, "blue")):
        k.pencil(x, 1.8, 8.7, h, mat, .19)
    k.box("yellow", 1.2, 1, 8.2, 1.9, 1.7, .75)
    k.box("cream", 1.2, .95, 8.45, 1.92, 1.8, .2)
