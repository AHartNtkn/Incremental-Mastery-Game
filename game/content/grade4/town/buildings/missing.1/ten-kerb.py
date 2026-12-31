"""A kerb of exactly ten little blocks along the front."""


def draw(k):
    for i in range(10):
        kw = {} if i % 2 else {"colour": "#ffeea2"}
        k.box("red" if i % 2 else "yellow", -5.13 + 1.14 * i, -1.95, 0, .98, .5, .36, **kw)
