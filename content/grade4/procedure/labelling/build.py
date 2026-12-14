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

# P step 3: each step only some of a skill's problems use is a case or a different method (methods.py).
def kind(v):
    if isinstance(v,bool): return 'b'
    if isinstance(v,(int,float)): return 'w'
    if isinstance(v,str):
        t=frac.term(v)
        return t[0] if t else 's'
    if isinstance(v,list): return '['+','.join(sorted({kind(x) for x in v}))+']'
    if isinstance(v,dict): return '{'+','.join(f'{k}:{kind(x)}' for k,x in sorted(v.items()))+'}'
    return type(v).__name__
import methods
D_by={(d['problem'],d['solution']):d for ds in D.values() for d in ds}
_text={k:{x['id']:x['produces'] for x in D_by[k]['steps']} for k in meth}
_gsig={pid:','.join(f'{k}:{kind(v)}' for k,v in sorted(p['gives'].items())) for pid,p in c.items()}
# the question each method answers, for the methods rules.split() tells apart: P "Different methods and different
# questions", two solutions that use the same other skills, each done whichever way, use the same method
SPLIT_FROM={'divide_by_parts':'divide','divide_partial_quotients':'divide','divide_nearby_multiple':'divide','divide_bracket':'divide',
 'difference_add_up':'difference','difference_count_up':'difference',
 'product_partial':'product','product_by_regrouping':'product','product_compensation':'product',
 'mixed_add_make_one':'mixed_add','mixed_add_improper':'mixed_add',
 'mixed_sub_count_up':'mixed_sub','mixed_sub_count_down':'mixed_sub','mixed_sub_from_one':'mixed_sub','mixed_sub_improper':'mixed_sub',
 'base:compare_same_part':'frac_compare'}
def base_question(m):
    for suf in ('_as_decimals','_as_fractions'):
        if m.endswith(suf): return base_question(m[:-len(suf)])
    if m.startswith('frac_compare_'): return 'frac_compare'
    return SPLIT_FROM.get(m,m)
_new,VERDICTS=methods.verdicts(meth,res,_text,_gsig,base_question)
# a hard problem step 4 asked for is solved by its skill's method; what it uses beyond the form's other problems is a
# variation of that skill (P "Problems that differ only in what they give"), so it is never split off as a method
_HF=set(json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'hard_problems.json')))['forms'])
_HARD={(pid,s['id']) for pid,p in c.items() for s in p.get('solutions') or [] if s.get('ours')
       and p['form']+'|'+','.join(f'{k}:{kind(v)}' for k,v in sorted(p['gives'].items())) in _HF}
_known={m for k,m in _new.items() if k not in _HARD}
for k in _HARD:  # a method other solutions also take stays; only a method the hard problem alone would found is refused
    if k in _new and _new[k] not in _known: _new[k]=meth[k]
VIA={}
for k,m in _new.items():
    if m!=meth[k]: VIA[m]=(meth[k],sorted(x for x,vs in VERDICTS[meth[k]].items() if '.'.join(k) in vs.get('method',{}).get('solutions',[])))
for k in meth:  # a solution's own steps belong to its method as split off
    if _new[k]!=meth[k]:
        res[k]={st:(_new[k] if l==meth[k] else l) for st,l in res[k].items()}
meth=_new
json.dump(VERDICTS,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'verdicts.json'),'w'),indent=1,ensure_ascii=False,sort_keys=True)
BASE={b['id']:b for b in json.load(open(P+'domain/collect/base.json'))}
DEFS=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'defs.json'))) if __import__('os').path.exists(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'defs.json')) else {}
def strip(t): return re.sub(r'\s*\((?:such as|e\.g\.)[^)]*\)','',t).strip()
labels={'skills':{},'solutions':{},'steps':{},'exclusive_cases':{},'forms':{},'solvable':{}}
used=set(meth.values())|{l for r in res.values() for l in r.values() if l!='base'}
byform=collections.defaultdict(list)
for p in c.values(): byform[p['form']].append(p)
def _plain(s):
    if s in DEFS: return DEFS[s]
    if s.endswith('_as_decimals'):
        b=_plain(s[:-len('_as_decimals')]); out={'takes':b['takes'],'produces':b['produces']+', found by writing the fractions as decimals and working with those'}
        if b.get('_job1'): out['_job1']=True
        return out
    if s.startswith('base:'):
        b=BASE[s[5:]]; return {'takes':b['takes'],'produces':b['gives']}
    if s in byform:
        ps=byform[s]
        gw=collections.Counter(p['gives_what'] for p in ps).most_common(1)[0][0]
        a=collections.Counter(p['asks'] for p in ps).most_common(1)[0][0]
        return {'takes':strip(gw),'produces':strip(a),'_job1':True}
    return {'takes':'TODO','produces':'TODO','_job1':True}
def _def(s):
    if s in VIA:
        b,xs=VIA[s]; db=_plain(b)
        out={'takes':db['takes'],'produces':db['produces']+', by a method that also finds '+'; and '.join(_plain(x)['produces'] for x in xs)}
        if db.get('_job1') or any(_plain(x).get('_job1') for x in xs): out['_job1']=True
        return out
    return _plain(s)
for s in sorted(used):
    d=dict(_def(s)); d.pop('_job1',None); labels['skills'][s]=d
for (p,sid),m in sorted(meth.items()):
    labels['solutions'][f'{p}.{sid}']=m
    for st,l in res[(p,sid)].items():
        labels['steps'][f'{p}.{sid}.{st}']=l
# exclusive_cases: P step 3, "Problems that differ only in what they give": variations of one form stay one skill when
# a single hard problem covers them all. Job 3 judged every pair of extra steps that problems of one form call for
# but no collected solution takes together (python3 cases.py lists them): each is coverable in one hard problem, so
# none is listed.
# forms: job-1 form + notation of each given
# method_of: the question each method skill answers. A method split off as B_by_X, or as B worked in the other
# notation, answers B's question; the methods rules.split() tells apart answer the question of the skill they
# were split from.
def question(m):
    if m in VIA: return question(VIA[m][0])
    return base_question(m)
labels['method_of']={m:question(m) for m in sorted(set(meth.values()))}
# P step 4: a step that uses a result several methods produce names the question, and dag.py picks the method;
# a step inside a method of that same question names the method it uses
_qs=collections.Counter(labels['method_of'].values())
_steps_q={}
for m,q in labels['method_of'].items(): _steps_q.setdefault(q,set()).add(m)
for k,r in res.items():
    own_q=question(meth[k])
    for st,l in r.items():
        if l=='base': continue
        q=question(l)
        if q and len(_steps_q.get(q,()))>1 and q!=own_q:
            labels['steps'][f'{k[0]}.{k[1]}.{st}']=q
labels['hard_problems']=sorted('.'.join(k) for k in _HARD if k in meth)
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
    print(len(labels['skills']),'skills','from job 1 wording,' ,sum(1 for k in labels['skills'] if _def(k).get('_job1')),'; methods split off:',len(VIA),';',
          sum(len(v) for v in labels['exclusive_cases'].values()),'exclusive variations')
