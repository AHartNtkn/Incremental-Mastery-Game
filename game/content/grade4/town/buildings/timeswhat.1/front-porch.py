"""A white ground floor, a teal door and a striped porch roof over it."""


def draw(k):
    for x in (-.95, .95):
        k.box("cream", x, -.05, 0, .3, .05, 2.3)
    k.door(0, -.03, 0, mat="teal", step=False)
    k.awning(0, 0, 3.05, 2.2, "teal", "white", d=.45)
