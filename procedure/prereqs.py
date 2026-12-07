"""A problem's own prerequisite skills (P, locked, "Made for this skill"; design.md "What it is" and A5).

Each problem has its own set of prerequisite skills: the skill's own, plus any others the problem's writer
chose to use. The writer chooses by writing the problem; which skills it then needs follows from its worked
solutions, so it is computed here and never typed (locked, "Values come only from agreed constraints"). Every subject's problems
tool calls `needs_of` on each problem and stores what it returns with the problem; the game poses the
problem only once the player has learned every skill in it (game/src/core/problems.ts).

A unit a worked solution uses outside the skill and the skills it contains is the new unit of exactly one
skill: that skill is needed. Of the skills needed, only those no other one contains are kept: the rest are
learned on the way to them. A needed skill that contains the skill itself is refused, since the skill would
then add nothing to the problem's set, which is all a problem may exercise.
"""


class Refused(Exception):
    pass


def below(nodes, nid):
    """Every node the node contains (its prerequisites, transitively)."""
    out, todo = set(), list(nodes[nid]["prereqs"])
    while todo:
        x = todo.pop()
        if x not in out:
            out.add(x)
            todo += nodes[x]["prereqs"]
    return out


def contained_units(nodes, base, nid):
    """The units a problem of the node may use with no prerequisite of its own: the base, the node's own
    unit and components, and those of every node it contains."""
    out = set(base) | set(nodes[nid]["components"]) | {nodes[nid]["newUnit"]}
    for x in below(nodes, nid):
        out |= set(nodes[x]["components"]) | {nodes[x]["newUnit"]}
    return out


def needs_of(nodes, base, nid, used):
    """(needs, inside): the skills beyond the node's own prerequisites that a problem whose worked solutions
    use the units `used` needs, sorted, none containing another; and every skill in the problem's whole
    prerequisite set, the node excluded (what it may not merely be a problem of). Raises Refused where a unit
    is no skill's, or where a needed skill contains the node."""
    owners = {}
    for x, n in nodes.items():
        owners.setdefault(n["newUnit"], []).append(x)
    extra = set(used) - contained_units(nodes, base, nid)
    need = set()
    for u in sorted(extra):
        who = owners.get(u, [])
        if len(who) != 1:
            raise Refused(f"it uses {u}, which {'no skill teaches' if not who else 'several skills name as their own: ' + ', '.join(sorted(who))}")
        if nid in below(nodes, who[0]):
            raise Refused(f"it needs {who[0]}, which contains this skill, so the skill would add nothing to the problem's prerequisites")
        need.add(who[0])
    under = {y for x in need for y in below(nodes, x)}
    need -= under
    inside = below(nodes, nid) | need | under
    return sorted(need), inside


def least(needs):
    """The indices of the problems (by their `needs`, lists of skills) whose prerequisite set contains no other
    problem's strictly: the ones a lesson can open on (design.md A5). Where some problem needs nothing, those
    that need nothing."""
    sets = [frozenset(n or ()) for n in needs]
    return [i for i, s in enumerate(sets) if not any(t < s for t in sets)]


def floor(needs):
    """How many problems are posable to a player who has just opened the lesson and learned nothing more, at
    the fewest: over each least prerequisite set, the problems whose sets it covers. Where some problem needs
    nothing, the problems that need nothing. This is the count held to POOL_PROBLEMS."""
    sets = [frozenset(n or ()) for n in needs]
    return min((sum(t <= sets[i] for t in sets) for i in least(needs)), default=0)
