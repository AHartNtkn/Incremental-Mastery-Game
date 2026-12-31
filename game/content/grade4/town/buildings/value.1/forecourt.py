"""The pink and white forecourt."""


def draw(k):
    k.on_ground(lambda: [k.box("pinkchalk" if i % 2 else "chalk", -2.625 + i * .75, -1.95, 0, .75, .9, .1) for i in range(8)])
