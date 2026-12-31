"""Sunflower Chart: a long pot of sunflowers, tall, middling and short, to be measured and marked."""

LIFE = dict(does="water", at=(-2.7, -1.2, 0), face="back")


def draw(k):
    k.box("terracotta", -2.7, -.95, 0, 1.75, .5, .35)
    for x, h in ((-3.3, 1.65), (-2.65, 1.2), (-2.05, .75)):
        k.box("pine", x, -.65, .3, .14, .14, h - .3)
        k.ball("lightleaf", x + (.2 if x < -2.2 else -.2), -.75, .3 + (h - .3) * .3, .17)
        k.ball("yellow", x, -.7, h, .33, colour="#ffc840", no_shadow=True)
        k.ball("chocolate", x, -1.0, h + .3, .12)
