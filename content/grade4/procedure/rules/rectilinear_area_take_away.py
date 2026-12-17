"""Grade 4: rectilinear_area_take_away's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The method sees the figure as the rectangle around it less rectangles
cut out of that: {"whole": [across, up] of the rectangle around, "less": the pieces cut out}, "?" for a length still
to be found. The figure and its lengths are written as in rectilinear_area's rules file, whose helpers this file
loads (by path, since rules files are loaded one by one).
"""
import importlib.util as _ilu
import pathlib as _pl

_spec = _ilu.spec_from_file_location("_rectilinear_area_helpers", _pl.Path(__file__).with_name("rectilinear_area.py"))
_h = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_h)


def _cut_out(result, sides, turns=None):
    return isinstance(result, dict) and _h._cut_ok(result, sides, turns)


def _fill_out(pieces, fill):
    if not isinstance(pieces, dict):
        raise ValueError("not a rectangle around the figure with pieces cut out")
    return _h._fill(pieces, fill)


RULES = {
    "rectilinear_area_take_away": {
        "result": {
            "words": "the figure's area: the area of the rectangle around it less the areas of the rectangles cut "
                     "out of that, each rectangle's area its two lengths multiplied",
            "run": _h._area,
        },
        "cut": {
            "words": "the rectangle around the figure and the rectangles to cut out of it to leave the figure, cut "
                     "along lines through the figure's corners, all across or all up and down; each rectangle's two "
                     "lengths, where the figure gives them, '?' where they are still to be found",
            "check": _cut_out,
        },
        "setup": {
            "words": "the rectangle around and the pieces cut out, with the lengths found for their '?'s in order: "
                     "each rectangle's two lengths, the pairs to multiply, the first area less the others",
            "run": _fill_out,
            "same": _h._pairs_same,
        },
    },
}
