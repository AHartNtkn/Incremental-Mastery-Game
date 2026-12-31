"""A window in each wing, with pink flowers under it."""


def draw(k):
    for s in (-1, 1):
        x = s * 2.57
        k.window(x, .4, .56, .75, .98)
        k.box("darkwood", x, .15, .08, 1.05, .25, .28)
        for dx in (-.33, 0, .33):
            k.ball("pink", x + dx, .2, .4, .17)
