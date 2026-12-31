"""Midnight-blue shutters on both front windows."""

def draw(k):
    for x in (-1.95, 1.95):
        for side in (-.87, .87):
            k.box("navy", x + side, -.1, .71, .42, .1, 1.53)
