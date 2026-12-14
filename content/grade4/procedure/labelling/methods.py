"""P step 3: is a step that only some of a skill's problems use a case or a different method?

P, "Problems that differ only in what they give": a case is where what a problem gives makes it NEED an extra
step. So for each solution of skill B that uses a step skill X that other problems of B do without, the question is
whether B's solutions without X would still reach the answer on this problem. Decided here by code:

- X rewrites a number or amount into another form (place-value units, mixed numbers, equal fractions, other
  measurement units). Such a step is needed exactly when the givens or the size of the answer call for that form,
  and solutions without it work on problems already in the right form. A case.
- Otherwise X does an operation (add, subtract, multiply, divide or compare) on a kind of number (whole numbers,
  decimals, fractions or mixed numbers); any other skill is an operation of its own. B's solutions without X
  that work on givens of the same kinds (a solution for other kinds of givens doesn't apply as written) are
  applied as written to this problem: each of their steps does one operation on one kind of number, and on this
  problem it does that same operation on this problem's numbers. If one of those steps does X's operation on X's
  operation, on whatever kind of number, then on this problem that step is X: here it is X's operation on values
  the other problems don't have, so the solutions without X need X on this problem. A case (P "A new method must
  differ from the nearest one"). So is X where no solution without X
  works on givens of these kinds: no solution shows the problem done without it.
- If none does, the solutions without X reach the answer without ever doing X's operation on that kind of
  number: X isn't needed, so the solutions using it are a different method, B_by_<X...>, naming every such X.

verdicts(...) returns the new method of each solution and the verdict on every (B, X) with its reason, which
build.py writes to verdicts.json.
"""
import re, collections

REWRITE = {'from_unit_counts', 'compose_units', 'counts_units_in', 'expanded', 'from_expanded', 'rename_down',
           'to_mixed', 'mixed_notation', 'whole_as_fraction', 'mixed_to_fraction', 'convert_to_mixed', 'mixed_rename',
           'to_decimal', 'decimal_to_fraction', 'equiv_with_denominator', 'equiv_scale', 'equiv_reduce',
           'common_denominator_pair', 'as_whole_times_unit', 'convert', 'convert_compound', 'convert_up', 'unit_ratio',
           'dec_units', 'frac_decompose'}
OP = {}
for s in ('sum', 'frac_add_like', 'frac_add_unlike', 'frac_add_tenths_hundredths', 'mixed_add',
          'mixed_add_make_one', 'mixed_add_improper', 'dec_sum', 'mixed_sum', 'measure_sum', 'more_by'):
    OP[s] = '+'
for s in ('difference', 'difference_add_up', 'difference_count_up', 'frac_sub_like', 'frac_sub_unlike', 'mixed_sub',
          'mixed_sub_count_up', 'mixed_sub_count_down', 'mixed_sub_from_one', 'mixed_sub_improper', 'dec_difference',
          'mixed_difference', 'measure_difference', 'less_by', 'take_away'):
    OP[s] = '−'
for s in ('unit_times_digit', 'unit_times_unit', 'times_ten', 'product', 'product_partial', 'product_by_regrouping',
          'product_compensation', 'whole_times_frac', 'whole_times_frac_mixed', 'whole_times_mixed', 'times_as_many'):
    OP[s] = '×'
for s in ('div_fact_remainder', 'div_ten', 'divide', 'divide_by_parts', 'divide_partial_quotients',
          'divide_nearby_multiple', 'divide_bracket'):
    OP[s] = '÷'
for s in ('whole_compare', 'dec_compare', 'frac_compare_same_part'):
    OP[s] = '<'
TEXT = {'unit_add_sub'}  # adds or subtracts: read from the sign it writes


def kind(text):
    """The kind of number a step works with: mixed numbers, fractions, decimals or whole numbers (counts of
    place-value units of one or more are whole)."""
    if re.search(r'\d \d+/\d', text): return 'mixed'
    if re.search(r'\d/\d', text): return 'fraction'
    if re.search(r'\d\.\d', text) or re.search(r'\b(tenths?|hundredths?)\b', text): return 'decimal'
    return 'whole'


def signs(text):
    # the operation a step does is the one on what it starts from: the first part, before a ': ', that writes
    # one (a part like "5 units" before the colon only names what follows)
    for part in text.split(': '):
        lhs = part.split(' = ')[0]
        k = kind(lhs)
        out = {(('<' if g == '>' else g), k) for g in ('×', '÷', '+', '−', '<', '>') if f' {g} ' in lhs}
        if out:
            return out
    return set()


def op_of(label, text):
    """The operations a step does: another skill's by that skill, a base step, a rewrite or a step of the
    solution's own skill by the signs it writes."""
    if label in TEXT or label == 'base' or label.startswith('base:') or label in REWRITE:
        return signs(text)
    if label in OP:
        return {(OP[label], kind(text))}
    return {(label,)}


def verdicts(meth, res, steps_text, gsig, question=lambda x: x):
    """meth {key: skill}, res {key: {step: label}}, steps_text {key: {step: produces}}, gsig {problem: the kinds
    of what it gives}, question(skill) the question a method answers. A step's skill counts by its question: two
    solutions that use the same other skills, each done whichever way, use the same method (P "Different methods
    and different questions")."""
    def ops(k, b):
        out = set()
        for st, l in res[k].items():
            out |= op_of('base' if l == b else l, steps_text[k][st])  # a step of B itself, by the signs it writes
        return out
    sols = collections.defaultdict(list)
    for k, m in meth.items():
        sols[m].append(k)
    new = dict(meth)
    out = {}
    for b, ks in sorted(sols.items()):
        byp = collections.defaultdict(list)
        for k in ks:
            byp[k[0]].append(k)
        uses = {k: {question(l) for l in res[k].values() if l not in ('base', b)} for k in ks}
        cand = [x for x in sorted(set().union(*uses.values()))
                if any(all(x in uses[k] for k in kk) for kk in byp.values())
                and any(all(x not in uses[k] for k in kk) for kk in byp.values())]
        for x in cand:

            for k in ks:
                if x not in uses[k]:
                    continue
                same = [k0 for k0 in ks if x not in uses[k0] and gsig[k0[0]] == gsig[k[0]]]
                free = set().union(*[ops(k0, b) for k0 in same])
                xop = set().union(*[op_of(l, steps_text[k][st]) for st, l in res[k].items() if question(l) == x])
                if x in REWRITE:
                    v, why = 'case', 'rewrites into the form the givens or the answer call for'
                elif not same:
                    v, why = 'case', 'no solution without it works on givens of these kinds'
                elif {o[0] for o in xop} & {o[0] for o in free}:
                    # the nearest method, used on this problem, takes this step: the kind of number it works on here is
                    # this problem's values (P "A new method must differ from the nearest one")
                    v, why = 'case', 'solutions without it, applied here, do ' + ', '.join(sorted({o[0] for o in xop} & {o[0] for o in free})) + ', which is this step on these values'
                else:
                    v, why = 'method', 'solutions without it reach the answer without doing ' + ', '.join(' on '.join(o) for o in sorted(xop))
                out.setdefault(b, {}).setdefault(x, {}).setdefault(v, {'reason': why, 'solutions': []})['solutions'].append('.'.join(k))
        for k in ks:
            by = sorted(x for x, vs in out.get(b, {}).items() if '.'.join(k) in vs.get('method', {}).get('solutions', []))
            if by:
                new[k] = f"{b}_by_{'_'.join(by)}"
    return new, out
