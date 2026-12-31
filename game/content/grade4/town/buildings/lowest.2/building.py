"""Lowest terms: a wooden pencil tower whose storeys are 8 of 12, 4 of 6 and 2 of 3 red pencils, the same share each time,
with one sharp point left on top. Its upgrades sharpen every pencil, paint it, and make it a helter-skelter."""

# a pencil's three faces toward us: lit, plain, shaded
FACES = {"red": ("#ffc0a8", "#ff8a60", "#ff6a50"), "yellow": ("#ffff80", "#ffdd00", "#ffb000")}


def draw(k):
    k.box("lightwood", 0, 0, 0, 5.3, 3.8, 2.3)
    k.box("wood", 0, -.1, 2.1, 5.3, .5, .22)
    k.door(0, 0, w=1.3, h=1.7)
    k.windows((-1.75, 1.75), 0, .65, .9, 1.0)

    # three storeys of pencils not yet sharpened, each storey set back from the one below; the left two thirds are red
    for level, n in enumerate((12, 6, 3)):
        y, z = .2 + .55 * level, 2.34 + 1.45 * level
        k.box("blue", 0, y, z, 5.0, 3.6 - y, 1.45)
        k.box("cream", 0, y - .03, z + 1.3, 5.1, .5, .18)
        w = 4.8 / n
        for i in range(n):
            left, v = -2.4 + i * w, w - .1
            lit, plain, shade = FACES["red" if i < n * 2 // 3 else "yellow"]
            side = max(.1, round(v * 2.2) / 10)
            for colour, a, b in ((lit, 0, side), (plain, side, v - side), (shade, v - side, v)):
                k.box("red", left + (a + b) / 2, y - .15, z, b - a, .2, 1.0, colour=colour, no_shadow=True)
            k.box("bread", left + v / 2, y - .15, z + 1.0, v, .2, .1, no_shadow=True)
    k.box("blue", 0, 1.33, 6.69, 5.0, 2.27, .1)

    # the one point, sharp from the first day
    k.cyl("bread", 0, 2.45, 6.79, 1.25, 1.81)
    k.cone("bread", 0, 2.45, 8.6, 1.25, .3, 2.45)
    k.cone("black", 0, 2.45, 11.05, .3, 0, .7)
