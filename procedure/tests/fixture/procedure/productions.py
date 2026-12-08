# Toy subject for testing the procedure check: adding two-digit numbers.
PRODUCTIONS = {
    "base.add_digits": dict(role="execute", arity=2, run=lambda v: v[0] + v[1], in_bounds=lambda v: all(0 <= x <= 9 for x in v), gesture="drop_sum_tile", base="adding two digits"),
    "base.add3": dict(role="execute", arity=3, run=lambda v: v[0] + v[1] + v[2], in_bounds=lambda v: all(0 <= x <= 9 for x in v), gesture="drop_sum_tile3", base="adding three digits"),
    "u.write_ones": dict(role="execute", arity=1, run=lambda v: v[0] % 10),
    "u.carry": dict(role="execute", arity=1, run=lambda v: v[0] // 10),
    "u.compose": dict(role="execute", arity=2, run=lambda v: 10 * v[0] + v[1]),
}
SORTS = {"digit": lambda x: isinstance(x, int) and 0 <= x <= 9, "number": lambda x: isinstance(x, int) and x >= 0}
REFINE = {}
# the sort of carrier each input port takes (note 69 §5)
for _k, _sig in {"base.add_digits": [["digit", "digit"]], "base.add3": [["digit{3,3}"]], "u.write_ones": [["number"]],
                 "u.carry": [["number"]], "u.compose": [["digit", "digit"]]}.items():
    PRODUCTIONS[_k]["ports"] = _sig
BASE = {"base.add_digits", "base.add3"}
READERS = set()
CHECKERS = {"sum": lambda g, p, r: r == 10 * g.get("a10", 0) + g["a1"] + 10 * g.get("b10", 0) + g["b1"]}
# step types only one collected problem uses (P "A skill isn't one problem's quirk")
ONE_PROBLEM = {"u.carry": {"taught": "the fixture's material teaches carrying in its own right"}}
