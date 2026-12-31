"""Make a line plot: the toss house, whose roof is a great ruler with an X over a number for every bean bag that landed
there. Its upgrades turn its five plain windows into holes to throw through, and make it a little fair."""

XS = (-3, -1.5, 0, 1.5, 3)      # where the numbers 1 to 5 are
COUNTS = (2, 3, 4, 2, 1)
WALL, ROOF = 3.3, 5.1
END = 5.15                      # the middle of the little tower at each end


def draw(k):
    k.box("blue", 0, 0, 0, 8.4, 3.2, WALL)
    k.windows(XS, 0, .7, .9, 1.1)
    # a little tower at each end, the door in the right one
    for x in (-END, END):
        k.box("blue", x, .2, 0, 1.6, 1.8, WALL)
        k.box("cream", x, .1, WALL - .1, 1.7, .2, .2)
        k.box("lightwood", x, .3, WALL - .1, 1.6, 1.7, .14)
    k.window(-END, .2, .9, .8, 1.2)
    k.door(END, .2, w=1.2, h=1.8, mat="red")
    # the ruler that roofs the house: a number line
    k.box("yellow", 0, -.15, WALL, 8.8, 3.5, ROOF - WALL, colour="#f9cc69")
    for n, x in enumerate(XS, 1):
        k.box("yellow", x, -.19, WALL, .8, .05, ROOF - WALL, colour="#f9cc69", text=str(n), letter=2)
    # an X over its number for every one counted
    for x, n in zip(XS, COUNTS):
        for i in range(n):
            z = ROOF + i * 1.05
            k.box("white", x, .5, z, 1.2, .3, 1.05)
            for a, b in ((-.36, .36), (.36, -.36)):
                k.leaning("red", x + a, z + .22, x + b, z + .86, .47, .2, .03, no_shadow=True)
