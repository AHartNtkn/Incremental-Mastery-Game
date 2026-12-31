"""Make a line plot: the toss house, whose roof is a great ruler with an X over a number for every bean bag that landed
there. Its upgrades turn its five plain windows into holes to throw through, and make it a little fair."""

XS = (-3, -1.5, 0, 1.5, 3)      # where the numbers 1 to 5 are
COUNTS = (2, 3, 4, 2, 1)
WALL, ROOF = 3.0, 5.3
TOWER = 3.3                     # the little towers stand a touch higher than the house
END = 5.15                      # the middle of the little tower at each end


def draw(k):
    k.box("blue", 0, 0, 0, 8.4, 3.2, WALL)
    k.windows(XS, 0, .55, .9, 1.0)
    # a little tower at each end, the door in the right one
    for x in (-END, END):
        k.box("blue", x, .2, 0, 1.6, 1.8, TOWER)
        k.box("cream", x, .1, TOWER - .1, 1.7, .2, .2)
        k.pyramid("wood", x, .2, TOWER + .1, 1.6, 1.8, .9)
    k.window(-END, .2, .9, .8, 1.2)
    k.door(END, .2, w=1.2, h=1.8, mat="red")
    # the ruler that roofs the house: a number line
    k.box("yellow", 0, -.15, WALL, 8.8, 3.5, ROOF - WALL, colour="#f9cc69")
    for n, x in enumerate(XS, 1):
        k.box("yellow", x, -.19, WALL + .85, .8, .05, ROOF - WALL - .85, colour="#f9cc69", text=str(n), letter=2)
    # an X over its number for every one counted
    for x, n in zip(XS, COUNTS):
        for i in range(n):
            z = ROOF + i * 1.0
            k.box("white", x, .5, z, 1.2, .3, 1.0)
            for a, b in ((-.36, .36), (.36, -.36)):
                k.leaning("red", x + a, z + .2, x + b, z + .82, .47, .2, .03, no_shadow=True)
