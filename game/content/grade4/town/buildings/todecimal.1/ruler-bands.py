"""A yellow ruler lying along each wing."""


def draw(k):
    for s in (-1, 1):
        x = s * 2.9
        k.box("yellow", x, -.14, 1.82, 2.6, .14, .58, colour="#ffe13a")
        for i in range(4):
            k.box("darkwood", x - .96 + i * .64, -.18, 1.82, .14, .06, .36)
