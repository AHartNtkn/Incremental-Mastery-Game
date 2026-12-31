"""A green gable over the gate, with the depot's round badge: a parcel."""


def draw(k):
    k.box("cream", 0, -.14, 7.8, 2.7, .8, .2)
    k.gable("green", 0, -.08, 8.0, 2.6, .8, 1.3)
    k.disc("cream", 0, -.18, 8.5, .48, .1)
    k.box("card", 0, -.26, 8.27, .52, .1, .46)
    k.box("red", 0, -.3, 8.27, .14, .1, .46)
