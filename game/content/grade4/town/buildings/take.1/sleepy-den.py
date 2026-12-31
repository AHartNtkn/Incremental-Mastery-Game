"""The den: a log wing on the left, under its own green roof."""


def draw(k):
    k.box("darkwood", -4.7, .25, 0, 2.3, 2.1, 1.85)
    for i in range(3):
        mat = "lightwood" if i % 2 == 0 else "wood"
        k.rod(mat, -4.7, .25, .3 + i * .6, .3, 2.4)
    k.disc("cream", -4.7, -.15, 1.05, .66, .1)
    k.disc("window", -4.7, -.22, 1.05, .5, .1)
    k.box("cream", -4.7, -.25, .55, .1, .05, 1.0)
    k.box("cream", -4.7, -.25, 1.0, 1.0, .05, .14)
    k.gable("greenblock", -4.7, -.25, 1.85, 2.5, 2.7, .7, ridge="x")
