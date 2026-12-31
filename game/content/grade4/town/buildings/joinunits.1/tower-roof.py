"""A pointed roof for the lookout, with a brass ball on top."""


def draw(k):
    k.pyramid("navy", 0, -.22, 10.35, 3.3, 1.9, 1.25, no_shadow=True)
    k.ball("brass", 0, .73, 11.75, .28)
