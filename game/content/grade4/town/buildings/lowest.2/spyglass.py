"""A long brass telescope on three legs, pointing up and out over the town."""


def draw(k):
    for x in (-2.05, -1.35):
        k.leaning("black", x, 6.82, -1.7, 7.45, 1.8, .12, .12)
    k.leaning("black", -1.7, 6.82, -1.7, 7.45, 1.75, .12, .12)
    k.leaning("black", -1.37, 7.21, -1.46, 7.3, 1.7, .16, .25)                       # eyepiece
    k.leaning("brass", -1.44, 7.28, -1.88, 7.74, 1.7, .22, .25, colour="#ffee60")    # long tube
    k.leaning("brass", -1.86, 7.72, -2.07, 7.94, 1.65, .4, .35, colour="#ffee60")    # its wide end
