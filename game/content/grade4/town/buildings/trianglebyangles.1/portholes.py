"""Two big round portholes with white rims."""


def draw(k):
    for x in (-1.55, 1.55):
        k.disc("white", x, -.16, 1.32, .58, .16)
        k.disc("window", x, -.22, 1.32, .38, .1)
