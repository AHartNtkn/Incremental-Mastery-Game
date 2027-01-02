"""The champion's cup, standing on the middle of the bar between the two heaviest plates."""

BAR_Z, BAR_Y = 6.0, 1.4


def draw(k):
    k.box("yellow", 0, BAR_Y - .2, BAR_Z + .2, .56, .3, .18)
    k.box("yellow", 0, BAR_Y - .2, BAR_Z + .38, .2, .2, .32)
    k.cone("yellow", 0, BAR_Y - .1, BAR_Z + .68, .22, .52, .8)
    for side in (-1, 1):
        k.box("brass", side * .45, BAR_Y - .2, BAR_Z + .92, .14, .2, .5)
