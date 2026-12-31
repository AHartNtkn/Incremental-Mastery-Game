"""Flower beds along the foot of the pots."""


def draw(k):
    for side in (-1, 1):
        k.flowers(side * 2.85, -.5, 0, ("pink", "white", "red", "yellow"), 2.3)
