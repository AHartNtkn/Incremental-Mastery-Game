"""A rack house: the four tubes each tried to split 11 into equal groups and had some left over, so 11 wears a crown."""
# number, x
TUBES = ((2, -3.38), (3, -2.42), (5, 2.42), (7, 3.38))
UNIT = 2 / 7    # one of the eleven, two pixels tall


def draw(k):
    # the house, and a lower wing each side
    k.box("teal", 0, 0, 0, 4.0, 3.0, 2.8)
    k.box("lightwood", 0, -.1, 2.8, 4.3, 3.2, .3)
    for s in (-1, 1):
        k.box("teal", s * 2.9, .4, 0, 1.8, 2.4, 2.2)
        k.box("lightwood", s * 2.95, .3, 2.2, 1.9, 2.6, .3)
    k.door(0, 0, mat="red", step=False)
    k.on_ground(lambda: k.box("sand", 0, -1.96, 0, 1.8, 1.9, .06))   # the path to the door
    # the tubes: eleven in each, in groups of its number, and what is left over on top in red
    for n, x in TUBES:
        k.cyl("glass", x, 1.6, 2.5, .43, 5.1)
        for i in range(11 // n):
            k.cyl("teal", x, 1.6, 2.5 + i * n * UNIT, .44, n * UNIT - 1 / 7, colour="#3a9c97")
        k.cyl("red", x, 1.6, 2.5 + 11 // n * n * UNIT, .44, 11 % n * UNIT)
        k.cyl("white", x, 1.6, 7.6, .48, .2)
        k.cyl("cocoa", x, 1.6, 7.8, .3, .35)
        k.box("white", x, 1.05, 5.8, .8, .1, 1.6, text=str(n), ink="navy", letter=2)
    # the great flask and its long neck
    k.disc("glass", 0, .5, 5.1, 1.8, .7)
    k.disc("white", 0, .4, 5.1, 1.5, .1)
    k.box("white", 0, .34, 4.03, 2.2, .1, 2.15, text="11", ink="navy", letter=3, no_shadow=True)
    k.cone("glass", 0, .85, 6.6, .66, .46, 1.85)
    k.cyl("white", 0, .85, 8.4, .66, .22)
    # a small crown
    k.box("yellow", 0, .45, 8.62, 1.3, .8, .4)
    for x, h in ((-.45, .45), (0, .65), (.45, .45)):
        k.pyramid("yellow", x, .45, 9.02, .4, .5, h)
