"""Name a triangle by its sides: three folded paper tents, one with all sides alike, one with two, one with none."""


def tent(k, x, y, w, d, h, mat, flap, peak=0.0):
    """A tent whose front is a triangle with its peak `peak` to the right of its middle."""
    left, right, top = x - w / 2, x + w / 2, x + peak
    import math
    a, b = math.hypot(h, top - left), math.hypot(h, right - top)
    k.poly(mat, [((-h / a, 0, (top - left) / a), -h * left / a), ((h / b, 0, (right - top) / b), h * right / b), ((0, -1, 0), -y), ((0, 1, 0), y + d), ((0, 0, -1), 0)],
           (left, y, 0), (right, y + d, h))
    s = .5
    k.poly(flap, [((-h / a, 0, (top - left) / a), -h * (top + (left - top) * s) / a), ((h / b, 0, (right - top) / b), h * (top + (right - top) * s) / b), ((0, -1, 0), .08 - y), ((0, 1, 0), y), ((0, 0, -1), 0)],
           (left, y - .08, 0), (right, y, h * s))
    k.box("black", top, y + d / 2, h - .2, .12, .12, 1.1)


def draw(k):
    tent(k, 0, 1.8, 5.2, 3.2, 4.5 * 1.1, "orange", "darkwood")
    k.box("yellow", .45, 3.35, 5.45, .9, .08, .55)
    tent(k, -2.7, 0, 2.8, 2.8, 3.9, "teal", "navy")
    k.box("cream", -2.3, 1.35, 4.35, .8, .08, .45)
    tent(k, 2.6, .2, 3.6, 2.8, 2.9, "pink", "purple", .9)
    k.box("blue", 3.9, 1.55, 3.4, .8, .08, .45)
