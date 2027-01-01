"""Two giant pencils stand as posts at the corners."""


def draw(k):
    for side in (-1, 1):
        x = side * 1.87
        k.cyl("pink", x, -.2, .4, .22, .45)
        k.cyl("metal", x, -.2, .85, .23, .3)
        k.cyl("yellow", x, -.2, 1.15, .22, 5.0)
        k.cone("bread", x, -.2, 6.15, .22, .08, .75)
        k.cone("black", x, -.2, 6.9, .1, .0, .35)
