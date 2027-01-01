"""The winch that winds the lift: a great brass hand wheel on a purple stand."""


def draw(k):
    k.on_ground(lambda: k.box("tape", 3.6, -1.98, 0, 2.4, .8, .08))
    for x in (2.6, 4.6):
        k.box("purple", x, -1.85, 0, .35, .4, 1.3)
    k.rod("cream", 3.6, -1.65, .95, .28, 1.7)
    k.disc("brass", 3.6, -1.96, .95, .9, .08)
    k.disc("cream", 3.6, -1.97, .95, .65, .01)
    for dx, dz in ((1.5, .2), (.2, 1.5)):
        k.box("purple", 3.6, -1.98, .95 - dz / 2, dx, .01, dz)
    k.disc("red", 3.6, -2.0, .95, .28, .02)
