"""P step 3: is a step that only some of a skill's problems use a case or a different method?

P, "Problems that differ only in what they give": a case is where what a problem gives makes it NEED an extra
step. So for each solution of skill B that uses a step skill X that other problems of B do without, the question is
whether B's solutions without X would still reach the answer on this problem. Decided here by code:

- X rewrites a number or amount into another form (place-value units, mixed numbers, equal fractions, other
  measurement units). Such a step is needed exactly when the givens or the size of the answer call for that form,
  and solutions without it work on problems already in the right form. A case.
- Otherwise X does an operation: add, subtract, multiply, divide or compare (any other skill is its own
  operation). If B's solutions without X do that operation in some step (a base step or a step of B itself by the
  sign it uses, another skill's step by that skill's operation), X is that operation at a size or on a kind of number
  their problems don't have: run as written on this problem, that step would need X. A case.
- If not, the solutions without X never do X's operation, so they reach the answer without it: a different
  method. The solution's skill is B_by_<X...>, naming every such X.

verdicts(...) returns the new method of each solution and the verdict on every (B, X) with its reason, which
build.py writes to verdicts.json.
"""
import re, collections

REWRITE = {'from_unit_counts', 'compose_units', 'counts_units_in', 'expanded', 'from_expanded', 'rename_down',
           'to_mixed', 'mixed_notation', 'whole_as_fraction', 'mixed_to_fraction', 'convert_to_mixed', 'mixed_rename',
           'to_decimal', 'decimal_to_fraction', 'equiv_with_denominator', 'equiv_scale', 'equiv_reduce',
           'common_denominator_pair', 'as_whole_times_unit', 'convert', 'convert_compound', 'convert_up', 'unit_ratio',
           'dec_units'}
OP = {}
for s in ('sum', 'frac_add_like', 'frac_add_unlike', 'frac_add_tenths_hundredths', 'mixed_add',
          'mixed_add_make_one', 'mixed_add_improper', 'dec_sum', 'mixed_sum', 'measure_sum', 'more_by'):
    OP[s] = '+'
for s in ('difference', 'difference_add_up', 'difference_count_up', 'frac_sub_like', 'frac_sub_unlike', 'mixed_sub',
          'mixed_sub_count_up', 'mixed_sub_count_down', 'mixed_sub_from_one', 'mixed_sub_improper', 'dec_difference',
          'mixed_difference', 'measure_difference', 'less_by'):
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


def signs(text):
    return {('<' if g == '>' else g) for g in ('×', '÷', '+', '−', '<', '>') if f' {g} ' in text}


def op_of(label, text):
    """The operations a step does: another skill's by that skill, a base step, a rewrite or a step of the
    solution's own skill by the signs it writes."""
    if label in TEXT or label == 'base' or label in REWRITE:
        return signs(text)
    return {OP.get(label, label)}


def verdicts(meth, res, steps_text):
    """meth {key: skill}, res {key: {step: label}}, steps_text {key: {step: produces}}."""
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
        uses = {k: set(res[k].values()) - {'base', b} for k in ks}
        cand = [x for x in sorted(set().union(*uses.values()))
                if any(all(x in uses[k] for k in kk) for kk in byp.values())
                and any(all(x not in uses[k] for k in kk) for kk in byp.values())]
        for x in cand:
            free = set().union(*[ops(k, b) for k in ks if x not in uses[k]])

            for k in ks:
                if x not in uses[k]:
                    continue
                if x in REWRITE:
                    v, why = 'case', 'rewrites into the form the givens or the answer call for'
                elif (xop := set().union(*[op_of(x, steps_text[k][st]) for st, l in res[k].items() if l == x])) & free:
                    v, why = 'case', f'solutions without it do its operation ({" ".join(sorted(xop & free))}) themselves'
                else:
                    v, why = 'method', f'solutions without it never do its operation ({" ".join(sorted(xop))})'
                out.setdefault(b, {}).setdefault(x, {}).setdefault(v, {'reason': why, 'solutions': []})['solutions'].append('.'.join(k))
        for k in ks:
            by = sorted(x for x, vs in out.get(b, {}).items() if '.'.join(k) in vs.get('method', {}).get('solutions', []))
            if by:
                new[k] = f"{b}_by_{'_'.join(by)}"
    return new, out
