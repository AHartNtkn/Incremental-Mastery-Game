"""The two feet of the arch become great red blocks with cream tops."""


def draw(k):
    for s in (-1, 1):
        k.box("redblock", s * 3.375, -.05, 0, 1.68, 1.05, 1.3)
        k.box("cream", s * 3.45, -.1, 1.06, 1.95, 1.14, .24)
