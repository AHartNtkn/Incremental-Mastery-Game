"""A driftwood boardwalk runs along the foot of the tanks."""


def draw(k):
    for i in range(10):
        k.box("lightwood" if i % 2 else "wood", -3.55 + i * .55, -.4, 0, .53, .35, .18)
