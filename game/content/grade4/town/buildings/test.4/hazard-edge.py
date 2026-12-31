"""Yellow and black warning stripes all along the edge of the launch pad."""


def draw(k):
    for i in range(14):
        x = -2.75 + (i + .5) * 5.5 / 14
        k.box("yellow" if i % 2 == 0 else "black", x, -.19, 2.6, 5.5 / 14, .06, .32)
