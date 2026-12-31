"""An open shelter with a pointed roof and a gold knob over a station's end of the track; the two station roofs use it."""


def shelter(k, B, side, mat):
    x, foot, deep = side * B["STATION"], B["FOOT"], B["PLATFORM"]
    for dx in (-1.1, 1.1):
        k.box("darkwood", x + dx, -.35, foot, .24, .24, 2.6)
        k.box("darkwood", x + dx, deep - .2, foot, .24, .2, 2.6)
    k.box("cream", x, -.55, foot + 2.6, 2.7, deep + .75, .22)
    k.pyramid(mat, x, -.55, foot + 2.82, 2.7, deep + .75, 1.6)
    k.ball("yellow", x, (deep + .2) / 2 - .2, foot + 4.55, .26)
