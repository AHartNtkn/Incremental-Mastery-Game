"""One more wagon for each train. Nobody has to look at them: the trains were already told apart."""


def draw(k):
    x = 3.32
    for y, z, n in ((3.75, 4.66, 2), (.15, 3.06, 1)):
        for s in (-.38, .38):
            k.disc("black", x + s, y - .02, z + .36, .25, .2)
        k.box("green", x, y, z + .36, 1.3, .8, .42)
        for i in range(n):
            foot = z + .78 + .9 * i
            k.box("purple", x, y + .05, foot, 1.0, .45, .9, colour="#a97fd6")
            if i:
                k.box("black", x, y - .01, foot - .07, 1.0, .1, .14)
            k.box("cream", x, y - .02, foot + .3, .3, .1, .3, no_shadow=True)
