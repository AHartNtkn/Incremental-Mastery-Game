"""Red and white stripes all along the roof's edge."""


def draw(k):
    for i in range(13):
        k.box("red" if i % 2 == 0 else "white", -3.6 + i * .6, -.22, 2.14, .6, .12, .45)
