"""A purple stone footing under the whole depot."""


def draw(k):
    for a, b in ((-5.0, -3.45), (-1.75, 5.0)):
        k.box("purple", (a + b) / 2, -.14, 0, b - a, .14, .42)
        k.box("cream", (a + b) / 2, -.16, .4, b - a, .16, .12)
