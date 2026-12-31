# Finger-written digits for train.py, from Corr et al. 2017 (github.com/PhilipCorr/numeral-gesture-dataset, whose folder is
# the first argument), and pen-written ones from UJI Pen Characters 2 (UCI; ujipenchars2.txt is the second argument).
# Points are ordered by timestamp, because their index is not in order. Every third person of the first is
# held out, and every other one of the second. Writes corr_ and uji_, each _train.json and _test.json: [digit, strokes, finger, person].
import csv,json,collections,sys
csv.field_size_limit(10**9);D=sys.argv[1]+'/'
R=lambda f:csv.DictReader(open(D+f+'.csv'))
G={g['Z_PK']:g for g in R('glyph')};S={s['Z_PK']:s for s in R('stroke')};T=collections.defaultdict(list)
for t in R('touch'):T[t['ZSTROKE']].append((float(t['ZTIMESTAMP']),float(t['ZX']),float(t['ZY'])))
g2=collections.defaultdict(list)
for k,s in S.items():
    if T[k]:g2[s['ZGLYPH']].append((min(q[0] for q in T[k]),[[round(x,1),round(y,1)] for _,x,y in sorted(T[k])]))
subs=sorted({g['ZSUBJECT'] for g in G.values()},key=int)
out={'train':[],'test':[]}
for k,g in G.items():
    if g2[k]:out['test' if subs.index(g['ZSUBJECT'])%3==0 else 'train'].append([int(g['ZCHARACTER']),[s for _,s in sorted(g2[k],key=lambda a:a[0])],g['ZFINGER'],g['ZSUBJECT']])
for k,v in out.items():json.dump(v,open(f'corr_{k}.json','w'));print(k,len(v),len({q[3] for q in v}))
L=open(sys.argv[2],errors='ignore').read().split('\n');U=[]
for l in map(str.strip,L):
    if l.startswith('WORD'):
        _,c,s=l.split()[:3];cur=[int(c) if c in list('0123456789') else None,[],'pen',s[:s.index('-')]]
        if cur[0] is not None:U.append(cur)
    elif l.startswith('POINTS'):
        v=list(map(int,l.split('#')[1].split()));cur[1].append([[v[i],v[i+1]] for i in range(0,len(v),2)])
who=sorted({q[3] for q in U})
for k,n in enumerate(('test','train')):json.dump([q for q in U if who.index(q[3])%2==k],open(f'uji_{n}.json','w'))
