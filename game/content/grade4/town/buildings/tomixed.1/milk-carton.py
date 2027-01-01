"""A great carton of milk on the roof, for making more cocoa."""


def draw(k):
    k.box("white", -.2, .98, 6.82, 1.5, .8, 1.25)
    k.box("blue", -.2, .94, 7.15, 1.54, .84, .55)
    k.gable("white", -.2, .98, 8.07, 1.5, .8, .85)
    k.box("white", -.2, 1.3, 8.85, .5, .16, .3)
    k.ball("blue", -.2, .88, 8.4, .22, 1.3)
