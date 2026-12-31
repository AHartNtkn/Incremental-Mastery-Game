"""A pointed red roof on top of each tower."""

def draw(k):
    for x in (-3.45, 3.45):
        k.gable("red", x, -.25, 7.0, 1.1, .4, 1.0, colour="#ff7000")
