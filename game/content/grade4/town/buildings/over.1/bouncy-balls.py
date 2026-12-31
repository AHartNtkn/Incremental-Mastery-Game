"""Bouncy Balls: a crate of them by the door, to see whose bounces highest."""

LIFE = dict(does="ball", out=True)


def draw(k):
    k.box("lightwood", -1.18, -1.15, 0, 1.0, .6, .4)
    k.ball("red", -1.43, -.85, .65, .3)
    k.ball("blue", -.93, -.85, .65, .3)
    k.ball("yellow", -1.18, -.85, 1.05, .32)
