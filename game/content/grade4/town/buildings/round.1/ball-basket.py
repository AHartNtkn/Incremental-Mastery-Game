"""Bouncy Balls: a basket of them, to take out and play."""
LIFE = dict(does="ball", out=True)
X = 2.9


def draw(k):
    for dx, dy, z, mat in ((-.28, -.6, .72, "green"), (.3, -.6, .72, "blue"), (0, -.95, .68, "yellow")):
        k.ball(mat, X + dx, dy, z, .32)
    k.box("wood", X, -1.15, 0, 1.15, .7, .38)
    k.box("darkwood", X, -1.19, .28, 1.23, .2, .14)
