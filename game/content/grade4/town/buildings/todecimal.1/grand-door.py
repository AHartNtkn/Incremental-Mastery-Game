"""A wide red double door under a blue and white canopy."""


def draw(k):
    k.box("cream", 0, -.6, 0, 2.3, .12, 1.95)
    for x in (-.46, .46):
        k.box("red", x, -.66, 0, .86, .1, 1.75)
        k.box("brass", x * .3, -.7, .8, .14, .08, .24)
    k.gable("blue", 0, -.75, 1.85, 2.6, .3, .5, ridge="y")
