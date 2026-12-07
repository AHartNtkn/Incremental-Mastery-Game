"""Book I's end states for the route search (procedure/routes.py; note 158 §2).

Book I's written-anchor checkers (`anchor`, `aux`, `suppose` in productions.py) judge an anchor's stored trace:
that its declared rule is its one taught step. That is a check that the anchor isolates its atom (P step 4),
not an end state, so a route the search finds is judged here by what the anchor asks for: its family's goal,
the statement it concludes. A route passes when its last result states every fact of the goal (`norm`, as
`_family_check` reads a goal); a decision's anchor, when it decides the option its stored step decides. A sampled family's checker (`family`) reads the steps for the points a
construction names, so no end state is given for it here and the search does not judge one.

No `apply` is given: Book I's step builder completes a step beyond its inputs (a triangle's vertices, the
points a parallel is written with) and runs each production under the figure's readings (tools/trace.py
`Trace.step`), which the search does not reproduce. So the search's closure misses those productions'
results, a finished closure certifies nothing, and a route it finds is a candidate for the step builder to
replay (procedure/routes.py).
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from trace import P  # noqa: E402


def end_state(family, problem):
    """judge(givens, params, result) for a written anchor's family, or None. A goal that is a statement (a fact
    or a conjunction) is reached when the last result states every fact of it; a goal that is a decision
    (`decide`) is reached by the option its stored step decides, which its production computes from the
    figure. A construction's goal (its new points with the facts they carry) is reached by its facts."""
    if family.get("kind") != "anchor" or family.get("goal") is None:
        return None
    goal = family["goal"]
    if isinstance(goal, dict) and "facts" not in goal:
        if "decide" not in goal:
            return None
        steps = (problem.get("traces") or [{}])[0].get("steps") or []
        if not steps:
            return None
        want = steps[-1].get("result")
        return lambda g, params, r: r == want
    facts = [goal] if P.is_fact(goal) else P.facts_of(goal)
    if not facts:
        return None
    want = [P.norm(f) for f in facts]

    def judge(g, params, r):
        have = P.facts_of(r)
        return bool(have) and all(f in have for f in want)
    return judge
