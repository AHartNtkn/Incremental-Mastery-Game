"""Three lettered blocks, one on another."""


def draw(k):
    k.box("redblock", 0, .2, 0, 1.75, 1.6, 1.6, text="A", ink="white")
    k.box("yellowblock", .15, .3, 1.6, 1.6, 1.5, 1.5, text="B", ink="black")
    k.box("blueblock", -.1, .4, 3.1, 1.5, 1.4, 1.4, text="C", ink="white")
