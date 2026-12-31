"""A tall red pennant on a pole behind the foot of each slide."""


def draw(k):
    for side in (-1, 1):
        foot = 1.9 if side < 0 else 1.45          # it stands on the slide's far rail
        k.box("black", side * 5.45, 1.5, foot, .14, .14, 4.3 - foot)
        k.box("red", side * 4.95, 1.5, 3.4, .9, .08, .85)
        k.box("yellow", side * 5.45, 1.5, 4.3, .26, .14, .22)
