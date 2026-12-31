"""Loading Quay: a plank forecourt with a red and white edge."""


def draw(k):
    def planks():
        k.box("wood", -2.0, -1.55, 0, 5.8, 1.25, .12)
        for i in range(6):
            k.box("cream" if i % 2 else "redblock", -4.41 + .98 * i, -2, 0, .98, .45, .16)
    k.on_ground(planks)
