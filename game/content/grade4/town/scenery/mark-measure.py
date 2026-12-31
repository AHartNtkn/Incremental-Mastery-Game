"""A signpost with rulers for arms."""


def draw(k):
    k.box("darkwood", 0, .5, 0, .3, .3, 4.2)
    k.box("ruler", .75, .36, 3.2, 2.3, .16, .7)
    k.box("ruler", -.7, .36, 2.2, 2.1, .16, .7)
    k.ball("brass", 0, .65, 4.3, .3)
    k.cyl("cream", 0, .65, 0, .6, .25)
