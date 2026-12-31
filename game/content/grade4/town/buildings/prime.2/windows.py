"""A window in each wing, with pink flowers under it."""


def draw(k):
    for s in (-1, 1):
        x = s * 2.9
        k.window(x, .4, .72, .65, .98)
        k.box("darkwood", x, .15, .2, .95, .25, .28)
        for dx in (-.3, 0, .3):
            k.ball("pink", x + dx, .2, .52, .17)
