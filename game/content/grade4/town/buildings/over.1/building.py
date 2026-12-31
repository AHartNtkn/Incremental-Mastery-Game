"""Make a line plot: the survey office, whose great ruler is a number line, with an X stacked over a number for every one counted."""

XS = (-3.2, -1.6, 0, 1.6, 3.2)      # where the numbers 1 to 5 are written
COUNTS = (2, 3, 4, 3, 1)


def draw(k):
    # the office under the ruler
    k.box("blue", 0, 0, 0, 8, 3, 2.6)
    k.door(0, 0, w=1.2, h=1.8, mat="red")
    k.windows((-2.05, 2.05), 0, .8, 1.1, 1)
    # the ruler that roofs it: a number line, marked over each number and halfway between
    k.box("yellow", 0, -.35, 2.6, 9, 3.5, 1.55, colour="#f9cc69", text="1 2 3 4 5", ink="black", letter=2)
    k.box("yellow", 0, -.35, 4.15, 9, 3.5, .85, colour="#f9cc69")
    k.box("black", 0, -.45, 4.65, 8.1, .06, .15)
    for i in range(11):
        x = -4 + i * .8
        k.box("black", x, -.46, 4.45 if i % 2 else 4.35, .12, .06, .25 if i % 2 else .35)
    # one block with an X for every one counted
    for x, n in zip(XS, COUNTS):
        for i in range(n):
            z = 5.0 + i * 1.3
            k.box("white", x, .1, z, 1.3, 1.1, 1.17, text="x", ink="red", letter=2)
            k.box("metal", x, .07, z + 1.17, 1.3, 1.16, .13)
        k.pyramid("red", x, 0, z + 1.3, 1.46, 1.3, .7)
    # the next one, coming on a handcart to be stacked
    k.box("lightwood", 3.55, -1.05, .35, 1.7, .9, .25)
    for x in (3.1, 4.0):
        k.disc("black", x, -1.17, .32, .32, .12)
        k.disc("brass", x, -1.19, .32, .12, .1)
    k.leaning("wood", 4.3, .5, 4.6, 1.3, -.7, .17, .15)
    k.box("white", 3.4, -.95, .6, 1.15, .8, 1.05, text="x", ink="red", letter=2)
    # what was measured: pencils of different lengths, in their tub
    for x, h, mat in ((-4.05, 1.7, "green"), (-3.6, 2.3, "yellow"), (-3.15, 1.2, "red")):
        k.pencil(x, -.7, .3, h, mat, .21)
    k.cyl("metal", -3.6, -.75, 0, .72, .7)
