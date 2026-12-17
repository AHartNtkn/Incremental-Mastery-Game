"""Grade 4: rect_area_less_rects_split's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The method cuts the part of the rectangle the ones inside leave uncovered
into rectangles and adds their areas. Lengths, rectangles and set-up steps are written as in rect_area_less_rects.py,
whose helpers this file uses.
"""
import importlib.util as _u
import pathlib as _p

_spec = _u.spec_from_file_location("_rect_area_less_rects", _p.Path(__file__).with_name("rect_area_less_rects.py"))
_m = _u.module_from_spec(_spec)
_spec.loader.exec_module(_m)
_left, _split_check, _bag, _drop = _m._left, _m._split_check, _m._bag, _m._drop

RULES = {
    "rect_area_less_rects_split": {
        "result": {
            "words": "the area of the rectangle less the areas of the rectangles inside it, each area its length "
                     "times its width; with sides in different units, all counted in the smallest unit they name, "
                     "giving the area in that unit's squares",
            "run": _left,
        },
        "split_rest": {
            "words": "the part of the rectangle the ones inside leave uncovered, cut into rectangles: each [side, "
                     "side], a side being a length or [a length, the part of it taken off]",
            "check": _split_check,
        },
        "add": {
            "words": "an area as a sum of rectangles' areas, set up: each rectangle's [length, width], the products to "
                     "add",
            "run": lambda pieces: [list(p) for p in pieces],
            "same": lambda v: _bag(_bag(_drop(x) for x in p) for p in v),
        },
    },
}
