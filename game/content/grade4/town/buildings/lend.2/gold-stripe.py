"""The wrapper's golden label, either side of the door."""


def draw(k):
    for s in (-1, 1):
        k.box("yellow", s * 1.74, -.05, 2.0, 1.52, .08, .5, colour="#ffeea2")
