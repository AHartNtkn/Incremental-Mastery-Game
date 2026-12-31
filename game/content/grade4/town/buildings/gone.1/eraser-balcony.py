"""Dust Balcony: where the erasers are clapped clean, and what they took away goes off in a cloud."""
LIFE = dict(does="clap erasers", at=(-1.45, -.45, 3.2), face="front")


def draw(k):
    for x in (-2.55, -.45):
        k.leaning("darkwood", x, 2.4, x, 3.0, -.45, .24, .45)
    k.box("lightwood", -1.45, -.8, 2.98, 2.7, .8, .18)
    for x in (-2.7, -2.08, -1.45, -.82, -.2):
        k.box("white", x, -.8, 3.16, .13, .12, .72)
    k.box("red", -1.45, -.84, 3.85, 2.75, .22, .2)
    for x in (-2.15, -.75):                                    # two blackboard erasers on the rail
        k.box("black", x, -.9, 4.05, 1.05, .4, .3)
        k.box("yellow", x, -.9, 4.35, 1.05, .4, .3)
    for x, y, z, r in ((-2.45, -.9, 4.68, .28), (-2.15, -.9, 5.08, .18), (-.05, -.9, 4.65, .28), (.1, -.9, 5.1, .17)):
        k.ball("chalk", x, y, z, r, no_shadow=True)
