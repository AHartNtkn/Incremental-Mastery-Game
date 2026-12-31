"""The taller stack of coins waiting its turn, by the tail end."""


def draw(k):
    for i in range(4):
        k.cyl("brass" if i % 2 else "yellow", -3.95, -1.15, i * .28, .7, .28)
