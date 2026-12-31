"""Walkthrough text from a trace of a subject's CHR program. The part above WORDS knows nothing about the subject."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'procedure'))
from chr.language import parse
from chr.run import Board
from collections import defaultdict
prog=parse((ROOT/'content/grade4/methods/program.chr').read_text());b=Board(prog)

def facts(b):
    """Every fact used, grouped by the rule use that asked for it: (rule's mark, [(name, args, squares it filled)])"""
    asked,out={},defaultdict(list); filled=defaultdict(list); order=[]
    for (par,piece,ch),sq in zip(b.links,b.wrote):
        if b.pieces[piece][0]=='rule' and ch is not None and b.marks[ch][0] in b.facts: asked[ch]=par[0]; order.append(ch)
        if b.pieces[piece][0]=='fact': filled[par[0]].append(sq)
    for m in order: out[asked[m]].append((b.marks[m][0],b.marks[m][1],filled[m]))
    return out

def explain(b,W,unit):
    """unit: what one in each given square is worth. The worth of every other square is carried along by W's fact entries."""
    for mark,use in facts(b).items():
        said=[]
        for name,args,new in use:
            w=W[name]; val=[b.known(a) for a in args]; ins=[(a,v) for a,v in zip(args,val) if a not in new]
            base=next(unit[args[i]] for i in w['base'] if type(args[i]) is tuple and args[i] in unit)
            for a,rel in zip(args,w['worth']):
                if rel and type(a) is tuple and a not in unit: unit[a]=base*rel
                elif rel and type(a) is tuple: assert unit[a]==base*rel or val[args.index(a)]==0,(a,unit[a],base*rel)   # the parts must fit
            places=[(b.known(s),s,unit.get(s)) for s in new if type(s[0]) is str]
            idle=w.get('idle') and val[1]==0      # adding nothing is not said
            if not idle and 'say' in w: said.append(w['say'](*[(v,a) for v,a in zip(val,args)],unit,base))
            for v,s,u in places:
                if s[0] in TOP|LOW and (v!=0 or s[0] in LOW): said.append(W['put'](v,s,u))
        yield ' '.join(said)

# ---- all that is about this subject
N={1:'ones',10:'tens',100:'hundreds',1000:'thousands',10000:'ten thousands',100000:'hundred thousands'}
TOP,LOW={'C','K'},{'R','Z'}
def of(v,u): return f"{v} {N[u][:-1] if v==1 else N[u]}"
on=lambda a:' on top' if type(a) is tuple and a[0] in TOP else ''
WORDS=dict(
 times=dict(worth=(1,0,10,1),base=(0,),say=lambda x,y,t,o,U,base:f"{y[0]} times {of(x[0],base)} is {of(10*t[0]+o[0],base)}"+(f": {of(t[0],10*base)} and {of(o[0],base)}." if t[0] else '.')),
 plus=dict(worth=(1,1,10,1),base=(0,1),idle=1,say=lambda a,c,t,o,U,base:f"Add the {c[0]}{on(c[1])} to the {a[0]}: {of(10*t[0]+o[0],base)}."),
 same=dict(worth=(1,1),base=(0,),say=lambda a,c,U,base:f"Only the {a[0]}{on(a[1])} is left."),
 filled=dict(worth=(1,1),base=(0,)),either=dict(worth=(1,1,1),base=(0,1)),
 put=lambda v,s,u:f"Write {v} "+("below the line" if s[0] in LOW else "on top")+f", with the {N[u]}.")
for x,y in ((283,6),(4070,8),(19068,6)):
    d=str(x)[::-1]; b.run([("along",("X",y,"C","R",0,0))],[(("X",i),int(c)) for i,c in enumerate(d)]+[(("X",len(d)),"_"),(("C",0),0)])
    print(f"\n{x} × {y}")
    for k,line in enumerate(explain(b,WORDS,{**{("X",i):10**i for i in range(len(d))},("C",0):1}),1): print(k,line)

x,y=386,57; X,Y=str(x)[::-1],str(y)[::-1]
b.run([("sum",("X","Y","K","Z",0))],[(("X",i),int(c)) for i,c in enumerate(X)]+[(("Y",i),int(c)) for i,c in enumerate(Y)]+[(("X",len(X)),"_"),(("Y",len(Y)),"_"),(("K",0),0)])
print(f"\n{x} + {y}")
for k,line in enumerate(explain(b,WORDS,{**{(l,i):10**i for l in "XY" for i in range(6)},("K",0):1}),1): print(k,line)
