"""Round lit windows beside both doors."""


def draw(k):
    for x in (-2.55, 2.55):
        for dx in (-1.13, 1.13):
            k.disc("cream", x + dx, -.1, 1.15, .34, .1)
            k.disc("yellow", x + dx, -.2, 1.15, .23, .1, colour="#ffdc20", no_shadow=True)
