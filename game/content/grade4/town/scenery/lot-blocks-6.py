"""A see-saw, and two blocks to sit on."""


def draw(k):
    k.gable("redblock", 0, 1.4, 0, 1.6, 1.2, 1.2)
    k.leaning("lightwood", -3, .7, 3, 1.9, 1.5, .24, 1)
    k.box("blueblock", -2.7, 1.55, .9, .875, .875, .875)
    k.box("greenblock", 2.9, .2, 0, .875, .875, .875)
    k.box("yellowblock", -1.6, 3.2, 0, 1.75, .875, .875)
    k.tree(3, 3.2, size=.9)
