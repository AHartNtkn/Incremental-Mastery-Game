"""The two cream bands round the middle of the sharpener."""


def draw(k):
    for z in (2.45, 4.42):
        k.box("cream", 0, -.08, z, 3.6, 3.56, .28)
