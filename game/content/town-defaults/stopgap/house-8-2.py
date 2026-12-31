"""A tall cardboard tube with a paper cone on top. It stands in for a building 8 units wide that isn't drawn yet."""


def draw(k):
    k.box("card", 1.4, .8, 0, 3, 3, 3)
    k.cyl("card", -1, 2, 0, 2, 6)
    k.cone("lightwood", -1, 2, 6, 2.4, .1, 2.6)
    k.door(1.6, .8, mat="white")
    k.window(-1, 0, 3.6)
    k.window(-1, 0, 1)
