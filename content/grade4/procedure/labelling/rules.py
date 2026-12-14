import re
from fractions import Fraction as Fr
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from view import c
import frac
FORM_SKILL={'sum_many':'sum','quotient':'divide','quotient_remainder':'divide','unit_bundle':'compose_units',
 'unit_times_ten':'times_ten','units_times_ten':'times_ten','unit_div_ten':'div_ten','units_div_ten':'div_ten',
 'smaller_unit_sums':'frac_decompose','unit_frac_sum':'frac_decompose','frac_as_sums':'frac_decompose','frac_as_sum':'frac_decompose',
 'equiv_larger_unit':'equiv_reduce','equiv_largest_unit':'equiv_reduce'}
def notation(xs):
    ts=[frac.term(str(x)) for x in xs]
    if None in ts: return None
    ks={t[0] for t in ts}; ds={t[2] for t in ts if t[0] in('frac','mixed')}
    return ks,ds
def frac_op(xs,add):
    n=notation(xs)
    if not n: return None
    ks,ds=n
    if 'dec' in ks:
        ts=[frac.term(str(x)) for x in xs]
        if add and len(ts)==2 and sorted(t[0] for t in ts)==['dec','whole'] and all(t[1]<1 for t in ts if t[0]=='dec'): return 'dec_notation'
        return 'dec_sum' if add else 'dec_difference'
    ts=[frac.term(str(x)) for x in xs]
    if add and len(ts)==2 and sorted(t[0] for t in ts)==['frac','whole'] and all(t[1]<1 for t in ts if t[0]=='frac'):
        return 'mixed_notation'  # a whole number and a fraction less than 1: the sum is the mixed number they write
    if ks=={'frac'}:
        if len(ds)==1: return 'frac_add_like' if add else 'frac_sub_like'
        if ds<={10,100}: return 'frac_add_tenths_hundredths' if add else None
        return 'frac_add_unlike' if add else 'frac_sub_unlike'
    return 'mixed_add' if add else 'mixed_sub'
BASEOF={'product':'base:one_digit_product','sum':'base:add_sub_within_1000','difference':'base:add_sub_within_1000','divide':'base:fact_quotient'}
def fmt(n): return f'{n:,}'
def method(f,pid,d,labs,generic):
    g=c[pid]['gives']
    if f in('product','sum','difference','sum_many'):
        xs=g['ns'] if f=='sum_many' else [g['a'],g['b']]
        op={'product':'×','sum':'+','sum_many':'+','difference':'−'}[f]
        import functools
        r={'×':lambda a,b:a*b,'+':lambda a,b:a+b,'−':lambda a,b:a-b}[op]
        e=f' {op} '.join(fmt(x) for x in xs)+' = '+fmt(functools.reduce(r,xs))
        l=generic(e)
        if l=='base': return BASEOF[FORM_SKILL.get(f,f)]
        return l or FORM_SKILL.get(f,f)
    if f=='frac_sum': return frac_op(g['xs'],True) or f
    if f=='frac_difference': return frac_op([g['x'],g['y']],False) or f
    if f in('quotient','quotient_remainder'):
        a,b=g['a'],g['b']
        if any('≤' in s['produces'] and '<' in s['produces'] for s in d['steps']) and a>=10*b: return 'divide_bracket'
        if b<=9 and a%b==0 and a//b<=9: return 'base:fact_quotient'
        k=a
        while k%10==0 and k>0: k//=10
        if b<=9 and k<10*b: return 'div_fact_remainder'
        txt=' | '.join(s['produces'] for s in d['steps'])
        first=d['steps'][0]['produces']
        if re.search(r'near [\d,]+$|, near ',txt): return 'divide_nearby_multiple'
        if any((l if isinstance(l,str) else c[l[1]]['form']) in('difference',) for l in labs.values()) or 'in the quotient: ' in first and '×' in first or re.match(r'^\d+ × 10 = ',first): return 'divide_partial_quotients'
        if re.match(r'^[\d,]+ = [\d,]+ \+',first) or 'for each' in txt or re.search(r'\(\d+ ÷ \d\) \+',txt): return 'divide_by_parts'
        return 'divide'
    if f=='dec_sum' and 'xs' in g and frac_op(g['xs'],True)=='dec_notation': return 'dec_notation'
    if f=='from_unit_counts' and any(float(u)<1 for u in g.get('counts',{})): return 'dec_from_unit_counts'
    return FORM_SKILL.get(f,f)
