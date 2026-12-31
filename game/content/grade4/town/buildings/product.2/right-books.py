"""The wall right of the door becomes a shelf of giant book spines."""


def draw(k):
    x0, n, w = 1.05, 4, .462
    for i, (mat, top) in enumerate((("blue", 2.18), ("red", 1.9), ("teal", 2.1), ("purple", 1.75))):
        x = x0 + (i + .5) * w
        k.box(mat, x, -.05, 0, w - .05, .05, top)
        for z in (.3, top - .45):
            k.box("cream", x, -.07, z, w - .05, .02, .18)
