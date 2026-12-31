"""A glass lift that whisks people up, never down."""


def draw(k):
    k.box("blueblock", 4.05, .6, 0, 1.4, 1.7, 6.6)
    k.box("cream", 4.05, .5, 6.6, 1.5, 1.9, .2)
    k.box("redblock", 4.05, .9, 6.8, 1.0, 1.0, .6)
    k.box("window", 4.05, .54, .2, 1.0, .08, 6.1)
    k.box("yellow", 4.05, .48, 3.8, .95, .08, 1.6)
    k.box("window", 4.05, .44, 4.35, .65, .06, .75)
    k.box("black", 4.05, .5, 5.4, .14, .06, .9)
    k.box("white", 4.05, .46, .8, .3, .06, 1.4)
    k.gable("white", 4.05, .45, 2.2, 1.0, .07, .8)
