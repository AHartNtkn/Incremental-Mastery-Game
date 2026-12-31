"""The next few coins waiting their turn, under the snout."""


def draw(k):
    for i in range(3):
        k.cyl("brass" if i % 2 else "yellow", 3.5, -1.0, i * .28, .7, .28)
