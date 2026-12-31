"""A wooden stage before the doors."""


def draw(k):
    for i in range(6):
        k.box("lightwood" if i % 2 else "wood", -2.55 + i * 1.02, -1.2, 0, 1.02, .95, .15)
