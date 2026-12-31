"""Fraction to decimal: a ruler standing on end, marked in ten equal floors, with a pointer at the tenth it reaches."""


def draw(k):
    k.box("lightwood", 0, 0, 0, 6.4, 3.6, 2.7)
    k.box("cream", 0, -.1, 2.7, 6.7, 3.8, .28)
    k.door(-1.9, 0, w=1.3, h=1.8, mat="blue")
    k.window(1.9, 0, .75, 1.2, 1.1)
    k.box("yellow", 0, -.35, 0, 1.8, 2.4, 11)
    for i in range(1, 11):
        long = i % 5 == 0
        k.box("darkwood", -.9 + (.55 if long else .35), -.4, i * 1.02, 1.1 if long else .7, .06, .15)
    # what it has reached: three tenths of it filled in
    k.box("red", .55, -.42, .12, .45, .08, 2.95)
    # the pointer that slides up it
    k.box("red", .1, -.75, 7, 2.6, .35, .5)
    k.pyramid("red", -1.5, -.75, 7, .5, .35, .5)
    k.box("black", 1.5, -.7, 5.4, .1, .1, 1.7)
    k.cyl("metal", 1.5, -.65, 4.6, .4, .9)
