"""A bouncy striped mat at the foot of each slide."""


def draw(k):
    def mats():
        for x in (-5.08, 5.08):
            for i in range(3):
                k.box("cream" if i == 1 else "red", x, -1.75 + .48 * i, 0, 1.65, .48, .3)
    k.on_ground(mats)
