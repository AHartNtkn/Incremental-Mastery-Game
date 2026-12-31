"""Slide to Forty: off the end of the track and down."""
LIFE = dict(does="slide", at=(3.35, .3, 2.5), face="right")


def draw(k):
    pts = [(3.55, 2.55), (3.8, 2.35), (4.05, 1.65), (4.25, .95), (4.35, .6), (4.45, .5)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        k.leaning("teal", a, za, b, zb, -.6, .42, .95)
        k.leaning("lamp", a, za + .34, b, zb + .34, -.68, .2, .14)
        k.leaning("lamp", a, za + .34, b, zb + .34, .3, .2, .14)
    k.box("darkwood", 4.05, -.1, 0, .2, .2, 1.4)
    k.box("yellow", 4.2, -.95, 0, .9, .95, .18)
