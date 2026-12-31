"""Thick chalk edges up the front of the great roof, with a gold knob at each foot."""


def draw(k):
    for s in (-1, 1):
        k.leaning("chalk", s * 3.0, 7.05, 0, 9.55, 1.0, .34, .25)
        k.ball("brass", s * 3.0, 1.0, 7.1, .24)
