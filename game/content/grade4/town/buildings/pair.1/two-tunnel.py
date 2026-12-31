"""The first hole's whole tunnel: its bit of house, its domino two and its big red cross."""


def draw(k):
    x = -2.2
    k.box("teal", -2.25, 0, 0, 2.3, 3, 2.5)
    k.box("navy", -2.3, -.08, 2.4, 2.4, 3.1, .25)
    k.window(x, 0, .6, 1.3, 1.05)
    k.box("teal", x, 0, 2.5, 2.2, 1.2, 3.8)
    k.disc("teal", x, 0, 6.3, 1.1, 1.2)
    k.box("navy", x, -.1, 2.65, 1.62, .12, 3.65, no_shadow=True)
    k.disc("navy", x, -.1, 6.3, .81, .12, no_shadow=True)
    k.box("white", x, -.35, 5.9, 1.55, .15, 1.3)
    for a, b in ((-.35, .28), (.35, -.28)):
        k.box("navy", x + a, -.41, 6.55 + b - .2, .38, .05, .4)
    for y, t, mat in ((-.3, .75, "cream"), (-.36, .46, "red")):
        e = .66 if mat == "cream" else .6
        k.leaning(mat, x - e, 4.15 - e, x + e, 4.15 + e, y, t, .05, no_shadow=True)
        k.leaning(mat, x - e, 4.15 + e, x + e, 4.15 - e, y - .02, t, .05, no_shadow=True)
