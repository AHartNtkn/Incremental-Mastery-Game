"""Three big red boots under the body."""


def boot(k, x, toe):
    k.cyl("red", x, -1.05, .2, .32, .5)
    k.cyl("cream", x, -1.05, .7, .37, .14)
    k.box("red", x + toe * .12, -1.5, 0, .7, .65, .38)
    k.ball("red", x + toe * .32, -1.2, .22, .28)


def draw(k):
    boot(k, -.45, .6)
    boot(k, .82, .6)
    boot(k, 2.75, .6)
