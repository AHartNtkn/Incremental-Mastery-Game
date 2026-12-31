"""Ten hopping spots painted along the front: three red, five yellow, two blue."""


def draw(k):
    def spots():
        for i, mat in enumerate(["red"] * 3 + ["yellow"] * 5 + ["blue"] * 2):
            k.cyl(mat, -3.06 + i * .68, -1.72, 0, .27, .1)
    k.on_ground(spots)
