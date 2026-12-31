"""A blackboard eraser lying among firs like a fallen stone."""


def draw(k):
    k.turned("eraser", -.4, 1.6, 0, 4.4, 1.9, 1, .16)
    k.turned("lightwood", -.4, 1.6, 1, 4.4, 1.9, .6, .16)
    k.tree(-3.2, 3, kind="fir")
    k.tree(2.9, 2.6, kind="fir", size=1.15)
    k.on_ground(lambda: k.cyl("chalk", 1.6, .6, 0, .9, .05))
