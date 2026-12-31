"""Take-Off Pigeons: they roost on the roof that is only drawn. There were three; one has flown, leaving its shape."""
LIFE = dict(does="feed pigeons", at=(1.0, -.95, 0), face="back")


def draw(k):
    for x, z in ((.6, 8.45), (1.85, 7.45)):                                   # two still sitting
        for leg in (-.12, .18):
            k.box("orange", x + leg, -.5, z - .2, .11, .12, .4)
        k.ball("purple", x, -.55, z + .42, .36)
        k.box("purple", x - .42, -.62, z + .28, .42, .2, .22)                 # tail
        k.ball("metal", x + .3, -.75, z + .84, .25)
        k.box("orange", x + .6, -.9, z + .74, .24, .14, .18)
        k.box("black", x + .36, -1.0, z + .84, .12, .08, .12)
    x, z = 3.5, 8.0                                                           # and one taking off
    k.ball("purple", x, -.5, z, .28)
    k.ball("metal", x + .26, -.66, z + .22, .2)
    k.box("orange", x + .5, -.8, z + .14, .2, .12, .14)
    for side in (-1, 1):
        k.leaning("purple", x, z + .05, x + .7 * side, z + .65, -.45, .24, .2)
