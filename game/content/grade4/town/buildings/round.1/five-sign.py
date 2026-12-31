"""Five or More: the rule, over the door."""
LIFE = dict(does="story", at=(-.5, -.6, 0), face="right")


def draw(k):
    k.sign("5+", 0, -.05, 2.05, 1.5, 1.4, "yellow", letter=2)
