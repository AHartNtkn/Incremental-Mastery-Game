"""The left reel, wound full of ribbon."""


def draw(k):
    x = -5.0
    k.cyl("navy", x, 0, .45, .75, 2.2)
    k.cyl("lightwood", x, 0, 2.65, 1.0, .4)
    k.cyl("cream", x, 0, 3.05, .9, 2.6)
    for z in (3.05, 5.4):
        k.cyl("red", x, 0, z, .92, .25)
