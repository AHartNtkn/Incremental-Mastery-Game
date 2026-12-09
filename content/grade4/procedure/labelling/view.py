import json,glob,sys,collections
import os; P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
c={p['id']:p for p in json.load(open(P+'domain/collect/collected.json'))}
D=collections.defaultdict(list)
for f in sorted(glob.glob(P+'divided/*.json')):
    d=json.load(open(f)); D[d['problem']].append(d)
def show(pid,full=True):
    p=c[pid]
    print(f"== {pid} [{p['form']}] gives {json.dumps(p['gives'],ensure_ascii=False)} asks: {p['asks']}")
    for d in D[pid]:
        print(f"  -- {d['solution']} ans={d['answer']}")
        for s in d['steps']:
            a=s.get('answers'); 
            extra=f"  <= ANSWERS {a}[{c[a]['form']}]" if a else ''
            dec=f" decides {s['decides']}" if s.get('decides') else ''
            print(f"    {s['id']} {','.join(w.replace('given:','g:') for w in s.get('works_on',[]))} -> {s['produces']}{extra}{dec}")
if __name__=='__main__':
    forms=sys.argv[1].split(',')
    n=int(sys.argv[2]) if len(sys.argv)>2 else 999
    for f in forms:
        ps=[pid for pid,p in c.items() if p['form']==f]
        print(f"##### {f}: {len(ps)} problems; gives_what: {collections.Counter(c[x]['gives_what'] for x in ps).most_common(3)}")
        for pid in ps[:n]: show(pid)
