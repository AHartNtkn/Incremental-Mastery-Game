"""A long moat in front, parted before the door; its crocodile is alive (life/acts/moat-crocodile@perimeter.1.ts)."""


def draw(k):
    def water():
        for s in (-1, 1):
            k.box("cream", s * 3.45, -1.95, 0, 5.0, 1.25, .08)
            k.box("water", s * 3.42, -1.8, .02, 4.76, .95, .08)
    k.on_ground(water)
