"""What Book I's skill definitions add for a step posed alone (procedure/definitions.py, step_extra).

A where-to-apply unit aux:<step>:<rule> is the choice of where to apply the step (a construction, a mark,
or a proposition's binding) so that <rule> can be applied after it (tools/purposes.py; note 147 §4): its
problems pose the step with what it is for. Supposing the contrary is posed with its argument (note 51).

A pick unit pick:<goal>:<rule> is tested both ways (note 149 R2): its problems hold sites where the
rule, on some binding, concludes the statement the goal needs, and sites where it has a binding
concluding a statement of the goal's kind but none concluding the one needed, where the player
commits that it is not the card. Nothing here reads the anchor's figure.
"""


_MENUS = {}


def union_menu(unit, proc):
    """The union of the menus at which any stored worked solution makes this pick: the cards its problems
    present (P §7.15 item 13: "The choice's gate must present the union of the menus at which any caller
    makes that pick"). Rule names only, nothing of any figure."""
    if not _MENUS:
        import json

        def walk(sts):
            for x in sts:
                yield x
                yield from walk(x.get("expansion") or [])
        for f in sorted((proc / "bank").glob("*.json")):
            for t in json.loads(f.read_text())["traces"]:
                for x in walk(t["steps"]):
                    pk = x.get("pick")
                    if isinstance(pk, dict) and isinstance(pk.get("menu"), list):
                        k = f"pick:{pk.get('goal')}:{pk.get('card') or x.get('rule')}"
                        _MENUS.setdefault(k, set()).update(pk["menu"])
    return sorted(_MENUS.get(unit, ()))


def step_extra(anchor, proc):
    unit = anchor.get("written_anchor") or ""
    if unit.startswith("aux:"):
        rule, purpose = unit[len("aux:"):].split(":", 1)
        return {"aux": {"step": rule, "for": purpose,
                        "skill": f"choosing where to apply {rule} (which points, lines or premises it takes, or where "
                                 f"its object is made) so that {purpose} can be applied after it; each problem poses "
                                 f"the step with what it is for, the step {purpose} and the readings between them, the "
                                 f"inputs of {rule} left for the player to choose (note 147 §4)"}}
    if unit == "suppose":
        return {"suppose": "supposing the contrary of the statement needed, on its own figure, and arguing from it to "
                           "a contradiction; each problem poses the supposition with the argument it opens (note 51)"}
    if not unit.startswith("pick:"):
        return {}
    goal, rule = unit[len("pick:"):].rsplit(":", 1)   # a goal may hold a colon, a rule never does
    return {"menu": union_menu(unit, proc), "outcomes": {
        "applies": f"{rule}, on some binding, concludes the statement of kind {goal} that is needed; "
                   f"the player commits {rule} with that binding",
        "does_not_apply": f"{rule} has a binding concluding a statement of kind {goal}, but none concluding "
                          f"the one needed; the player commits that {rule} is not the card (the production "
                          f"pick.not, its step carrying pick.card = {rule})",
        "both": "every posing of the unit holds sites of both outcomes (note 149 R2)"}}
