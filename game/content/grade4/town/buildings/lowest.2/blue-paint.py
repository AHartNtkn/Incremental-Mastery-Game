"""The wooden ground floor painted bright blue. The door keeps its wooden surround."""


def draw(k):
    for s in (-1, 1):
        k.box("blue", s * 1.835, -.02, 0, 1.57, .05, 1.66)
