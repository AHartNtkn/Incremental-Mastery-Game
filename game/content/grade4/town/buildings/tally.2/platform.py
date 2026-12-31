"""The lifting boards: a wooden platform with a cream edge before the door."""


def draw(k):
    k.on_ground(lambda: k.box("cream", 0, -1.9, 0, 3.7, 1.5, .06))
    k.on_ground(lambda: k.box("lightwood", 0, -1.78, 0, 3.45, 1.26, .09))
