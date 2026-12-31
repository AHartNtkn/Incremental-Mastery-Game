"""Big flowers painted on the can, round its times three."""


def draw(k):
    y, base = 2.0, 5.2
    for x in (-.22, 2.02):
        for i, z in enumerate((.95, 1.4, 1.85)):
            k.ball(("cheese", "pink", "cheese")[i], x, y - 1.35, base + z, .29)
