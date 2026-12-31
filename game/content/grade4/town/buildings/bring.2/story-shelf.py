"""Story Shelves: nine books shared onto three shelves, three on each."""

LIFE = dict(does="story", at=(.15, -.55, 0), face="back")


def draw(k):
    x = .05
    k.box("lightwood", x, -.35, 1.05, 1.0, .35, 2.15)
    for z in (1.15, 1.83, 2.51):
        k.box("darkwood", x, -.38, z, .84, .08, .62)
        for i, mat in enumerate(("red", "yellow", "green")):
            k.box(mat, x - .26 + .26 * i, -.45, z, .18, .1, .5)
