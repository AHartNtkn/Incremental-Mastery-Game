"""Figures as the things themselves (P "A source's story is presentation"): points, not descriptions.

Coordinates are those of the source's drawing (y up), moved so the figure's least x and y are 0. Where the
drawing is on a grid they are in grid units; otherwise in points (1/72 in), rounded to 0.1. A drawing's
lengths and angles are what the figure shows; a length or measure the source labels is given beside it.

    poly(pts)                 {"polygon": [[x, y], ...]}: a closed figure, vertices in order
    drawing(...)              several parts in one picture, moved together: polygon, polygons, path(s) (open
                              polylines), segments,
                              rays ([origin, a point it passes through]), lines (two points on each),
                              curves (polylines), points ({name: [x, y]})
Facts the source states rather than draws (a side's length, which sides are equal or parallel, a line of
symmetry) are given as keys beside the figure: labels {side index: length} (side i runs from vertex i to
vertex i + 1), equal [[i, j], ...], parallel [[i, j], ...], right [vertex index, ...], line [[x, y], [x, y]].
Shapes given only by attributes, with nothing drawn, are attribute counts: sides, equal_sides, right_angles,
acute_angles, obtuse_angles, parallel_pairs, perpendicular_pairs, symmetry_lines. A condition is the same
keys with a value or [op, value].
"""


def _pts(v):
    if isinstance(v, (list, tuple)) and len(v) == 2 and all(isinstance(c, (int, float)) for c in v):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from _pts(x)
    elif isinstance(v, (list, tuple)):
        for x in v:
            yield from _pts(x)


def _move(v, dx, dy, grid):
    if isinstance(v, (list, tuple)) and len(v) == 2 and all(isinstance(c, (int, float)) for c in v):
        x, y = v[0] - dx, v[1] - dy
        return [round(x / grid) if grid != 1 else round(x, 1), round(y / grid) if grid != 1 else round(y, 1)]
    if isinstance(v, dict):
        return {k: _move(x, dx, dy, grid) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_move(x, dx, dy, grid) for x in v]
    return v


def drawing(grid=1, **parts):
    """Parts of one picture, moved together so the least x and y are 0. grid: the drawing's grid size, when
    it has one, so coordinates come out in grid units."""
    shapes = {k: v for k, v in parts.items() if k in ("polygon", "polygons", "segments", "rays", "lines", "line", "curves", "path", "paths", "points")}
    pts = list(_pts(shapes))
    dx, dy = min(p[0] for p in pts), min(p[1] for p in pts)
    out = {}
    for k, v in parts.items():
        out[k] = _move(v, dx, dy, grid) if k in shapes else v
    return out


def poly(pts, grid=1, **facts):
    return drawing(grid=grid, polygon=pts, **facts)


def regular(n, r=30.0, start=90.0):
    """The vertices of a regular n-gon of radius r, the first at angle `start` (degrees)."""
    import math
    return [(round(r * math.cos(math.radians(start + 360 * k / n)), 1), round(r * math.sin(math.radians(start + 360 * k / n)), 1)) for k in range(n)]


def star(n, r_out, r_in, start=90.0):
    """An n-pointed star: points at radius r_out, inner corners at r_in."""
    import math
    pts = []
    for k in range(2 * n):
        r = r_out if k % 2 == 0 else r_in
        a = math.radians(start + 180 * k / n)
        pts.append((round(r * math.cos(a), 1), round(r * math.sin(a), 1)))
    return pts


def arc(cx, cy, r, a0, a1, step=15):
    """Points on a circle's arc from angle a0 to a1 (degrees)."""
    import math
    n = int(abs(a1 - a0) // step)
    return [(round(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), 1), round(cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), 1)) for k in range(n + 1)]


def img(pts):
    """Points read off a page image (y down) as y-up points."""
    return [(x, -y) for x, y in pts]
