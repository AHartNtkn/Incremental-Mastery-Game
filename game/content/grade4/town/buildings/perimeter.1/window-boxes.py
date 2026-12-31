"""One long box under each pair of windows, brimming with pink flowers that spill over its front."""


def draw(k):
    for s in (-1, 1):
        x = s * 2.875
        k.box("terracotta", x, -.42, .3, 2.6, .3, .3)
        for i in range(6):                                     # full heads of blossom, shoulder to shoulder
            a = x - 1.08 + i * .432
            k.ball("pink", a, -.42, .66 + .07 * (i % 2), .27)
            k.ball("leaf", a + .22 if i < 5 else a, -.52, .48, .17)
            if i in (0, 5):                                    # spilling down the front
                k.ball("pink", a, -.54, .4, .15)
                k.ball("leaf", a + .1, -.54, .32, .11)
