"""Weather Balloon: tied to the roof, bobbing above the plot with its little instrument box."""

LIFE = dict(does="wave at balloon", at=(-3.95, 1.3, 4.3), face="right")


def draw(k):
    k.box("black", -2.25, 2.4, 4.3, .1, .1, 4.4)
    k.ball("red", -2.25, 2.4, 9.3, .8, 1.15)
    k.ball("pink", -2.5, 1.9, 9.7, .24)
    k.box("yellow", -2.25, 2.2, 6.9, .6, .3, .45)
