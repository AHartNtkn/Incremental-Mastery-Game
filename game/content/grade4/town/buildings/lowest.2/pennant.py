"""A red pennant on the very tip."""


def draw(k):
    k.box("black", 0, 2.45, 11.65, .12, .12, .9)
    for i, w in enumerate((1.05, .75, .45)):
        k.box("red", .06 + w / 2, 2.45, 12.32 - .18 * i, w, .08, .18)
