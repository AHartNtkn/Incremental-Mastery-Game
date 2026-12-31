"""Both gate posts wrapped in chunky red and white stripes."""


def draw(k):
    for side in (-1, 1):
        for i in range(10):
            k.box("white" if i % 2 else "red", side * 1.95, -.12, .2 + .7 * i, .32, .1, .7)
