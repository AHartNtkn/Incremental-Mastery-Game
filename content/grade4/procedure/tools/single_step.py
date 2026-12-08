"""One step posed alone, written as a problem in the bank's format, with its reason in its own terms.

Shared by the skill side (tools/split_anchor.py writes each atom's anchor) and the problem side
(tools/problems.py writes each problem of a skill that is one step): code only, it reads no file.
"""
import json
import pathlib
import re
import sys

import teacher

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "procedure"))
import construct  # noqa: E402

P = teacher.P


def _j(x):
    return json.dumps(x, ensure_ascii=False)


def _amount(x):
    """A value as the learner reads it: a fraction placed as (numerator, denominator) is n/d."""
    return f"{x[0]}/{x[1]}" if isinstance(x, (list, tuple)) and len(x) == 2 else str(x)

SAY = {
    "div.zero": lambda v, r: f"0 shared into {v[1]} groups: 0 in each",
    "mul.zero": lambda v, r: f"{v[0]:,} × {v[1]:,}: anything times 0 is 0",
    "fac.one": lambda v, r: f"1 × {v[0]:,} = {v[0]:,}: 1 and {v[0]:,} are a factor pair",
    "frac.as_whole": lambda v, r: f"{v[0]}/{v[1]} is every part of the whole: {r} whole",
    "test.equal": lambda v, r: f"{_amount(v[0])} and {_amount(v[1])}: {'the same' if r else 'not the same'}",
    "unit.compare": lambda v, r: f"a {v[0]} is {'bigger' if r == '>' else 'smaller' if r == '<' else 'the same'} than a {v[1]}",
    "sub.self": lambda v, r: f"{v[0]:,} take away {v[1]:,} leaves nothing: 0",
    "logic.and_not": lambda v, r: f"the first is {'true' if v[0] else 'false'} and the second is {'true' if v[1] else 'false'}: {'both hold as asked' if r else 'not as asked'}",
    "dec.in_units": lambda v, r: f"{v[0]} is {r:,} {'tenths' if v[1] == 10 else 'hundredths'}",
    "add.digit_on": lambda v, r: f"{v[0]} and {v[1]} more: count on from {v[0]} to {r}",
    "ang.read_inner": lambda v, r: f"the base ray points right: read the inner scale where the other ray crosses it: {r}",
    "ang.read_outer": lambda v, r: f"the base ray points left: read the outer scale where the other ray crosses it: {r}",
    "dec.read_model": lambda v, r: f"{v[0]['shaded']} of the {v[0]['parts']} equal parts are shaded: {r[0]} {'tenths' if r[1] == 10 else 'hundredths'}",
    "eq.write_product": lambda v, r: f"{v[0]} groups of {v[1]} make {v[2]}: {r}",
    "eq.write_total": lambda v, r: f"{v[0]} groups of {v[1]}, and the total {v[2]} is unknown: {r}",
    "frac.whole_as": lambda v, r: f"one whole cut into {v[0]} equal parts is all {v[0]} of them: {v[0]}/{v[0]}",
    "logic.and": lambda v, r: f"both must hold: {'they do' if r else 'they do not both hold'}",
    "unit.area": lambda v, r: f"the sides are in {v[0]['unit']}: the area is in square {r['square']}",
    "unit.perimeter": lambda v, r: f"the sides are in {v[0]['unit']}: the distance around is in {r}",
    "qty.groups_total": lambda v, r: f"{v[0]} of a size {v[1]}: the total is {v[0]} groups of {v[1]}",
    "qty.share": lambda v, r: f"{v[0]} cut into {v[1]} equal parts: one part times {v[1]} makes {v[0]}",
    "qty.how_many": lambda v, r: f"{v[0]} in parts of {v[1]}: the number of parts times {v[1]} makes {v[0]}",
    "geo.rect_sides_from": lambda v, r: f"a rectangle {v[0]} by {v[1]} has two sides of {v[0]} and two of {v[1]}",
    "add.decide_carry": lambda v, r: f"the column adds to {v[0]}, which is 10 or more: carry",
    "add.decide_no_carry": lambda v, r: f"the column adds to {v[0]}, less than 10: no carry",
    "add.carry": lambda v, r: f"the column adds to {v[0]}: keep the {r[0]} and carry {r[1]}",
    "card.decide_fits_high": lambda v, r: f"the card is {'equal to' if v[0] == '=' else 'less than'} the greatest number's digit in this place: it fits",
    "card.decide_fits_low": lambda v, r: f"the card is {'equal to' if v[0] == '=' else 'more than'} the least number's digit in this place: it fits",
    "card.decide_too_big": lambda v, r: "the card is more than the greatest number's digit in this place: too big",
    "card.decide_too_small": lambda v, r: "the card is less than the least number's digit in this place: too small",
    "card.decide_places_free": lambda v, r: ("the cards make fewer places than the greatest number in the range: that bound limits no place"
                                             if v[0] == "<" else f"the cards make {'as many' if v[0] == '=' else 'more'} places {'as' if v[0] == '=' else 'than'} the greatest number in the range: that bound still limits the first place"),
    "card.decide_binds": lambda v, r: "the card equals the bound's digit here: that bound still limits the next place",
    "card.decide_free": lambda v, r: f"the card is {'below' if v[0] == '<' else 'above'} the bound's digit here: that bound no longer limits the next place",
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
    "fac.decide_try": lambda v, r: f"{v[0]} is below the last partner, {v[1]}, and at most 9 (or its square is at most {v[2]}): try it",
    "fac.decide_stop": lambda v, r: f"{v[0]} has reached the last partner, {v[1]}, or the tables are done and its square is more than {v[2]}: stop",
    "fac.pick_side": lambda v, r: f"try {r} as a side of a rectangle with area {v[0]}",
    "frac.decide_scale_both": lambda v, r: f"neither {v[0]} nor {v[1]} is a multiple of the other: use {v[0]} × {v[1]}",
    "frac.meth_numerators": lambda v, r: (f"{v[0]}/{v[1]} and {v[2]}/{v[3]} have the same number of parts: compare the sizes of the parts" if v[0] == v[2] else
                                          f"{max(v[0], v[2])} parts is a multiple of {min(v[0], v[2])}: the numbers of parts can be made the same, so compare the sizes of the parts"
                                          if max(v[0], v[2]) % min(v[0], v[2]) == 0 else
                                          f"{v[0]} and {v[2]} parts can be made the same, {v[0]} × {v[2]} each, so compare the sizes of the parts"),
    "ord.next": lambda v, r: f"{v[0]} comes next of those left, by the rankings ({', '.join(str(x) for x in v[1:])})",
    "ord.place": lambda v, r: f"place {_amount(v[0])} where the comparisons put it: {'at the start of the row' if r == 0 else f'after the first {r}'}",
    "frac.meth_half": lambda v, r: f"compare {v[0]}/{v[1]} and {v[2]}/{v[3]} each with one half",
    "frac.decide_same": lambda v, r: f"both are in {teacher.parts_name(v[0])}: the parts are already the same size",
    "cmp.decide_take": lambda v, r: "the new one is closer than the best so far: take it" if v[0] == "<" else "the new one is no closer: keep the one you have",
    "fac.decide_go_on": lambda v, r: "it does not divide with nothing left: no pair, go on",
    "fac.decide_pair": lambda v, r: "it divides with nothing left: write the pair",
    "cmp.decide_next_place": lambda v, r: "these digits are equal: compare the next place",
    "cmp.decide_settled": lambda v, r: f"these digits differ ({v[0]}): that settles it",
    "cnt.decide_keep": lambda v, r: "the number is above the lower bound and below the upper one: keep it",
    "cnt.decide_try_again": lambda v, r: "the number is not inside both bounds: try another",
    "rnd.decide_down_half": lambda v, r: "the number is below the halfway number: round down",
    "rnd.decide_up_half": lambda v, r: f"the number is {'at' if v[0] == '=' else 'past'} the halfway number: round up",
    "cnt.next": lambda v, r: f"one more than {v[0]}: {r}",
    "cnt.shaded": lambda v, r: f"count the shaded parts: {r}",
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
    "frac.via_numerators": lambda v, r: f"{v[0]}/{v[1]} and {v[2]}/{v[3]} have the same number of parts: compare the sizes of the parts, {r}",
    "meth.add_sides": lambda v, r: f"the sides are {', '.join(map(str, v[0]))}: add the four sides",
    "meth.double_sum": lambda v, r: f"the sides are {', '.join(map(str, v[0]))}: add a length and a width, then double",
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
    "pv.place_of": lambda v, r: f"find the {v[1]} in the chart: it is in the {teacher.PLACE[r]} place",
    "pv.split": lambda v, r: f"write {v[0]:,} in the place-value chart, one digit per place",
    "rnd.decide_down": lambda v, r: f"the digit to the right is {v[0]}, less than 5: round down",
    "rnd.decide_up": lambda v, r: f"the digit to the right is {v[0]}, 5 or more: round up",
    "sub.decide_lend_here": lambda v, r: f"the next place holds {v[0]}, not 0: take one here",
    "sub.decide_look_further": lambda v, r: "the next place holds 0: look further left",
    "sub.decide_regroup": lambda v, r: f"{v[0]} is less than {v[1]}: regroup",
    "sub.decide_no_regroup": lambda v, r: f"{v[0]} is at least {v[1]}: no regroup",
    "add.fact": lambda v, r: f"add the two digits: {v[0]} + {v[1]} = {r}",
    "sub.fact": lambda v, r: f"take {v[1]} from {v[0]}: {v[0]} − {v[1]} = {r}",
    "mul.fact": lambda v, r: f"the times fact: {v[0]} × {v[1]} = {r}",
    "dec.write": lambda v, r: f"{v[0]} out of {v[1]} equal parts, written as a decimal: {r}",
    "eq.write_quotient": lambda v, r: f"{v[0]} shared into groups of {v[1]}, and the number of groups {v[2]} is unknown: {r}",
    "frac.cmp_like": lambda v, r: f"both fractions have {v[1]} equal parts in a whole, so the parts are the same size: the fractions compare as their counts do, {r}",
    "pv.combine": lambda v, r: f"put the parts together: {' + '.join(f'{x:,}' for x in v)} = {r:,}",
    "pv.bring_down": lambda v, r: f"{r:,} with only 0s added: adding 0 leaves {r:,}",
    "pv.tens_count": lambda v, r: f"{v[0]:,} holds {r:,} whole tens",
    "test.relation": lambda v, r: f"the numbers compare {v[0]}, and the statement says {v[1]}: {'it holds' if r else 'it does not hold'}",
    "pv.term": lambda v, r: f"{v[0]} {teacher.PLACE[v[1]]} is {r:,}",
    "name.thousand": lambda v, r: f"{v[0]} thousand is {r:,}",
    "frac.decide_scale_first": lambda v, r: f"{v[1]} is a multiple of {v[0]}: the first fraction is in the larger parts, rewrite it",
    "frac.decide_scale_second": lambda v, r: f"{v[0]} is a multiple of {v[1]}: the second fraction is in the larger parts, rewrite it",
    "frac.decide_num_scale_first": lambda v, r: f"{v[1]} is a multiple of {v[0]}: the first fraction has fewer parts, scale it",
    "frac.decide_num_scale_second": lambda v, r: f"{v[0]} is a multiple of {v[1]}: the second fraction has fewer parts, scale it",
    "test.even": lambda v, r: f"the ones digit is {v[0]}: {'even, so the number is even' if r else 'odd, so the number is odd'}",
    "test.ends_0_or_5": lambda v, r: f"the ones digit is {v[0]}: {'0 or 5, so 5 divides the number' if r else 'not 0 or 5, so 5 does not divide the number'}",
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
        if kind == "place":         # a column's place: its number, handed over like any input
            givens[f"in{i}"] = int(name)
            continue
        v = q["givens"][name] if kind == "given" else res[name]
        if comp:
            v = v[int(comp)]
        givens[f"in{i}"] = v
    # the anchor poses the step alone: the decision its source trace wrote before it is not in it, so the
    # source's order (`after`) does not carry over
    # and its inputs are handed over (givens taken whole), so there is no choosing them (note 151 §1): no `aux`
    step = {k: v for k, v in st.items() if k not in ("after", "aux")}
    step["id"] = "s1"
    # the reason in the anchor's own terms: the original reason names things from its problem (review 2, D23)
    shown = ", ".join(json.dumps(givens[f"in{i}"], ensure_ascii=False) if not isinstance(givens[f"in{i}"], dict)
                      else "the " + ("clause" if "asks" in givens[f"in{i}"] else "picture") for i in range(len(st["inputs"])))
    # the original reason when everything it names is on the anchor (its numbers are among the inputs and
    # the result, and it names no quantity of the story); otherwise a reason from the anchor's own inputs
    nums = set(re.findall(r"\d[\d,]*(?:\.\d+)?", json.dumps([givens, st["result"]], ensure_ascii=False).replace(",", "")))
    reason = st.get("reason") or ""
    said = set(x.replace(",", "") for x in re.findall(r"\d[\d,]*(?:\.\d+)?", reason))
    vals = [givens[f"in{i}"] for i in range(len(st["inputs"]))]
    say = SAY.get(st["rule"]) or _BY_OPTION.get(st["rule"], {}).get(st["result"] if isinstance(st["result"], str) else None)
    try:
        said_here = say(vals, st["result"]) if say else None
    except (TypeError, IndexError, KeyError):     # the table's reason reads another shape of inputs
        said_here = None
    if said_here:
        step["reason"] = said_here
    elif st["rule"].startswith("rel.") and st["rule"][4:] in teacher.REL_WHY:
        step["reason"] = "the story says " + teacher.REL_WHY[st["rule"][4:]](st["result"][1:])
    elif reason and said <= nums and not re.search(r"\b(the (total|candidate|number|area|parts|sides|wholes|terms|minutes|hours|best|first|second|third|lower|middle|upper|next|base)|that|these)\b", reason):
        step["reason"] = reason
    elif st.get("kind") == "decision":
        step["reason"] = f"{st['result']}: it turns on whether {st['feature']} (here {shown})"
    else:
        step["reason"] = f"from {shown}, the result is {json.dumps(st['result'], ensure_ascii=False)}"
    step["inputs"] = [f"given:in{i}" for i in range(len(st["inputs"]))]
    # the step type the line gives names the anchor: a choice by the option it picks (P naming rule 3)
    unit = (construct.line_units(st, P) or [st["rule"]])[0]
    return {"id": f"anchor-{unit}", "family": f"step:{unit}", "numbers": f"written (the inputs of {qid} step {st['id']})",
            "params": {}, "givens": givens, "traces": [{"method": "taught", "answer": "step:s1", "steps": [step]}]}
