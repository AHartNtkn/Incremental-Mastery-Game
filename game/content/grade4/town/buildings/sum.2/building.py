"""Add past the point: a little ropeway station. A car carries the 1 over a great round point, between the towers 2 and 8."""
T = 2.9          # the towers' middles


def tower(k, x, digit):
    k.box("lightwood", x, 0, 0, 2.4, 1.2, 4.4)
    k.box("cream", x, -.1, 4.4, 2.5, 1.15, .2)
    k.box("white", x, -.12, 1.95, 1.8, .12, 2.25, text=digit, ink="navy", letter=3)
    k.box("metal", x, .55, 4.6, .36, .36, 3.0)
    k.disc("black", x, .3, 7.65, .44, .3)
    k.disc("metal", x, .2, 7.65, .16, .15)


def draw(k):
    tower(k, -T, "2")
    tower(k, T, "8")
    k.box("lightwood", 0, .1, 0, 3.4, 1.2, 1.8)
    k.box("cream", 0, -.02, 1.8, 3.4, 1.35, .2)
    k.door(0, .1, w=1.2, h=1.6)
    k.disc("cream", 0, .56, 2.76, 1.17, .1)
    k.disc("navy", 0, .3, 2.76, .66, .12)
    # the cable, its stubs past the wheels, and the first little car: a crate
    k.leaning("black", -T - .56, 8.05, T + .56, 8.05, .5, .14, .15, no_shadow=True)
    k.disc("metal", 0, .25, 8.05, .24, .2)
    k.box("black", 0, .3, 6.9, .2, .2, 1.15)
    k.box("darkwood", 0, .12, 6.8, 1.6, .65, .2)
    k.box("lightwood", 0, .15, 5.55, 1.5, .6, 1.25)
    k.box("white", 0, .07, 5.45, .9, .1, 1.5, text="1", ink="navy", letter=2)
