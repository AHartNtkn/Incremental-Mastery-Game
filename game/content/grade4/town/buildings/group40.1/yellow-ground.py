"""Sunny Shop Front: the ground floor in yellow blocks, with a ten-stripe awning over the windows."""


def draw(k):
    for x0, x1 in ((-3.45, -2.99), (-1.01, 3.35)):
        k.box("yellowblock", (x0 + x1) / 2, -.03, 0, x1 - x0, .03, 2.38, colour="#ffee80")
    k.awning(1.27, -.12, 2.35, 3.1, "red", "cream", .7)
