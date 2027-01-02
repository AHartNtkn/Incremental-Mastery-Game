"""The total of a line plot: the weightlifters' gym, on its first day a plank hall with a barbell on its roof. The plates a
side weigh 3, 2, 1 and 1, their sizes in that ratio, and the board gives what both sides come to together: 14."""

BAR_Z, BAR_Y = 6.0, 1.4


def plate(k, mat, x, r, t):
    k.rod(mat, x, BAR_Y, BAR_Z, r - .14, t)
    k.rod(mat, x, BAR_Y, BAR_Z, r, t - .12)


def draw(k):
    k.box("card", 0, 0, 0, 5.2, 2.1, 3.4)
    # two small windows, and a plain door in a board surround
    for x in (-1.58, 1.58):
        k.window(x, -.02, .95, .65, .75)
    k.box("darkwood", 0, -.04, 0, 1.8, .06, 2.0)
    k.door(0, -.02, w=1.1, h=1.8)
    k.sign("14", 0, -.1, 2.2, 1.9, 1.45, mat="cream", letter=2)
    # two plain posts hold the bar
    for x in (-.36, .36):
        k.box("metal", x, BAR_Y - .25, 3.4, .3, .5, BAR_Z - 3.5)
    k.rod("metal", 0, BAR_Y, BAR_Z, .2, 7.9)
    for side in (-1, 1):
        plate(k, "red", side * .92, 1.8, .6)
        plate(k, "navy", side * 1.51, 1.2, .38)
        # the two smallest, where the champion's barbell has its second middle plate and first small one
        plate(k, "black", side * 1.99, .6, .3)
        plate(k, "black", side * 2.45, .6, .3)
