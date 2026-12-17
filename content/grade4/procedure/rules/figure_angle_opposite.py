"""Grade 4: figure_angle_opposite's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Figures, angles and measures are written as in figure_angle.py, whose
helpers and result rule this method shares: it answers the same question, so its result is the same; only its
steps differ. It takes only figures where the angle asked for lies between two crossing lines and the angle across
the point from it is known (or marked right).
"""
import importlib.util as _iu
import pathlib as _pl

_spec = _iu.spec_from_file_location("rules_figure_angle_shared", _pl.Path(__file__).with_name("figure_angle.py"))
_fa = _iu.module_from_spec(_spec)
_spec.loader.exec_module(_fa)


def _across(figure, find):
    """The two rays of the angle across the point from the angle asked for, or None where its rays aren't on two
    different lines."""
    meet, lines, _ = _fa._rays(figure)
    other = {r: (l[1] if r == l[0] else l[0]) for l in lines for r in l}
    line_of = {r: i for i, l in enumerate(lines) for r in l}
    x, y = _fa._ends(find, meet)
    if x not in line_of or y not in line_of or line_of[x] == line_of[y]:
        return None
    return frozenset((other[x], other[y]))


def _takes(figure, known, find, **_):
    """The angle asked for is between two crossing lines, and the angle across from it is known."""
    across = _across(figure, find)
    return across is not None and any(frozenset((x, y)) == across for x, y, _m in _fa._known(figure, known))


RULES = {
    "figure_angle_opposite": {
        "result": {
            "words": "the measure of the angle asked for: the measure of the known angle across the point from it",
            "check": _fa._find_check,
            "takes": _takes,
        },
        "opposite": {
            "words": "the measure of the angle across the point from a known angle between two crossing lines: it "
                     "equals the known angle",
            "check": _fa._opposite_check,
        },
    },
}
