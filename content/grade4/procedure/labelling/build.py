"""Job 3 for grade 4 (procedure/tasks.md): writes ../labels.json from ../divided/ and domain/collect/collected.json.

    python3 build.py ../labels.json

label.py labels each step, rules.py names methods and the step rules, defs.json holds takes and produces in our
own words; skills without an entry there take their form's wording from collected.json."""
import json,re,collections,sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import label, rules, frac
from fractions import Fraction as Fr
from view import c,D,P
meth,res=label.run()
BASE={b['id']:b for b in json.load(open(P+'domain/collect/base.json'))}
DEFS=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'defs.json'))) if __import__('os').path.exists(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'defs.json')) else {}
def strip(t): return re.sub(r'\s*\((?:such as|e\.g\.)[^)]*\)','',t).strip()
labels={'skills':{},'solutions':{},'steps':{},'method_case_steps':{},'forms':{},'solvable':{}}
used=set(meth.values())|{l for r in res.values() for l in r.values() if l!='base'}
byform=collections.defaultdict(list)
for p in c.values(): byform[p['form']].append(p)
for s in sorted(used):
    if s in DEFS: labels['skills'][s]=DEFS[s]; continue
    if s.startswith('base:'):
        b=BASE[s[5:]]; labels['skills'][s]={'takes':b['takes'],'produces':b['gives']}; continue
    if s in byform:
        ps=byform[s]
        gw=collections.Counter(p['gives_what'] for p in ps).most_common(1)[0][0]
        a=collections.Counter(p['asks'] for p in ps).most_common(1)[0][0]
        labels['skills'][s]={'takes':strip(gw),'produces':strip(a)}
    else:
        labels['skills'][s]={'takes':'TODO','produces':'TODO'}
for (p,sid),m in sorted(meth.items()):
    labels['solutions'][f'{p}.{sid}']=m
    for st,l in res[(p,sid)].items():
        labels['steps'][f'{p}.{sid}.{st}']=l
# method_case_steps: for each skill, the step skills that only some of its problems need because of what they give
# (chosen by looking at every skill's solutions; other differences between solutions of one skill are recording
# variants of the same step, or were split off above as separate methods)
CASES={'product':['unit_times_unit','compose_units','from_unit_counts'],'product_partial':['unit_times_unit','from_unit_counts'],
 'sum':['compose_units'],
 'difference':['counts_units_in'],
 'divide':['counts_units_in','from_unit_counts'],
 'mixed_add':['equiv_with_denominator','to_mixed'],
 'mixed_add_make_one':['equiv_with_denominator'],
 'mixed_sub':['mixed_rename'],
 'frac_add_like':['to_mixed'],
 'frac_add_tenths_hundredths':['to_mixed'],
 'frac_compare_common_denominator':['common_denominator_pair'],
 'mixed_sum':['convert_to_mixed'],
 'convert':['equiv_with_denominator'],
 'whole_times_mixed':['to_mixed'],
 'unit_times_digit':['from_unit_counts'],
 'unit_times_unit':['from_unit_counts']}
sols=collections.defaultdict(list)
for k,m in meth.items(): sols[m].append(k)
for m,cs in CASES.items():
    ks=sols.get(m,[])
    have=[sum(1 for k in ks if x in res[k].values()) for x in cs]
    assert all(0<h<len(ks) for h in have),(m,cs,have,len(ks))
labels['method_case_steps']=CASES
# forms: job-1 form + notation of each given
def kind(v):
    if isinstance(v,bool): return 'b'
    if isinstance(v,(int,float)): return 'w'
    if isinstance(v,str):
        t=frac.term(v)
        return t[0] if t else 's'
    if isinstance(v,list): return '['+','.join(sorted({kind(x) for x in v}))+']'
    if isinstance(v,dict): return '{'+','.join(f'{k}:{kind(x)}' for k,x in sorted(v.items()))+'}'
    return type(v).__name__
for pid,p in c.items():
    labels['forms'][pid]=p['form']+'|'+','.join(f'{k}:{kind(v)}' for k,v in sorted(p['gives'].items()))
# solvable: every method skill that can solve the problem
def whole_part(t): return t[1].numerator//t[1].denominator
def frac_part(t): return t[1]-whole_part(t)
for pid,p in c.items():
    ms={meth[(pid,d['solution'])] for d in D[pid]}
    g=p['gives']
    if p['form']=='frac_compare':
        labels['solvable'][pid]=sorted(rules.cmp_methods(g['x'],g['y'])|ms)
    elif ms & {'difference','difference_add_up','difference_count_up'}:
        labels['solvable'][pid]=sorted(ms|{'difference','difference_add_up','difference_count_up'})
    elif ms & {'divide','divide_by_parts','divide_partial_quotients','divide_nearby_multiple'}:
        a,b=g['a'],g['b']
        s=ms|{'divide','divide_by_parts','divide_partial_quotients'}
        for R in range(0,a+10*b+1,100):
            if R>=100 and R%b==0 and abs(R-a)%b==0 and abs(R-a)<=10*b and R!=a: s.add('divide_nearby_multiple'); break
        labels['solvable'][pid]=sorted(s)
    elif ms & {'mixed_add','mixed_add_make_one','mixed_add_improper'}:
        ts=[frac.term(str(x)) for x in g['xs']]
        s=ms|{'mixed_add','mixed_add_improper'}
        if sum((frac_part(t) for t in ts),Fr(0))>=1: s.add('mixed_add_make_one')
        labels['solvable'][pid]=sorted(s)
    elif ms & {'mixed_sub','mixed_sub_count_up','mixed_sub_count_down','mixed_sub_improper','mixed_sub_from_one'}:
        x,y=frac.term(str(g['x'])),frac.term(str(g['y']))
        s=ms|{'mixed_sub','mixed_sub_count_up','mixed_sub_count_down','mixed_sub_improper'}
        if whole_part(x)>=1 and frac_part(x)<frac_part(y): s.add('mixed_sub_from_one')
        labels['solvable'][pid]=sorted(s)
    elif ms & {'product','product_by_regrouping','product_partial'}:
        s=ms|{'product','product_partial'}
        if (g['a']%10==0 and g['a']>=10) or (g['b']%10==0 and g['b']>=10): s.add('product_by_regrouping')
        labels['solvable'][pid]=sorted(s)
if __name__=='__main__':
    out=sys.argv[1]
    json.dump(labels,open(out,'w'),indent=1,ensure_ascii=False,sort_keys=True)
    print(len(labels['skills']),'skills','from job 1 wording,' ,sum(1 for k in labels['skills'] if k not in DEFS),';',
          sum(len(v) for v in labels['method_case_steps'].values()),'case steps')
