"""Even-Steven Scales: two shares, two counting cubes each, and the beam dead level."""

LIFE = dict(does="weigh", at=(-1.75, 1.35, 3.7), face="front")


def draw(k):
    x = -1.75
    k.box("navy", x, .2, 3.7, .7, .45, .2)
    k.box("navy", x, .35, 3.9, .18, .18, 1.55)
    k.box("navy", x, .3, 5.3, 1.6, .14, .18)
    k.ball("yellow", x, .3, 5.55, .17)
    for side in (-.56, .56):
        for edge in (-.28, .28):
            k.leaning("navy", x + side, 5.35, x + side + edge, 4.3, .3, .07, .07)
        k.box("yellow", x + side, .15, 4.1, .72, .5, .2)
        for dx in (-.17, .17):
            k.box("green", x + side + dx, .25, 4.3, .28, .25, .3)
