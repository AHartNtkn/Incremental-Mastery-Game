"""What Book I's skill definitions add for a step posed alone (procedure/definitions.py, step_extra).

A where-to-apply unit aux:<step> is the choice of where to apply the step (a construction, a mark, or a
proposition's binding) so that the step it is for can be applied after it: one rule, whose argument is
that step (note 151 §4; tools/purposes.py finds the step). Its problems pose the step with what it is for,
across the steps it is made for in the stored worked solutions. Supposing the contrary is posed with its argument (note 51).

A pick unit pick:<goal>:<rule> (goal "any" where the rule concludes one statement) is tested both ways (note 149 R2): its problems hold sites where the
rule, on some binding, concludes the statement the goal needs, and sites where it has a binding
concluding a statement of the goal's kind but none concluding the one needed, where the player
commits that it is not the card. Nothing here reads the anchor's figure.
"""


_MENUS, _FOR = {}, {}


def _read(proc):
    """The menus at which each pick is made and the steps each where-to-apply choice is made for, over the
    stored worked solutions. Rule names only, nothing of any figure."""
    if _MENUS or _FOR:
        return
    import json
    import construct

    def walk(sts):
        for x in sts:
            yield x
            yield from walk(x.get("expansion") or [])
    for f in sorted((proc / "bank").glob("*.json")):
        for t in json.loads(f.read_text())["traces"]:
            for x in walk(t["steps"]):
                pk = x.get("pick")
                if isinstance(pk, dict) and isinstance(pk.get("menu"), list):
                    for k in construct.pick_keys(x):
                        _MENUS.setdefault(k, set()).update(pk["menu"])
                if construct.aux_key(x):
                    _FOR.setdefault(construct.aux_key(x), set()).add(x["aux"]["for"])


def union_menu(unit, proc):
    """The union of the menus at which any stored worked solution makes this pick: the cards its problems
    present (P §7.15 item 13: "The choice's gate must present the union of the menus at which any caller
    makes that pick")."""
    _read(proc)
    return sorted(_MENUS.get(unit, ()))


def made_for(unit, proc):
    """The steps the stored worked solutions make this choice for: the targets its problems range over."""
    _read(proc)
    return sorted(_FOR.get(unit, ()))


def step_extra(anchor, proc):
    unit = anchor.get("written_anchor") or ""
    if unit.startswith("aux:"):
        rule = unit[len("aux:"):]
        return {"aux": {"step": rule, "for": made_for(unit, proc),
                        "skill": f"choosing where to apply {rule} (which points, lines or premises it takes, or where "
                                 f"its object is made) so that the step it is made for can be applied after it; each "
                                 f"problem poses the step with what it is for and the readings between them, the "
                                 f"inputs of {rule} left for the player to choose. The rule's argument is the step it is "
                                 f"made for, and it ranges over every step of the step library that {rule}'s product "
                                 f"can serve; for lists the ones the worked solutions use, as evidence, not as the "
                                 f"range (note 147 §4; note 151 §4)"}}
    if unit == "suppose":
        return {"suppose": "supposing the contrary of the statement needed, on its own figure, and arguing from it to "
                           "a contradiction; each problem poses the supposition with the argument it opens (note 51)"}
    if not unit.startswith("pick:"):
        return {}
    goal, rule = unit[len("pick:"):].rsplit(":", 1)   # a goal may hold a colon, a rule never does
    # "any": the card concludes one statement, of whatever kind the needed one is (note 149 R1)
    kind = "the needed statement's kind" if goal == "any" else f"kind {goal}"
    return {"menu": union_menu(unit, proc), "outcomes": {
        "applies": f"{rule}, on some binding, concludes the statement that is needed"
                   + ("" if goal == "any" else f", of {kind}") + "; "
                   f"the player commits {rule} with that binding",
        "does_not_apply": f"{rule} has a binding concluding a statement of {kind}, but none concluding "
                          f"the one needed; the player commits that {rule} is not the card (the production "
                          f"pick.not, its step carrying pick.card = {rule})",
        "both": "every posing of the unit holds sites of both outcomes (note 149 R2)"}}
