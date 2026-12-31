"""Make a line plot: the survey office, whose great ruler is a number line, with an X stacked over a number for every one counted."""

XS = (-3, -1.5, 0, 1.5, 3)      # where the numbers 1 to 5 are
COUNTS = (2, 3, 4, 2, 1)
ROOF = 4.3


def draw(k):
    # the office under the ruler
    k.box("blue", 0, 0, 0, 7.6, 3.2, 2.5)
    k.door(0, 0, w=1.2, h=1.8, mat="red")
    k.windows((-2.3, 2.3), 0, .8, 1.1, 1)
    # the ruler that roofs it: a number line, its numbers on the face and its marks along the top
    k.box("yellow", 0, -.15, 2.5, 8.8, 3.5, 1.8, colour="#f9cc69")
    for n, x in enumerate(XS, 1):
        k.box("yellow", x, -.19, 2.5, .8, .05, 1.8, colour="#f9cc69", text=str(n), letter=2)
    for i in range(17):
        x = -4 + i * .5
        long = (i - 2) % 3 == 0
        k.box("darkwood", x, -.12, ROOF, .12, .55 if long else .3, .04, no_shadow=True)
    # an X over its number for every one counted
    for x, n in zip(XS, COUNTS):
        for i in range(n):
            z = ROOF + i * 1.1
            k.box("metal", x, .45, z, .9, .5, .14)
            k.box("white", x, .35, z + .14, 1.2, .6, .96)
            for a, b in ((-.42, .42), (.42, -.42)):
                k.leaning("red", x + a, z + .24, x + b, z + 1.0, .32, .2, .04, no_shadow=True)
