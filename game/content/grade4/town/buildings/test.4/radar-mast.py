"""The radar mast, with a great dish listening for the stars."""


def draw(k):
    k.box("metal", 2.97, 2.8, 0, .3, .3, 7.2)
    for z in (1.5, 3.5, 5.5):
        k.box("black", 2.97, 2.76, z, .46, .36, .22)
    k.disc("navy", 2.97, 2.45, 7.6, .85, .35)
    k.disc("white", 2.97, 2.3, 7.6, .65, .2)
    k.ball("red", 2.97, 2.0, 7.6, .24)
