"""The edge of the roof becomes one giant book lying flat: blue covers, and its cream pages between."""


def draw(k):
    k.box("blue", -1.02, -.25, 2.5, 7.86, .25, .22)
    k.box("white", -.9, -.2, 2.72, 7.6, .2, .52)
    for z in (2.86, 3.05):
        k.box("tape", -.9, -.23, z, 7.6, .03, .05)
    k.box("blue", -1.02, -.25, 3.24, 7.86, .25, .22)
    k.box("blue", -4.65, -.3, 2.5, .6, .3, .96)
    for z in (2.7, 3.15):
        k.box("yellow", -4.65, -.32, z, .6, .02, .12)
