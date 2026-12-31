"""Tipping Seesaw: past the middle, over it goes."""
LIFE = dict(does="seesaw", at=(-2.45, -.7, .55), face="right")
X = -1.75


def draw(k):
    k.gable("red", X, -1.0, 0, .75, .6, .7)
    k.leaning("yellow", X - .95, 1.12, X + .95, .26, -1.05, .24, .55)
    for x, z in ((X - .6, .97), (X + .6, .43)):      # the handles
        k.box("black", x, -.85, z, .14, .14, .55)
        k.box("teal", x, -.88, z + .5, .4, .18, .14)
