"""A striped awning over the door."""


def draw(k):
    y, z, d, w = -.1, 2.18, .5, .4
    for i in range(5):
        left = -1.0 + i * w
        k.poly("white" if i % 2 else "red", [((0, -.6, .8), -.6 * (y - d) + .8 * (z - .75 * d)), ((0, 1, 0), y), ((0, 0, -1), .95 * d - z), ((-1, 0, 0), -left), ((1, 0, 0), left + w)],
               (left, y - d, z - .95 * d), (left + w, y, z))
        k.ball("white" if i % 2 else "red", left + w / 2, y - d, z - .8 * d, .2)
