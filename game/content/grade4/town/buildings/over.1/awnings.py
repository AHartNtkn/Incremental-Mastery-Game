"""Tape Awnings: striped like a measuring tape, over both windows."""

LIFE = dict(does="admire", at=(0, -1.1, 0), face="back")


def draw(k):
    for x in (-2.3, 2.3):
        k.awning(x, -.12, 2.35, 1.7, "red", "white", .4)
