"""The line the rows are added under, made grand: gold, with a knob at every place."""

C = 1.3


def draw(k):
    k.box("yellow", 0, -.36, 2.75, 8.1, .36, .4)
    for i in range(7):
        k.ball("yellow", (i - 3) * C, -.42, 3.02, .25)
    for i in range(6):
        k.box("red", (i - 2.5) * C, -.4, 2.84, .7, .05, .22)
