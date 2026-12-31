"""Big Divide Sign: a round lamp on top of the rack, lit with the sign for sharing out."""

LIFE = dict(does="admire", at=(-.1, -.3, 0), face="right")


def draw(k):
    k.box("purple", 1.9, 1.9, 10.15, .3, .2, .45)
    k.disc("navy", 1.9, 1.8, 11.45, 1.05, .3)
    k.disc("lamp", 1.9, 1.7, 11.45, .85, .15)
    k.box("navy", 1.9, 1.62, 11.35, 1.15, .1, .22, no_shadow=True)
    for z in (11.02, 11.9):
        k.disc("navy", 1.9, 1.62, z, .18, .1)
