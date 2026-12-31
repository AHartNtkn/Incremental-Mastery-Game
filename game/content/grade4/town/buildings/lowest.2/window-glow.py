"""Both ground-floor windows lit warm from inside."""


def draw(k):
    for x in (-1.75, 1.75):
        k.box("lamp", x, -.18, .65, .9, .08, 1.0, no_shadow=True, colour="#ffff50")
        k.box("cream", x, -.2, .65, .12, .05, 1.0, no_shadow=True)
        k.box("cream", x, -.2, 1.12, .9, .05, .12, no_shadow=True)
