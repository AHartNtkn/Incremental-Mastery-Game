"""Quarters Label: the wrapper gets its label, saying what the house shows: one is four quarters."""

LIFE = dict(does="count", at=(-.05, -1.0, 0), face="back")


def draw(k):
    k.box("red", 0, -.14, 2.05, 4.46, .08, 1.52)
    k.box("white", 0, -.2, 2.11, 4.22, .08, 1.43, text="1=4/4", ink="darkwood", letter=2)