def split(m,pid,d,labs):
    txt=' | '.join(s['produces'] for s in d['steps'])
    L=set(); 
    for l in labs.values():
        if isinstance(l,str): L.add(l)
        else: L.add(c[l[1]]['form'])
    if m=='difference':
        if 'missing ones digit' in txt: return 'difference_add_up'
        if 'sum' in L and not any('renamed' in s['produces'] for s in d['steps']) and re.match(r'^[\d,]+ \+ \d',d['steps'][0]['produces']): return 'difference_count_up'
    if m=='product' and 'factor_regroup' in L: return 'product_by_regrouping'
    if m=='product' and re.search(r'= \((?:10|100|1,000) × [\d,]+\) − [\d,]+$',d['steps'][0]['produces']): return 'product_compensation'
    if m=='product':
        carry=any(re.match(r'^[\d,]+ (?:ten thousands?|thousands?|hundreds?|tens?) \+ [\d,]+ (?:ten thousands?|thousands?|hundreds?|tens?) = ',s['produces']) for s in d['steps'])
        if carry: return 'product'
        plain=any(re.match(r'^[\d,]+ \+ [\d,]+( \+ [\d,]+)* = ',s['produces']) or re.search(r'\) \+ \(',s['produces']) for s in d['steps'])
        return 'product_partial' if plain else 'product'
    if m in('unit_times_digit','unit_times_unit','times_ten') and 'factor_regroup' in L: return m
    if m=='mixed_sub':
        if '⇔' in txt or '+ ? =' in txt: return 'mixed_sub_count_up'
        if 'take_away' in L or re.search(r'\b1 − \d+/\d+ = ',txt) and 'frac_decompose' in L: return 'mixed_sub_from_one'
        if 'frac_decompose' in L and 'mixed_rename' in L: return 'mixed_sub_count_down'
    if m=='mixed_add' and 'frac_decompose' in L: return 'mixed_add_make_one'
    # a method that moves the numbers into the other notation and works there is a method of its own
    if m in ('dec_sum','dec_difference') and 'decimal_to_fraction' in L: return m+'_as_fractions'
    if m.startswith(('frac_add','frac_sub','mixed_add','mixed_sub')) and 'to_decimal' in L and 'decimal_to_fraction' not in L: return m+'_as_decimals'
    # 'how many of one unit make another' asked of units that are not neighbours is a conversion
    if m=='unit_ratio' and 'convert' in L: return 'convert'
    # unit counts with a count of ten or more are regrouped before they are written as a number
    if m=='from_unit_counts' and any(v>=10 for v in c[pid]['gives'].get('counts',{}).values()): return 'from_unit_counts_regroup'
    return m
def keep_method(f): return False
def step(f,pid,d,s):
    t=s['produces']
    if '≤' in t and '<' in t:
        m=re.search(r'(\d+) × \d[\d,]* = [\d,]+ ≤ ([\d,]+) <',t)
        if m:
            b=int(m.group(1)); a=int(m.group(2).replace(',',''))
            if b<=9 and a<10*b: return 'div_fact_remainder'
        if f in('quotient','quotient_remainder'): return 'OWN'
    return None
REGROUP=re.compile(r'\(\d[\d,]* × \d[\d,]*\) × \d|\d × \(\d[\d,]* × \d[\d,]*\)')
_step=step
def step(f,pid,d,s):
    t=s['produces']
    r=_step(f,pid,d,s)
    if r: return r
    if REGROUP.search(t) and '+' not in t.split(': ')[0] and '−' not in t.split(': ')[0]: return 'factor_regroup'
    return None
_method=method
def method(f,pid,d,labs,generic):
    m=_method(f,pid,d,labs,generic)
    m=split(m,pid,d,labs)
    if m in('mixed_add','mixed_sub'):
        flat=[l if isinstance(l,str) else _method(c[l[1]]['form'],l[1],None,None,generic) if False else l for l in labs.values()]
        txt=' '.join(s['produces'] for s in d['steps'])
        if any(l=='mixed_to_fraction' for l in labs.values()) or any(isinstance(l,tuple) and c[l[1]]['form']=='mixed_to_fraction' for l in labs.values()):
            return m+'_improper'
    return m

