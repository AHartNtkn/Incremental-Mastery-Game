"""Ring the Ten: hit the pad; past halfway the puck goes all the way up and rings the bell."""
LIFE = dict(does="hammer", at=(-4.2, -.2, 0), face="front")
X = -4.22


def draw(k):
    k.box("darkwood", X, .1, 0, .86, .9, .3)
    k.box("cream", X, .35, .3, .56, .3, 3.9)     # the scale
    for i in range(10):
        k.box("green" if i < 5 else "red", X, .28, .4 + i * .37, .44, .1, .24)
    k.box("yellow", X, .14, 3.05, .78, .2, .4)   # the puck, past halfway and still going
    k.box("darkwood", X, .25, 4.2, .8, .5, .18)
    k.cyl("brass", X, .4, 4.42, .46, .18)        # the bell: its lip, its body and its crown
    k.cyl("yellow", X, .4, 4.6, .32, .4)
    k.ball("yellow", X, .4, 5.0, .32)
    k.ball("red", X, .4, 5.42, .16)
    k.ball("darkwood", X, .05, 4.36, .14)
    k.box("cream", X, -.75, 0, .8, .5, .2)       # the pad to hit
    k.box("red", X, -.65, .2, .55, .3, .14)
