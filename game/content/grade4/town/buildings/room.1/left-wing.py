"""A little chest joins on the left, purple-roofed."""


def draw(k):
    x = -1 * 3.05
    k.box("teal", x, .4, 0, 1.84, 3, 4.9)
    k.box("cream", x, .34, 0, 1.86, .1, .3)
    k.box("lightwood", x, .2, 4.9, 1.9, 3.3, .35)
    k.pyramid("purple", x, .3, 5.25, 1.84, 3.1, 1.7)
    k.ball("brass", x, 1.85, 6.95, .28)
    k.window(x, .4, .65, .8, 1)
    for j in range(2):
        z = 2.3 + j * 1.3
        k.box("cream", x, .26, z, 1.45, .2, 1.05)
        for i, mat in enumerate(("red", "yellow", "blue")):
            k.ball(mat, x + (i - 1) * .46, .14, z + .55, .22)
