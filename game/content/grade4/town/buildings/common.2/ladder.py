"""A ladder up to the top bunk."""


def draw(k):
    for x in (3.1, 3.76):
        k.leaning("lightwood", x + .1, 0, x - .1, 4.2, -.75, .2, .15)
    for i in range(5):
        k.box("lightwood", 3.44, -.72, .5 + i * .75, .84, .14, .16)
