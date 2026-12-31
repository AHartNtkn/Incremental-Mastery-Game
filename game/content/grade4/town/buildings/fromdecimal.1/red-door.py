"""A cherry-red front door with a round window and a brass knob."""


def draw(k):
    k.box("red", 1.6, -.22, 0, 1.2, .05, 1.8)
    k.disc("cream", 1.6, -.26, 1.3, .32, .03, no_shadow=True)
    k.disc("window", 1.6, -.29, 1.3, .22, .02, no_shadow=True)
    k.box("brass", 1.98, -.26, .65, .22, .04, .25)
