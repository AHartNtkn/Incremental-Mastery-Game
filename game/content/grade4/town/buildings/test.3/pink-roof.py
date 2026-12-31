"""A white cornice on two pink posts, with a pink roof at either side of the funnel."""


def draw(k):
    for x in (-4.15, 4.15):
        k.box("pink", x, -.1, 2.4, .3, .2, 4.8)
    k.box("teal", 0, -.15, 7.2, 8.6, .35, .35)
    for x in (-3.07, 3.07):
        for i in range(5):   # striped like a sweet-shop awning
            k.box("white" if i % 2 else "pink", x - 1.02 + .51 * i, .2, 7.2, .51, 2.2, .2)
