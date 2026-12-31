"""The launch hall painted like the night sky, with stars and a ringed planet."""


def draw(k):
    for s in (-1, 1):
        # round the window, which is left clear
        for x, z, w, h in ((s * 1.165, 0, .29, 2.25), (s * 2.375, 0, .45, 2.25), (s * 1.73, 0, .84, .47), (s * 1.73, 1.79, .84, .46)):
            k.box("navy", x, -.04, z, w, .05, h)
        for x, z in ((2.42, 1.65), (1.12, .6), (1.55, 1.93), (2.05, .1), (2.4, .45), (1.15, 1.6)):
            k.box("lamp", s * x, -.07, z, .16, .04, .22, no_shadow=True)
