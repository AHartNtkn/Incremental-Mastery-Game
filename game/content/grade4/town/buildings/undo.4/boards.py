"""Three broad pink-chalk landing boards, leading to the door."""


def draw(k):
    for z in (2.35, 3.71, 5.07):
        k.box("pinkchalk", -1.12, .05, z - .12, 4.16, .06, .26)
