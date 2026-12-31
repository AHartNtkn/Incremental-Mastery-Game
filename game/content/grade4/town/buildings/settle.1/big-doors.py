"""A pair of tall red doors with golden knobs."""


def draw(k):
    k.door(0, -.06, z=.15, h=1.6, mat="red", step=False)
    k.box("black", 0, -.25, .15, .1, .04, 1.6)
    for x in (-.22, .22):
        k.box("brass", x, -.28, .85, .18, .06, .28)
