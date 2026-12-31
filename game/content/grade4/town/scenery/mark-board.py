"""The school bell on its post."""


def draw(k):
    k.box("wood", 0, .3, 0, .34, .34, 4)
    k.box("wood", .6, .3, 3.7, 1.6, .3, .26)
    k.leaning("wood", .1, 2.9, .9, 3.7, .32, .18, .24)
    k.cone("brass", 1, .45, 2.5, .62, .28, .9)
    k.ball("brass", 1, .45, 3.35, .3)
    k.ball("darkwood", 1, .35, 2.45, .16)
    k.cyl("chalk", 0, .45, 0, .6, .3)
