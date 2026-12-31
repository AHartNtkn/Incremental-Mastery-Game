"""The frog's calendar house on its first day: a narrow house under a tall calendar page that says 2028, the 20 faint and the
28 dark, with a little orange frog sitting on top. Only the last two digits say whether it is a leap year."""


def draw(k):
    k.box("cream", 0, 0, 0, 4.6, 3.0, 2.5)
    k.box("metal", 0, -.04, 0, 4.6, .06, .5)
    k.box("white", 0, -.15, 2.45, 4.6, 3.3, .3)
    k.door(0, 0)
    for x in (-1.55, 1.55):
        k.window(x, 0, .72, .6, .95)
    k.box("cream", 0, .3, 2.75, 4.6, 1.0, 3.2)
    k.box("white", 0, .05, 2.75, 4.6, .3, 3.2)
    k.box("red", 0, -.1, 5.85, 4.6, 1.0, 1.4)
    k.box("white", -1.45, -.02, 3.5, 1.6, .1, 1.7, text="20", ink="metal", letter=2)
    k.box("white", .8, -.02, 3.5, 1.7, .1, 1.7, text="28", ink="navy", letter=2)
    # the little frog, far enough back that the great one hides all of it
    k.at(0, .5)
    z = 7.25
    k.ball("orange", 0, .45, z + .62, .82, .85)
    k.ball("bread", 0, .02, z + .45, .5, .75)
    k.box("darkwood", 0, -.52, z + .8, .6, .01, .1)   # its smile
    for s in (-1, 1):
        k.ball("orange", .48 * s, .2, z + 1.3, .45)
        k.ball("white", .48 * s, -.16, z + 1.36, .3)
        k.ball("black", .45 * s, -.45, z + 1.36, .16)
        k.ball("orange", .72 * s, -.1, z + .16, .28)
    k.at(0, 0)
