"""The foot of the wall painted in stripes."""


def draw(k):
    for side in (-1, 1):
        for i in range(10):
            k.box(("apple", "yellow", "teal")[i % 3], side * (1.25 + i * .5), -.24, 0, .5, .1, 3 / 7)
