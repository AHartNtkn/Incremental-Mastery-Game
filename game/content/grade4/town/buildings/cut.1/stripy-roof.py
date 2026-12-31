"""A pitched roof in wide stripes, like a shop's awning."""


def draw(k):
    for i in range(7):
        k.gable("bluechalk" if i % 2 else "blue", -3.39 + i * 1.13, -.15, 6.2, 1.13, 3.7, 1.7, ridge="x")
