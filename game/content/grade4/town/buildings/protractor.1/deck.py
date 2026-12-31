"""A wooden boarding deck across the front, with a red carpet to the door."""

def draw(k):
    def deck():
        k.box("lightwood", 0, -1.7, 0, 5.7, 1.5, .12)
        k.box("red", 0, -1.7, .02, 1.6, 1.45, .12)
    k.on_ground(deck)
