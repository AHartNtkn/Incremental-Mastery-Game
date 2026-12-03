"""Split and anchor (procedure P steps 3 and 4; note 15 §7.3, §7.17 item 2).

    python3 content/grade4/procedure/tools/split_anchor.py   (after build.py)

Split. Σ_D is the set of non-base step types on the stored traces. Every
step type here is an execution, an inference, a recognition or a decision
keyed by its goal and the option picked; each has a single-step problem in
𝒬 that contains it and no other step type (its own single-step gate, §7.15
items 9–10), so no two step types are inseparable and every atom is one
step type. No merge is made, so no stopping certificate is needed.

Anchor. Order the atoms so that each has an anchor: a bank problem whose
atoms are that atom plus earlier ones. Sampled problems are used first: in
each round, every atom that some sampled problem isolates on top of the
atoms already ordered is placed (in order of first use on the traces). When
no sampled problem isolates a new atom, an anchor is written where it is
missing (§7.3 step 4): the single-step problem of one atom, chosen from the
sampled problem with the fewest atoms not yet ordered (ties: the bank's
order), and among its new atoms the one used first on its trace. The
written anchors are bank problems of the family `step:<production>`, with
the inputs that step had on that trace.
"""
import json, re, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
sys.path.insert(0, str(HERE))
import teacher
sys.path.insert(0, str(PROC.parents[2] / "procedure"))
import construct  # noqa: E402

P = teacher.P


