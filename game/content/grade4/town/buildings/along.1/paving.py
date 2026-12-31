"""A brick terrace along the whole front."""


def draw(k):
    for row in range(2):
        for i in range(14 - row):
            k.box("sand" if (i + row) % 2 else "card", -4.9 + i * .7 + row * .35 + .35, -1.95 + row * .5, 0, .68, .48, .08)
