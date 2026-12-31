"""The book press, first day: a screw press on a plain house squashes just the 12÷3 flat; the 2 + beside it stands tall."""


def draw(k):
    k.box("lightwood", -1.02, 0, 0, 7.86, 3.0, 3.0)
    k.box("cream", -1.02, -.08, 3.0, 7.9, 3.1, .2)
    k.door(0, 0, 0, mat="red")
    k.windows((-4.1, -2.8), 0, .6)

    # The part of the sum that waits: one tall slate, untouched.
    k.box("darkwood", -3.7, .45, 3.2, 2.5, .45, 2.9)
    k.box("board", -3.7, .4, 3.35, 2.38, .06, 2.6, text="2+", ink="white", letter=3)

    # The division, squashed in the bed of the press: its slate bulges out at both ends.
    k.box("red", 0, .1, 3.2, 5.0, 1.0, .45)
    for x in (-1.65, 1.65):
        k.ball("board", x, .75, 4.4, .46, 1.4)
    k.box("board", 0, .3, 3.65, 3.8, .6, 1.75)
    # 12 ÷ 3, set wide apart with its ÷ in yellow, all of it clear under the plate.
    for x, w, t, ink in ((-1.0, 1.4, "12", "white"), (.4, .6, "÷", "yellow"), (1.4, .6, "3", "white")):
        k.box("board", x, .29, 3.8, w, .01, 1.4, text=t, ink=ink, letter=2)
    k.box("metal", 0, .25, 5.4, 4.1, .8, .4)
    # The press: two thin posts, a beam, the screw and a plain bar to turn it.
    for x in (-2.3, 2.3):
        k.box("red", x, .55, 3.65, .34, .34, 3.3)
    k.box("red", 0, .4, 6.8, 5.0, .6, .6)
    k.cyl("metal", 0, .65, 5.8, .3, 2.5)
    k.rod("metal", 0, .65, 8.3, .16, 2.2)
    for x in (-1.1, 1.1):
        k.ball("yellow", x, .65, 8.3, .3)
