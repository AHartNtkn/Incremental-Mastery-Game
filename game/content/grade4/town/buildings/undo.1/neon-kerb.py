"""A glowing pink and blue kerb along the very front."""


def draw(k):
    def kerb():
        for s in (-1, 1):
            for i in range(6):
                k.box("pink" if i % 2 else "teal", s * (.95 + .5 * i + .25), -2.0, 0, .5, .4, .15)
    k.on_ground(kerb)