def main():
    """The split and the order are procedure/construct.py's (the one implementation of §7.3 steps 3-4);
    this tool supplies only the subject's single-step anchor problem (single_step below)."""
    bdir = PROC / "bank"
    for f in bdir.glob("anchor-*.json"):
        f.unlink()
    fpath = PROC / "domain" / "families.json"
    fams = [f for f in json.loads(fpath.read_text()) if not f["id"].startswith("step:")]
    bank = [json.loads(f.read_text()) for f in sorted(bdir.glob("*.json"))]
    R = construct.rows(bank, P)
    spl = construct.split(R, P)

    def write(atom, row, rule):
        qid, method = row.split("/", 1)
        q = next(b for b in bank if b["id"] == qid)
        steps = next(t for t in q["traces"] if t["method"] == method)["steps"]
        st = next(s for s in steps if s["rule"] == rule)
        a = single_step((qid, method), st, bank)
        a["written_anchor"] = atom
        return a

    # note 77 rule 3: a decision's Θ is the sampled bank's input tuples plus its declared domain
    inputs = construct.decision_inputs([q for q in bank if not q.get("written_anchor")], P)
    an = construct.anchor_order(R, construct.atom_of(spl), write, P, inputs=inputs)
    written = an["problems"]
    # Every atom gets a single-step problem, so each node of the DAG has an item to pose: where no bank problem
    # does that atom's step alone, one is written from its first use on the traces (the DAG's C3 gate).
    aof = construct.atom_of(spl)
    base = set(P.BASE)
    alone = set()
    for q in bank + written:
        for t in q.get("traces") or []:
            us = {aof.get(st["rule"]) for st in t["steps"] if st["rule"] not in base}
            if len(us) == 1:
                alone |= us
    for atom in sorted(spl["atoms"]):
        if atom in alone or atom in an["local"] or atom in an["constant"]:   # not units (note 77 rule 3, note 137)
            continue
        rules = set(spl["atoms"][atom]["steps"])
        hit = next(((q["id"], t["method"], st["rule"]) for q in bank if not q.get("written_anchor")
                    for t in q.get("traces") or [] for st in t["steps"] if st["rule"] in rules), None)
        if hit:
            w = write(atom, f"{hit[0]}/{hit[1]}", hit[2])
            if all(x["id"] != w["id"] for x in written):
                written.append(w)
    # a finite step is posed whole (note 137): its single-step problem carries its declared domain as Θ
    fin = construct.finite_units(aof, P, construct.guess_bound(), inputs)
    for q in written:
        if q.get("written_anchor") in fin and "theta" not in q:   # a decision's Θ is already set (note 77 rule 3)
            q["theta"] = fin[q["written_anchor"]]["domain"]
    for q in written:
        (bdir / f"{q['id']}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False) + "\n")
        rule = q["family"].split(":", 1)[1]
        fams.append({"id": q["family"], "givens": list(q["givens"]), "requested": f"the result of one step of {rule}",
                     "params": {}, "fixed": {}, "checker": q["family"], "method": None,
                     "written": "anchor written where missing (P step 4)",
                     **({"theta": q["theta"]} if "theta" in q else {})})
    fpath.write_text(json.dumps(fams, indent=1, ensure_ascii=False) + "\n")
    (PROC / "split.json").write_text(json.dumps(spl, indent=1) + "\n")
    (PROC / "anchors.json").write_text(json.dumps({"order": an["order"], "anchors": an["anchors"], "constant": an["constant"], "local": an["local"]}, indent=1) + "\n")
    print(f"{len(spl['atoms'])} atoms, {len(an['order']) - len(an['problems'])} anchored by sampled problems, "
          f"{len(written)} single-step problems written, {len(an['local'])} local (note 137)")


# Anchor reasons in the learner's terms, from what the anchor shows (review 3 L1, review 4): v the inputs,
# r the result. A rule not listed keeps its source reason when that names only what is shown.
def _j(x):
    return json.dumps(x, ensure_ascii=False)

SAY = {
    "add.decide_carry": lambda v, r: f"the column adds to {v[0]}, which is 10 or more: carry",
    "add.decide_no_carry": lambda v, r: f"the column adds to {v[0]}, less than 10: no carry",
    "ang.decide_inner": lambda v, r: f"the base ray points {v[0]}: read the scale that is 0 on that side, the inner one",
    "ang.decide_outer": lambda v, r: f"the base ray points {v[0]}: read the scale that is 0 on that side, the outer one",
    "card.decide_fits_high": lambda v, r: f"the card is {'equal to' if v[0] == '=' else 'less than'} the greatest number's digit in this place: it fits",
    "card.decide_fits_low": lambda v, r: f"the card is {'equal to' if v[0] == '=' else 'more than'} the least number's digit in this place: it fits",
    "card.decide_too_big": lambda v, r: "the card is more than the greatest number's digit in this place: too big",
    "card.decide_too_small": lambda v, r: "the card is less than the least number's digit in this place: too small",
    "card.decide_high_binds": lambda v, r: "the card equals the greatest number's digit here: that bound still limits the next place",
    "card.decide_high_free": lambda v, r: "the card is below the greatest number's digit here: that bound no longer limits the next place",
    "card.decide_places_free": lambda v, r: "the cards make fewer places than the greatest number in the range: that bound limits no place",
    "card.decide_low_binds": lambda v, r: "the card equals the least number's digit here: that bound still limits the next place",
    "card.decide_low_free": lambda v, r: "the card is above the least number's digit here: that bound no longer limits the next place",
    "cmp.decide_same_places": lambda v, r: "the numbers have the same number of places: line the places up",
    "cmp.decide_more_places": lambda v, r: "one number has more places: it is the larger",
    "cmp.digits": lambda v, r: f"compare the digits {v[0]} and {v[1]}: {v[0]} {r} {v[1]}",
    "cnt.choose": lambda v, r: f"a number to try between {v[0]} and {v[1]}: {r}" if len(v) == 2 else f"a number to try below {v[0]}: {r}",
    "cnt.intervals": lambda v, r: f"count the equal intervals on the line: {r}",
    "cnt.meth_choose": lambda v, r: "find a number in the range by choosing one and checking it against both bounds",
    "cnt.meth_next": lambda v, r: "find a number in the range by counting one past the bound",
    "cnt.parts": lambda v, r: f"count the equal parts the shape is cut into: {r}",
    "dist.decide_from_number": lambda v, r: "the candidate is below the number: take the candidate from the number",
    "dist.decide_from_candidate": lambda v, r: "the candidate is above the number: take the number from the candidate",
    "div.decide_divide": lambda v, r: f"{v[0]} is at least {v[1]}: make groups of {v[1]}",
    "div.decide_zero": lambda v, r: f"{v[0]} is less than {v[1]}: no group of {v[1]}, write 0",
    "fac.decide_try": lambda v, r: f"{v[0]} is below the last partner, {v[1]}, and at most 9: try it",
    "fac.decide_stop": lambda v, r: f"{v[0]} has reached the last partner, {v[1]}, or the tables are done: stop",
    "fac.pick_side": lambda v, r: f"try {r} as a side of a rectangle with area {v[0]}",
    "frac.decide_scale_both": lambda v, r: f"neither {v[0]} nor {v[1]} is a multiple of the other: use {v[0]} × {v[1]}",
    "frac.meth_numerators": lambda v, r: (f"{v[0]}/{v[1]} and {v[2]}/{v[3]} have the same number of parts: compare the sizes of the parts" if v[0] == v[2] else
                                          f"{max(v[0], v[2])} parts is a multiple of {min(v[0], v[2])}: the numbers of parts can be made the same, so compare the sizes of the parts"
                                          if max(v[0], v[2]) % min(v[0], v[2]) == 0 else
                                          f"{v[0]} and {v[2]} parts can be made the same, {v[0]} × {v[2]} each, so compare the sizes of the parts"),
    "ord.next": lambda v, r: f"{v[0]} comes next of those left, by the rankings ({', '.join(str(x) for x in v[1:])})",
    "ord.place": lambda v, r: f"place {v[0]} in gap {r} of the row from its start, where the comparisons put it",
    "frac.meth_half": lambda v, r: f"compare {v[0]}/{v[1]} and {v[2]}/{v[3]} each with one half",
    "frac.decide_same": lambda v, r: f"both are in {teacher.parts_name(v[0])}: the parts are already the same size",
    "cmp.decide_take": lambda v, r: "the new one is closer than the best so far: take it" if v[0] == "<" else "the new one is no closer: keep the one you have",
    "fac.decide_go_on": lambda v, r: "it does not divide with nothing left: no pair, go on",
    "rnd.meth_digit": lambda v, r: f"round {v[0]:,} to the nearest {v[1]:,} by the next digit to the right",
    "rnd.meth_halfway": lambda v, r: f"round {v[0]:,} to the nearest {v[1]:,} by the halfway number between the multiples",
    "pv.place_ratio": lambda v, r: f"{v[0]:,} is {r:,} times {v[1]:,}: the same digit, {len(str(r)) - 1} {'place' if r == 10 else 'places'} further left",
    "frac.meth_one": lambda v, r: f"compare {v[0]}/{v[1]} and {v[2]}/{v[3]} each with one whole",
    "frac.meth_gap": lambda v, r: f"{v[0]}/{v[1]} and {v[2]}/{v[3]} are each {v[1] - v[0]} {'part' if v[1] - v[0] == 1 else 'parts'} short of a whole: compare the pieces missing",
    "frac.meth_common": lambda v, r: f"put {v[0]}/{v[1]} and {v[2]}/{v[3]} over a common denominator",
    "ins.decide_here": lambda v, r: "the new one is greater than the one it was compared with: place it just after it",
    "ins.decide_lower": lambda v, r: "the new one is less than the one it was compared with: go lower",
    "rect.meth_one": lambda v, r: f"a rectangle with area {v[0]}, other than {v[1]} by {v[2]}: take 1 by {v[0]}",
    "rect.meth_recall": lambda v, r: f"a rectangle with area {v[0]}, other than {v[1]} by {v[2]}: recall a times fact with product {v[0]}",
    "rect.meth_divide": lambda v, r: f"a rectangle with area {v[0]}, other than {v[1]} by {v[2]}: choose a side and divide {v[0]} by it",
    "meth.subtract_each": lambda v, r: f"{v[0][0]} less {', '.join(map(str, v[0][1:]))}: take each away in turn",
    "meth.add_known_first": lambda v, r: f"{v[0][0]} less {', '.join(map(str, v[0][1:]))}: add the known parts first",
    "meth.each_then_add": lambda v, r: "two kinds bought in the same number: multiply each, then add",
    "meth.combine_first": lambda v, r: "two kinds bought in the same number: add the prices, then multiply once",
    "ord.meth_line_up": lambda v, r: f"order {', '.join(f'{x:,}' for x in v)}: line them up by place",
    "ord.meth_insert": lambda v, r: f"order {', '.join(f'{x:,}' for x in v)}: insert them one by one",
    "meth.sum_first": lambda v, r: f"{v[0]} times each of {', '.join(map(str, v[1:]))}: add them, then multiply",
    "meth.times_each": lambda v, r: f"{v[0]} times each of {', '.join(map(str, v[1:]))}: multiply each, then add",
    "pv.all_zero": lambda v, r: "every digit in this column is 0: write 0",
    "scale.one_interval": lambda v, r: f"the level is 1 interval up, and one interval is worth {v[1]:,}",
    "frac.via_numerators": lambda v, r: f"{v[0]}/{v[1]} and {v[2]}/{v[3]} have the same number of parts: compare the sizes of the parts, {r}",
    "meth.add_sides": lambda v, r: f"the sides are {', '.join(map(str, v[0]))}: add the four sides",
    "meth.double_sum": lambda v, r: f"the sides are {', '.join(map(str, v[0]))}: add a length and a width, then double",
    "meth.recall_factor": lambda v, r: (lambda x: f"recall the fact: {x[1]} × ? = {x[0]}")(v[0] if len(v) == 1 else v),
    "meth.divide": lambda v, r: (lambda x: f"divide: {x[0]} ÷ {x[1]}")(v[0] if len(v) == 1 else v),
    "mix.decide_make_whole": lambda v, r: f"{v[0]} parts are at least the {v[1]} in a whole: make wholes",
    "mix.decide_keep": lambda v, r: f"{v[0]} parts are fewer than the {v[1]} in a whole: keep the fraction",
    "mix.decide_wholes_differ": lambda v, r: "the wholes are not equal: they settle which is larger",
    "mix.decide_wholes_equal": lambda v, r: "the wholes are equal: compare the fractions",
    "mix.meth_wholes": lambda v, r: "add or subtract the wholes and the parts separately",
    "mix.meth_convert": lambda v, r: "turn each mixed number into parts first",
    "mul.double": lambda v, r: f"double {v[0]}: {v[0]} × 2 = {r}",
    "ord.by_digit": lambda v, r: f"rank the digits {', '.join(map(str, v))} from smallest (0): {', '.join(map(str, r))}",
    "ord.by_places": lambda v, r: f"rank the numbers by how many places they have ({', '.join(map(str, v))}): {', '.join(map(str, r))}",
    "ord.decide_next_place": lambda v, r: "some numbers are tied so far: compare the next place",
    "ord.decide_settled": lambda v, r: "no numbers are tied: the order is settled",
    "pv.count_places": lambda v, r: f"count the places in the chart: {r}",
    "pv.decide_term": lambda v, r: f"the digit is {v[0]}, not 0: write its value",
    "pv.decide_no_term": lambda v, r: "the digit is 0: no term",
    "pv.ones": lambda v, r: f"the ones digit of {v[0]} stays: {r}",
    "pv.tens": lambda v, r: f"the tens of {v[0]} are carried: {r}",
    "pv.place_of": lambda v, r: f"find the {v[1]} in the chart: it is in place {r} (0 is the ones)",
    "pv.split": lambda v, r: f"write {v[0]:,} in the place-value chart, one digit per place",
    "rnd.decide_down": lambda v, r: f"the digit to the right is {v[0]}, less than 5: round down",
    "rnd.decide_up": lambda v, r: f"the digit to the right is {v[0]}, 5 or more: round up",
    "sub.decide_lend_here": lambda v, r: f"the next place holds {v[0]}, not 0: take one here",
    "sub.decide_look_further": lambda v, r: "the next place holds 0: look further left",
    "sub.decide_regroup": lambda v, r: f"{v[0]} is less than {v[1]}: regroup",
    "sub.decide_no_regroup": lambda v, r: f"{v[0]} is at least {v[1]}: no regroup",
    "sub.lend": lambda v, r: f"take one from {v[0]}: {r}",
    "test.is_less": lambda v, r: f"the relation is {v[0]}: {'less' if r else 'not less'}",
    "test.is_greater": lambda v, r: f"the relation is {v[0]}: {'greater' if r else 'not greater'}",
    "test.is_equal": lambda v, r: f"the relation is {v[0]}: {'equal' if r else 'not equal'}",
}

# A decision is one production whatever it picks (note 77): its reason is the one written for the option
# its result is (the table above keeps one entry per option, under the names productions.py MERGED keeps).
_BY_OPTION = {}
for _old, (_canon, _pick) in P.MERGED.items():
    if _old in SAY:
        _BY_OPTION.setdefault(_canon, {})[_pick] = SAY.pop(_old)
# An option no entry covers takes the general reason below, like a rule not listed.


def single_step(key, st, bank):
    qid, method = key
    q = next(b for b in bank if b["id"] == qid)
    givens = {}
    # resolve the step's inputs to values on the trace it comes from
    res = {s["id"]: s["result"] for s in next(t for t in q["traces"] if t["method"] == method)["steps"]}
    for i, ref in enumerate(st["inputs"]):
        ref, _, comp = ref.partition("#")
        kind, _, name = ref.partition(":")
        v = q["givens"][name] if kind == "given" else res[name]
        if comp:
            v = v[int(comp)]
        givens[f"in{i}"] = v
    # the anchor poses the step alone: the decision its source trace wrote before it is not in it, so the
    # source's order (`after`) does not carry over
    step = {k: v for k, v in st.items() if k != "after"}
    step["id"] = "s1"
    # the reason in the anchor's own terms: the original reason names things from its problem (review 2, D23)
    shown = ", ".join(json.dumps(givens[f"in{i}"], ensure_ascii=False) if not isinstance(givens[f"in{i}"], dict)
                      else "the " + ("clause" if "asks" in givens[f"in{i}"] else "picture") for i in range(len(st["inputs"])))
    # the original reason when everything it names is on the anchor (its numbers are among the inputs and
    # the result, and it names no quantity of the story); otherwise a reason from the anchor's own inputs
    nums = set(re.findall(r"\d[\d,]*(?:\.\d+)?", json.dumps([givens, st["result"]], ensure_ascii=False).replace(",", "")))
    said = set(x.replace(",", "") for x in re.findall(r"\d[\d,]*(?:\.\d+)?", st["reason"]))
    vals = [givens[f"in{i}"] for i in range(len(st["inputs"]))]
    say = SAY.get(st["rule"]) or _BY_OPTION.get(st["rule"], {}).get(st["result"] if isinstance(st["result"], str) else None)
    try:
        said_here = say(vals, st["result"]) if say else None
    except (TypeError, IndexError, KeyError):     # the table's reason reads another shape of inputs
        said_here = None
    if said_here:
        step["reason"] = said_here
    elif st["rule"].startswith("rel.") and st["rule"][4:] in teacher.REL_WHY:
        step["reason"] = "the clause reads: " + teacher.REL_WHY[st["rule"][4:]](st["result"])
    elif said <= nums and not re.search(r"\b(the (total|candidate|number|area|parts|sides|wholes|terms|minutes|hours|best|first|second|third|lower|middle|upper|next|base)|that|these)\b", st["reason"]):
        step["reason"] = st["reason"]
    elif st.get("kind") == "decision":
        step["reason"] = f"{st['result']}: it turns on whether {st['feature']} (here {shown})"
    else:
        step["reason"] = f"from {shown}, the result is {json.dumps(st['result'], ensure_ascii=False)}"
    step["inputs"] = [f"given:in{i}" for i in range(len(st["inputs"]))]
    return {"id": f"anchor-{st['rule']}", "family": f"step:{st['rule']}", "numbers": f"written (the inputs of {qid} step {st['id']})",
            "params": {}, "givens": givens, "traces": [{"method": "taught", "answer": "step:s1", "steps": [step]}]}


if __name__ == "__main__":
    main()
