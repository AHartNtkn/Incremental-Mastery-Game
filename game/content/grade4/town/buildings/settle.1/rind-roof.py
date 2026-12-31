"""A thick orange rind over the middle cheese, for a roof."""


def draw(k):
    H, W = 4.8, 3.2
    for s in (-1, 1):
        k.leaning("orange", s * (W * (1 - 3.1 / H) + .15), 3.1, s * (W * (1 - 4.15 / H) + .15), 4.15, -.14, .48, 1.05)
