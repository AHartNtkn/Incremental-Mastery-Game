"""Lowest terms: a pencil tower whose storeys are 8 of 12, 4 of 6 and 2 of 3 red pencils, the same share each time, with one point left on top."""

# a pencil's three faces toward us: lit, plain, shaded
FACES = {"red": ("#ffc0a8", "#ff8a60", "#ff6a50"), "yellow": ("#ffff80", "#ffdd00", "#ffb000")}


def draw(k):
    k.box("blue", 0, 0, 0, 5.3, 3.8, 2.3)
    k.box("cream", 0, -.1, 2.1, 5.5, .5, .24)
    k.door(0, 0, w=1.3, h=1.7, mat="red")
    k.solids[-2]["colour"] = "#ff7a62"
    k.windows((-1.75, 1.75), 0, .65, .9, 1.0)

    def pencil(mat, left, y, z, w):
        lit, plain, shade = FACES[mat]
        side = max(.1, round(w * 2.2) / 10)
        for colour, a, b in ((lit, 0, side), (plain, side, w - side), (shade, w - side, w)):
            k.box(mat, left + (a + b) / 2, y, z, b - a, .2, 1.0, colour=colour, no_shadow=True)
        k.gable("bread", left + w / 2, y, z + 1.0, w, .2, .55)
        k.gable("black", left + w / 2, y - .02, z + 1.3, w * .45, .2, .27)

    # three storeys of standing pencils, each set back from the one below; on every one the left two thirds are red
    for level, n in enumerate((12, 6, 3)):
        y, z = .2 + .55 * level, 2.34 + 1.45 * level
        k.box("blue", 0, y, z, 5.0, 3.6 - y, 1.45)
        k.box("cream", 0, y - .03, z + 1.3, 5.1, 3.62 - y, .18)
        w = 4.8 / n
        for i in range(n):
            pencil("red" if i < n * 2 // 3 else "yellow", -2.4 + i * w, y - .15, z, w - .1)

    k.box("blue", 0, 1.55, 6.69, 4.6, 1.85, .07)
    # the point: what is left when nothing more comes off
    k.cone("yellow", 0, 2.6, 6.69, 1.15, 1.15, .35)
    k.cone("bread", 0, 2.6, 7.04, 1.15, .34, 2.2)
    k.cone("black", 0, 2.6, 9.24, .34, 0, .65)
