"""Equal Stripes Awning: over the door, three stripes of each colour."""

LIFE = dict(does="chat", at=(-2.3, -.45, 0), face="right")


def draw(k):
    y, z, d, w = -.12, 3.05, .75, .32
    for i in range(6):
        left = -2.4 + i * w
        k.poly("yellow" if i % 2 else "red", [((0, -.6, .8), -.6 * (y - d) + .8 * (z - .75 * d)), ((0, 1, 0), y), ((0, 0, -1), .95 * d - z), ((-1, 0, 0), -left), ((1, 0, 0), left + w)],
               (left, y - d, z - .95 * d), (left + w, y, z))
