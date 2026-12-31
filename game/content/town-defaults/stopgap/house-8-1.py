"""Two cardboard boxes, one on the other. It stands in for a building 8 units wide that isn't drawn yet."""


def draw(k):
    k.box("card", 0, 0, 0, 5.6, 4, 3)
    k.box("card", -.5, .5, 3, 4, 3, 2.8)
    k.box("tape", -.5, .44, 3, .7, 3.1, 2.86)
    k.door(1.4, 0, mat="white")
    k.windows((-1.7, -.2), 0, .9)
    k.window(-1.5, .5, 4)
    k.window(.6, .5, 4)
