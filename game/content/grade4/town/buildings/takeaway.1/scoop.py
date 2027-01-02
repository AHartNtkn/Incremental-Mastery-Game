"""The great scoop: a deep dark-grey bucket with a rounded back and five square teeth, heaped with all fifteen blocks."""
GREY = "#777078"


def draw(k):
    def box(x0, x1, z0, z1, y=-.7, d=1.0):
        k.box("metal", (x0 + x1) / 2, y, z0, x1 - x0, d, z1 - z0, colour=GREY)
    pts = [(.7, 2.3), (3.35, 2.3), (4.2, 2.45), (4.75, 2.82), (4.98, 3.32), (.7, 3.32)]      # flat floor, curved back
    planes = [((0, -1, 0), .7), ((0, 1, 0), .3)]
    for (ax, az), (bx, bz) in zip(pts, pts[1:] + pts[:1]):
        nx, nz = bz - az, ax - bx
        l = (nx * nx + nz * nz) ** .5
        planes.append(((nx / l, 0, nz / l), (nx * ax + nz * az) / l))
    k.poly("metal", planes, (.7, -.7, 2.3), (4.98, .3, 3.32), colour=GREY)
    box(.7, 1.06, 3.32, 4.3, -.6, .8)                                     # the low front lip of the open top
    box(4.82, 4.98, 3.32, 5.75, -.6, .8)                                  # the tall back, held by the arm
    k.box("metal", 2.84, -.74, 3.02, 4.28, .05, .22)                      # a bright rim
    for i in range(4):
        x = .72 + i * .88
        k.box("metal", x + .23, -.7, 1.72, .46, .4, .58, colour=GREY)
