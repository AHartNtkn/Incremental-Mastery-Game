"""How many times it fits: a tall chest of same-sized drawers, one open with three balls in it, under a great cup of pencils."""


def closed(k, z):
    k.box("cream", 0, -.14, z, 3.2, .14, .92)
    for i, mat in enumerate(("red", "yellow", "blue")):
        k.disc(mat, (i - 1) * .75, -.2, z + .52, .23, .06)
    k.box("brass", 0, -.22, z + .04, .9, .08, .2)


def draw(k):
    k.box("teal", 0, 0, 0, 4.1, 3.6, 7.6)
    k.box("cream", 0, -.06, 0, 4.16, .1, .3)
    k.box("lightwood", 0, -.3, 7.6, 4.6, 4.1, .35)
    closed(k, 3.05)
    closed(k, 6.65)
    z = 4.85
    k.box("black", 0, -.26, z - .05, 3.3, .05, 1.0)
    k.box("darkwood", 0, -.9, z, 3.1, .7, .2)
    for side in (-1, 1):
        k.box("lightwood", side * 1.55, -.9, z, .2, .7, .8)
    for i, mat in enumerate(("red", "yellow", "blue")):
        k.ball(mat, (i - 1) * .94, -.48, z + .78, .43)
    k.box("cream", 0, -1.08, z, 3.2, .2, .8)
    k.box("brass", 0, -1.24, z + .28, .9, .18, .24)
    k.door(0, 0, w=1.3, h=1.7)
    k.cyl("purple", 0, 1.4, 7.95, 1.0, 1.3)
    k.cyl("cream", 0, 1.4, 9.25, 1.08, .18)
    k.cyl("black", 0, 1.4, 9.43, .8, .03, no_shadow=True)
    for x, y, h, mat in ((-.55, 1.2, 2.3, "red"), (.02, 1.6, 2.7, "yellow"), (.57, 1.15, 2.0, "blue")):
        k.pencil(x, y, 8.8, h, mat, .28)
