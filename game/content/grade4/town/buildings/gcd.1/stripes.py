"""Both pencils ringed off in the same biggest pieces: three on the long one, two on the short."""


def draw(k):
    for x, n in ((-.9, 3), (.9, 2)):
        for i in range(n - 1):
            k.cyl("white", x, 1.5, 6.6 + (i + 1) * 1.15 - .3, .74, .3)
