"""Wide shop windows with red shutters and striped blinds."""


def draw(k):
    for x in (-2.55, 2.55):
        k.window(x, 0, .98, 1.75, 1.0)
        for s in (-1, 1):
            k.box("red", x + s * 1.14, -.14, .9, .28, .12, 1.14)
        k.awning(x, 0, 2.24, 2.5, "red", "white", d=.22)
