"""What Book I's skill definitions add for a step posed alone (procedure/definitions.py, step_extra).

A where-to-apply unit aux:<step> is the choice of where to apply the step (a construction, a mark, or a
proposition's binding) so that the step it is for can be applied after it: one rule, whose argument is
that step (note 151 §4; tools/purposes.py finds the step). Its problems pose the step with what it is for,
across the steps its product can serve. Supposing the contrary is posed with its argument (note 51).

A pick unit pick:<goal>:<rule> (goal "any" where the rule concludes one statement) is tested both ways (note 149 R2): its problems hold sites where the
rule, on some binding, concludes the statement the goal needs, and sites where it has a binding
concluding a statement of the goal's kind but none concluding the one needed, where the player
commits that it is not the card. Its rivals are the library's cards that can conclude a statement of the
needed kind. Nothing here reads the anchor's figure or the sample.
"""


def rivals(unit):
    """The cards of the step library that can conclude a statement of the kind the pick needs: a card is a
    rival where it has a binding concluding such a statement (P §7.15 item 13), so the union of the menus at
    which any caller in the subject makes the pick lies within these. Read from the productions' declared
    conclusions and relations alone, never from the sample, so a skill's definition does not change when a
    problem is sampled (procedure/tasks.md §3)."""
    import sys
    from trace import P
    goal, rule = unit[len("pick:"):].rsplit(":", 1)
    if goal != "any":
        kinds = set(goal.split("+"))
    else:
        kinds = P.PRODUCTIONS[rule]["concludes"]
        rel = P.RELATION.get(rule)
        kinds = None if kinds is None and rel is None else set(kinds) if kinds is not None else {"rel:" + rel}

    def can(card, k):
        c, rel = P.PRODUCTIONS[card]["concludes"], P.RELATION.get(card)
        if k.startswith("rel:"):
            return c is None and (rel is None or rel == k[4:]) or c is not None and any(x.startswith(k[4:] + ":") for x in c)
        return (c is None or k in c) and (rel is None or k.startswith(rel + ":"))
    cards = sorted(r for r, p in P.PRODUCTIONS.items() if r != rule and r not in P.BASE and not r.startswith("rec.")
                   and p["role"] in ("infer", "recognize", "execute") and "ports" in p)
    return [c for c in cards if kinds is None or any(can(c, k) for k in kinds)]


def step_extra(anchor, proc):
    unit = anchor.get("written_anchor") or ""
    if unit.startswith("aux:"):
        rule = unit[len("aux:"):]
        return {"aux": {"step": rule,
                        "skill": f"choosing where to apply {rule} (which points, lines or premises it takes, or where "
                                 f"its object is made) so that the step it is made for can be applied after it; each "
                                 f"problem poses the step with what it is for and the readings between them, the "
                                 f"inputs of {rule} left for the player to choose. The rule's argument is the step it is "
                                 f"made for, and it ranges over every step of the step library that {rule}'s product "
                                 f"can serve (note 147 §4; note 151 §4)"}}
    if unit == "suppose":
        return {"suppose": "supposing the contrary of the statement needed, on its own figure, and arguing from it to "
                           "a contradiction; each problem poses the supposition with the argument it opens (note 51)"}
    if not unit.startswith("pick:"):
        return {}
    goal, rule = unit[len("pick:"):].rsplit(":", 1)   # a goal may hold a colon, a rule never does
    # "any": the card concludes one statement, of whatever kind the needed one is (note 149 R1)
    kind = "the needed statement's kind" if goal == "any" else f"kind {goal}"
    return {"rivals": rivals(unit), "outcomes": {
        "applies": f"{rule}, on some binding, concludes the statement that is needed"
                   + ("" if goal == "any" else f", of {kind}") + "; "
                   f"the player commits {rule} with that binding",
        "does_not_apply": f"{rule} has a binding concluding a statement of {kind}, but none concluding "
                          f"the one needed; the player commits that {rule} is not the card (the production "
                          f"pick.not, its step carrying pick.card = {rule})",
        "both": "every posing of the unit holds sites of both outcomes (note 149 R2)"}}
