"""Pencil Kite: hung on a peg on the side wall, waiting for a windy day. Its tail has three bows, two red and one yellow."""

LIFE = dict(does="fly kite", out=True)


def draw(k):
    x, y, mid = 3.75, 1.3, 7.1
    k.box("wood", 2.8, y + .25, 6.2, .7, .2, .18)
    k.rope(3.1, 6.3, x, mid - .3, y + .3, "black", r=.08)
    for i in range(-10, 11):
        z = mid + i * .11
        half = .85 * (1 - abs(i) / 10)
        n = round(half * 10)
        for j in range(-n, n):
            u = (j + .5) * .1
            mat, colour = ("red", "#ff8a60") if (j < 0) == (i > 0) else ("yellow", "#ffdd00")
            if j == 0:
                mat, colour = "black", "#38343f"
            k.box(mat, x + u, y, z, .1, .14, .11, colour=colour)
    for i, (mat, colour) in enumerate((("red", "#ff8a60"), ("red", "#ff8a60"), ("yellow", "#ffdd00"))):
        bx, bz = x + (.3 if i == 1 else 0), mid - 1.4 - .36 * i
        k.box("black", bx, y + .05, bz + .1, .1, .08, .35)
        k.box(mat, bx, y, bz - .1, .5, .12, .24, colour=colour)
