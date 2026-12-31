"""A great red arrow on top of the counter, pointing up."""


def draw(k):
    k.box("redblock", 0, .3, 8.8, .75, .15, 1.25)
    k.gable("redblock", 0, .3, 10.0, 2.2, .15, .95)
