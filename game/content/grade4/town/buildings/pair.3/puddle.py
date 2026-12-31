"""A puddle with a yellow rubber duck."""


def draw(k):
    def water():
        for x, r in ((-3.6, .5), (-1.85, .5)):
            k.cyl("water", x, -1.42, 0, r * .66, .06)
        k.box("water", -2.72, -1.75, 0, 1.9, .66, .06)
    k.on_ground(water)
    k.ball("yellow", -2.8, -1.6, .18, .3, colour="#ffff66")
    k.ball("yellow", -2.55, -1.65, .34, .22, colour="#ffff66")
    k.box("orange", -2.24, -1.7, .3, .26, .14, .14)
    k.box("black", -2.48, -1.85, .4, .1, .05, .15)