# ---------- fraction comparison
CMP=re.compile(r'^(.+?) ([<>=]) (.+?)$')
def cmp_label(t):
    """a step whose head is 'x < y' between two numbers -> label. A step that compares only to decide what to do,
    and produces something else, is the step it produces (P "One step, however it is written"): its label comes
    from what it produces, not from the comparison."""
    if ': ' in t:
        tail = t.split(': ', 1)[1]
        if ' = ' in tail and not re.search(r'[<>]', tail):
            return None
    for seg in ([t.split(': ')[0], t.split(': ')[-1]] if ': ' in t else [t]):
        seg=re.sub(r',? so .*$','',seg.strip())
        parts=re.split(r' ([<>]) ',seg)
        if len(parts)!=3: continue
        a,b=frac.term(parts[0]),frac.term(parts[2])
        if not a or not b: continue
        ks={a[0],b[0]}
        if ks=={'whole'}:
            return 'base' if max(a[1],b[1])<1000 else 'whole_compare'
        if ks<={'dec','whole'}: return 'dec_compare'
        if 'dec' in ks: return None
        if ks<={'frac'}:
            same= a[2]==b[2] or a[1].numerator*a[2]//a[2]==0
            na=parts[0].split('/')[0]; nb=parts[2].split('/')[0]
            if a[2]==b[2] or na==nb:
                return 'base' if a[2] in frac.BASE_DEN and b[2] in frac.BASE_DEN else 'frac_compare_same_part'
            return None
        return None
    return None
def benchmarkable(x,y):
    lo,hi=min(x,y),max(x,y)
    if lo==hi: return False
    import math
    for b in [Fr(k,2) for k in range(0,int(2*hi)+3)]:
        if lo<=b<=hi and not (lo==b and hi==b): 
            if lo<b<hi or lo==b or hi==b: return True
    return False
def cmp_methods(x,y):
    tx,ty=frac.term(x),frac.term(y)
    out={'frac_compare_common_denominator'}
    if benchmarkable(tx[1],ty[1]): out.add('frac_compare_benchmark')
    if tx[1]>1 or ty[1]>1: out.add('frac_compare_as_mixed')
    out.add('frac_compare_common_numerator')
    a,b=tx[1],ty[1]
    if a<1 and b<1 and (1-a).numerator==(1-b).numerator: out.add('frac_compare_distance_to_one')
    return out
def frac_compare_method(pid,d,labs):
    g=c[pid]['gives']; tx,ty=frac.term(g['x']),frac.term(g['y'])
    forms=set()
    for l in labs.values():
        forms.add(c[l[1]]['form'] if isinstance(l,tuple) else l)
    t=' '.join(s['produces'] for s in d['steps'])
    if ' from 1' in t or 'below 1 than' in t or 'less than 1 |' in t and 'farther' in t or 'farther below' in t: return 'frac_compare_distance_to_one'
    if 'nl_locate' in forms: return 'frac_compare_number_line'
    bench = forms & {'frac_vs_benchmark','benchmark_nearest','whole_as_fraction'} or re.search(r'< 1 <|< 1 1/2 <|1/2 <|< 1/2 <|than 1/2|1/2 = ', t)
    mixed = 'to_mixed' in forms
    parts = 'more parts' in t or 'one whole is' in t
    equiv = forms & {'equiv_with_denominator','equiv_scale','common_denominator_pair','equiv_reduce','equiv_larger_unit','mixed_to_fraction'}
    if tx[0]=='frac' and ty[0]=='frac' and not (bench or mixed or equiv) and (tx[2]==ty[2] or g['x'].split('/')[0]==g['y'].split('/')[0]):
        return 'base:compare_same_part' if tx[2] in frac.BASE_DEN and ty[2] in frac.BASE_DEN else 'frac_compare_same_part'
    if mixed: return 'frac_compare_as_mixed'
    if bench: return 'frac_compare_benchmark'
    if parts and equiv: return 'frac_compare_common_numerator'
    if parts: return 'frac_compare_common_numerator'
    if equiv: return 'frac_compare_common_denominator'
    return 'frac_compare_benchmark'
_method2=method
def method(f,pid,d,labs,generic):
    if f=='frac_compare': return frac_compare_method(pid,d,labs)
    return _method2(f,pid,d,labs,generic)
_step2=step
def step(f,pid,d,s):
    r=_step2(f,pid,d,s)
    if r: return r
    return cmp_label(s['produces'])
