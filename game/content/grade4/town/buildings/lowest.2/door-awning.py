"""Striped Awning: six stripes over the door, two red and then a yellow, twice."""

LIFE = dict(does="admire", at=(0, -1.0, 0), face="back")


def draw(k):
    y, z, d = -.12, 2.42, .5
    for i in range(6):
        mat, colour = ("yellow", "#ffdd00") if i % 3 == 2 else ("red", "#e16052")
        left = -1.2 + .4 * i
        k.poly(mat, [((0, -.6, .8), -.6 * (y - d) + .8 * (z - .75 * d)), ((0, 1, 0), y), ((0, 0, -1), .95 * d - z), ((-1, 0, 0), -left), ((1, 0, 0), left + .4)],
               (left, y - d, z - .95 * d), (left + .4, y, z), colour=colour)
        k.ball(mat, left + .2, y - d, z - .85 * d, .16, colour=colour)
