"""A brass tap on the jug, with a red handle."""


def draw(k):
    gold = "#ffe28a"
    k.disc("brass", -1.9, .25, 1.7, .4, .25, colour=gold)
    k.box("brass", -2.35, -.1, 1.55, 1.1, .35, .4, colour=gold)     # the pipe, out and to the left
    k.box("brass", -2.75, -.15, 1.15, .34, .35, .7, colour=gold)     # and down to the mouth
    k.box("brass", -2.3, -.05, 1.95, .16, .15, .4, colour=gold)
    k.box("red", -2.3, -.1, 2.35, .85, .2, .32)
