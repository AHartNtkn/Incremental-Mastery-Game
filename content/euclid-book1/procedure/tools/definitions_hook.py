"""What Book I's skill definitions add for a step posed alone (procedure/definitions.py, step_extra).

A pick unit pick:<goal>:<rule> is tested both ways (note 149 R2): its problems hold sites where the
rule, on some binding, concludes the statement the goal needs, and sites where it has a binding
concluding a statement of the goal's kind but none concluding the one needed, where the player
commits that it is not the card. Nothing here reads the anchor's figure.
"""


def step_extra(anchor, proc):
    unit = anchor.get("written_anchor") or ""
    if not unit.startswith("pick:"):
        return {}
    goal, rule = unit[len("pick:"):].rsplit(":", 1)   # a goal may hold a colon, a rule never does
    return {"outcomes": {
        "applies": f"{rule}, on some binding, concludes the statement of kind {goal} that is needed; "
                   f"the player commits {rule} with that binding",
        "does_not_apply": f"{rule} has a binding concluding a statement of kind {goal}, but none concluding "
                          f"the one needed; the player commits that {rule} is not the card",
        "both": "every posing of the unit holds sites of both outcomes (note 149 R2)"}}
