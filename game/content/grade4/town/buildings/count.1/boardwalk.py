"""A plank boardwalk along the front, for watching from."""


def draw(k):
    def boards():
        k.box("wood", 0, -1.9, 0, 5.6, 1.45, .04)
        for i in range(8):
            k.box("lightwood", -2.45 + i * .7, -1.84, 0, .6, 1.35, .08)
    k.on_ground(boards)
