"""The sorting hall behind the gate: a teal wall with two tall windows, so that the parcels stand out."""


def draw(k):
    k.box("teal", 0, 2.2, 0, 4.0, .4, 4.9)
    for x in (-1.5, 1.5):
        k.window(x, 2.2, 2.9, .45, 1.5)
