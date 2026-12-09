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

# P step 3, "Different methods and different questions": a solution of B that goes through A, where A's own
# solutions need B, is a different method from B's others, so a skill of its own, B_via_A. Found by code: while the
# skills' uses (a superset of dag.py's edges) hold a cycle, the solutions behind the cycle's least-used edge are
# split off, never all of a skill's solutions. Splitting stops at the first acyclic graph.
sys.path.insert(0,P+'../../../procedure'); import lookup as _lookup
_ans=json.load(open(P+'lookup/answers.json')) if __import__('os').path.exists(P+'lookup/answers.json') else {}
def _asked():
    out={m for (p,sid),m in meth.items() if not any(x.get('ours') and x['id']==sid for x in c[p].get('solutions') or [])}
    return out|{sk for sk in set(meth.values())|{l for r in res.values() for l in r.values()} if _ans.get(_lookup.qid('asked',sk))}
def _uses(k):
    d={x['id']:x for x in D_by[k]['steps']}
    read={w for x in d.values() for w in x.get('works_on') or []}
    out=set()
    for st,l in res[k].items():
        if l=='base' or l==meth[k] or l not in ASKED: continue
        if d.get(st,{}).get('decides') and st not in read: continue
        out.add(l)
    return out
D_by={(d['problem'],d['solution']):d for ds in D.values() for d in ds}
def _scc(nodes,adj):
    idx,low,st,on,out=[0],{},[],set(),[]
    num={}
    sys.setrecursionlimit(10000)
    def go(v):
        num[v]=low[v]=idx[0]; idx[0]+=1; st.append(v); on.add(v)
        for w in adj.get(v,()):
            if w not in num: go(w); low[v]=min(low[v],low[w])
            elif w in on: low[v]=min(low[v],num[w])
        if low[v]==num[v]:
            comp=[]
            while True:
                w=st.pop(); on.discard(w); comp.append(w)
                if w==v: break
            out.append(comp)
    for v in nodes:
        if v not in num: go(v)
    return out
VIA={}
while True:
    ASKED=_asked()
    support=collections.defaultdict(list)
    for k in meth:
        for a in _uses(k): support[(a,meth[k])].append(k)
    adj=collections.defaultdict(set)
    for a,b in support: adj[a].add(b)
    comps=[set(x) for x in _scc(sorted(set(adj)|{b for v in adj.values() for b in v}),adj) if len(x)>1]
    if not comps: break
    total=collections.Counter(meth.values())
    for comp in comps:
        cands=sorted(((len(ks),a,b) for (a,b),ks in support.items() if a in comp and b in comp and len(ks)<total[b]))
        if not cands: raise SystemExit(f'cycle with no edge to split: {sorted(comp)}')
        n,a,b=cands[0]
        for k in support[(a,b)]: meth[k]=f'{b}_via_{a}'
        VIA[f'{b}_via_{a}']=(b,a)
BASE={b['id']:b for b in json.load(open(P+'domain/collect/base.json'))}
DEFS=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'defs.json'))) if __import__('os').path.exists(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'defs.json')) else {}
def strip(t): return re.sub(r'\s*\((?:such as|e\.g\.)[^)]*\)','',t).strip()
labels={'skills':{},'solutions':{},'steps':{},'method_case_steps':{},'forms':{},'solvable':{}}
used=set(meth.values())|{l for r in res.values() for l in r.values() if l!='base'}
byform=collections.defaultdict(list)
for p in c.values(): byform[p['form']].append(p)
def _def(s):
    if s in VIA:
        b,a=VIA[s]; db,da=_def(b),_def(a)
        return {'takes':db['takes'],'produces':db['produces']+', found by way of '+da['produces']}
    return DEFS.get(s)
for s in sorted(used):
    if _def(s): labels['skills'][s]=_def(s); continue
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
# P step 3, "Problems that differ only in what they give": a step only some of a skill's problems need is a case.
# It counts when the problem decides it: some problem's solutions all use the step and another's all don't.
# (Where solutions of one problem differ on it, that is how the step was recorded, not the problem.)
sols=collections.defaultdict(list)
for k,m in meth.items(): sols[m].append(k)
CASES={}
for m,ks in sorted(sols.items()):
    byp=collections.defaultdict(list)
    for k in ks: byp[k[0]].append(set(res[k].values())-{'base',m})
    for x in sorted(set().union(*[u for us in byp.values() for u in us])):
        if any(all(x in u for u in us) for us in byp.values()) and any(all(x not in u for u in us) for us in byp.values()):
            CASES.setdefault(m,[]).append(x)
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
    print(len(labels['skills']),'skills','from job 1 wording,' ,sum(1 for k in labels['skills'] if not _def(k)),'; methods split off:',len(VIA),';',
          sum(len(v) for v in labels['method_case_steps'].values()),'case steps')
