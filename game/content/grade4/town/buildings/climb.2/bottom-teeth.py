"""The lower jaw's teeth, with a gap in the middle where the tongue comes out."""


def draw(k):
    for x in (-3.0, -2.05, -1.1, 1.95, 2.8):
        k.cone("white", x, .35, 2.6, .42, 0, .95)
