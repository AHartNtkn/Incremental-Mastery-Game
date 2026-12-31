"""The spectacles' arms grow into two great pencils, hung point down."""


def draw(k):
    top, foot = 5.7, 1.5
    for x in (-4.45, 4.45):
        k.cyl("pink", x, .4, top - .55, .36, .55)
        k.cyl("metal", x, .4, top - .9, .4, .35)
        k.cyl("yellow", x, .4, foot + .8, .36, top - .9 - foot - .8)
        k.cone("bread", x, .4, foot + .25, .12, .36, .55)
        k.cone("black", x, .4, foot, 0, .12, .25)
