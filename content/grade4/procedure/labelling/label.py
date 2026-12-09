import json,glob,re,sys,collections
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from view import c,D,P
import gen2, frac, meas
from gen import NUM,num,UNITS,unitcounts

NORMAL={'rename_down':None,'base+compose':'compose_units','regroup_units':'counts_units_in','dec_units':'counts_units_in'}
def rename_down(t):
    m=re.match(rf'^1 ({"|".join(sorted(UNITS,key=len,reverse=True))}) renamed as',t)
    if m and UNITS[m.group(1)]>=1000: return 'counts_units_in'
    if m: return 'base'
    return 'counts_units_in'
def times_ten(t):
    h=t.split(': ')[0]
    m=re.fullmatch(rf'(?:({NUM}) × (10|100|1,000)|(10|100|1,000) × ({NUM})) = .*',h)
    if m: return 'times_ten'
def generic1(t):
    l=gen2.generic(t)
    if l=='rename_down': return rename_down(t)
    if l in NORMAL: return NORMAL[l]
    if l in('product','unit_times_digit') and times_ten(t): return 'times_ten'
    if l: return l
    return frac.chain(t) or meas.meas(t) or times_ten(t)
def gvals(pid):
    out=[]
    def walk(v):
        if isinstance(v,dict): [walk(x) for x in v.values()]
        elif isinstance(v,list): [walk(x) for x in v]
        elif isinstance(v,(int,float)) and not isinstance(v,bool): out.append(f'{v:,}')
        elif isinstance(v,str) and re.fullmatch(r'[\d ,/.]+',v): out.append(v)
    walk(c[pid]['gives']); return out
def restates(t,pid):
    vs=gvals(pid)
    return bool(vs) and all(re.search(r'(?<![\d/,.])'+re.escape(v)+r'(?![\d/,.])',t) for v in vs)
def generic(t,pid=None):
    if '; ' in t.split(': ')[0]:  # several moves written in one step: the step is the most advanced of them
        parts=[generic(p,pid) for p in t.split(': ')[0].split('; ')]
        nb=[x for x in parts if x and x!='base']
        if nb: return max(nb,key=lambda x:(frac.RANK.index(x) if x in frac.RANK else len(frac.RANK)))
        if parts and all(x=='base' for x in parts): return 'base'
    if ': ' not in t: return generic1(t)
    head=t.split(': ')[0]; tail=t.split(': ')[-1]
    a=generic1(head)
    if a and a!='base': return a
    if pid and restates(tail,pid): return a or generic1(t)
    b=generic1(tail)
    if b and b!='base' and (a is None or b in frac.RANK): return b
    if a or b: return 'base'
    return generic1(t)

FORMS={p:c[p]['form'] for p in c}
import rules   # per-form step rules and method rules
def step_label(pid,d,s):
    f=FORMS[pid]
    if 'answers' in s: return ('ANS',s['answers'])
    r=rules.step(f,pid,d,s)
    if r: return r
    if s.get('decides'): return 'OWN'
    return generic(s['produces'],pid) or 'OWN'
def run():
    raw={}
    for pid,ds in D.items():
        for d in ds:
            raw[(pid,d['solution'])]={s['id']:step_label(pid,d,s) for s in d['steps']}
    # methods: resolve iteratively (answers depend on the answered problem's method)
    meth={}
    for k,labs in raw.items():
        meth[k]=rules.method(FORMS[k[0]],k[0],D_by[k],labs,generic)
    def problem_skill(q):
        ms=[meth[(q,d['solution'])] for d in D[q]]
        return collections.Counter(ms).most_common(1)[0][0]
    for it in range(5):
        changed=False
        res={}
        for k,labs in raw.items():
            out={}
            for sid,l in labs.items():
                if isinstance(l,tuple): l=problem_skill(l[1])
                if l=='OWN': l=meth[k]
                out[sid]=l
            res[k]=out
            # method rule M1: every non-base step has one label -> that skill
        if not changed: break
    return meth,res
D_by={(d['problem'],d['solution']):d for ds in D.values() for d in ds}
