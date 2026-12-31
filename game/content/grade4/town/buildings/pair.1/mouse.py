"""The mouse comes right out: ears, eyes, paws and tail."""


def draw(k):
    x, z = 2.2, 3.45
    k.ball("white", x, -.25, z, .64)
    k.ball("white", x, -.6, z + .88, .66)
    for t in (-1, 1):
        k.ball("white", x + t * .63, -.25, z + 1.48, .49)
        k.ball("pink", x + t * .63, -.68, z + 1.48, .3)
        k.ball("black", x + t * .27, -1.24, z + 1.04, .13, no_shadow=True)
        k.ball("pink", x + t * .4, -.85, z - .42, .2)
    k.ball("pink", x, -1.33, z + .66, .16)
    k.rope(x + .55, z - .3, x + 1.1, z + .45, -.45, "pink", sag=.4, r=.1)
