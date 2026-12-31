"""A wooden boarding deck along the front."""
def draw(k):
    k.on_ground(lambda: k.box("lightwood", 0, -1.9, 0, 8.2, 1.5, .12))
