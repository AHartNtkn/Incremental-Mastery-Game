"""The champion's barbell: a second middle plate and two more small ones a side, spaced out, and the board now says 20."""

BAR_Z, BAR_Y = 6.0, 1.4


def plate(k, mat, x, r, t):
    k.rod(mat, x, BAR_Y, BAR_Z, r - .14, t)
    k.rod(mat, x, BAR_Y, BAR_Z, r, t - .12)


def draw(k):
    k.sign("20", 0, -.14, 2.2, 1.9, 1.45, mat="cream", letter=2)
    for side in (-1, 1):
        plate(k, "navy", side * 1.99, 1.2, .38)
        for x in (2.45, 2.95, 3.45):
            plate(k, "black", side * x, .6, .3)
        k.rod("brass", side * 3.83, BAR_Y, BAR_Z, .3, .22)
