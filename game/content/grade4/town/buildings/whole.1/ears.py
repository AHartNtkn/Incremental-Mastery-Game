"""Two big pointed ears, red inside."""


def draw(k):
    for x in (1.75, 3.6):
        k.pyramid("pink", x, 1.0, 5.4, 1.2, .9, 1.45)
        k.pyramid("red", x, .9, 5.55, .6, .4, .9)
