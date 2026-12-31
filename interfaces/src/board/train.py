# Trains the reader's network. Needs numpy and torch, and a data folder (first argument) holding:
#  corr_train.json, corr_test.json: made by train_data.py
#  orig.tra, orig.tes: UCI pendigits-orig, unpacked
#  qd/q_<name>.nd: starts of Quick, Draw! simplified drawings. No round ones: a loop the size of a digit is a 0.
# Writes net.ts here.
import re,sys,json,glob,math,time,base64,numpy as np,torch,torch.nn as nn,torch.nn.functional as F
from multiprocessing import Pool
D=sys.argv[1]+'/'
def pen(p):
    out=[];cur=None;st=None
    for l in open(p,errors='ignore'):
        m=re.match(r'\.SEGMENT DIGIT.*"(\d)"',l)
        if m: cur=(int(m[1]),[]);out.append(cur);continue
        if l.startswith('.PEN_DOWN'): st=[];cur and cur[1].append(st)
        elif l.startswith('.PEN_UP'): st=None
        elif st is not None:
            q=l.split()
            if len(q)==2:
                try: st.append((float(q[0]),-float(q[1])))
                except ValueError: pass
    return [(d,[s for s in ss if s]) for d,ss in out if any(ss)]
def finger(p): return [(q[0],q[1]) for q in json.load(open(p))]
def draws(rng):
    A=[]
    for f in sorted(glob.glob(D+'qd/q_*.nd')):
        for l in open(f).read().split('\n')[:-1][:700]:
            d=json.loads(l)
            if d['recognized']:
                s=[list(zip(*q)) for q in d['drawing']];A.append((10,s))
                if len(s)>3:A.append((10,s[:int(rng.integers(2,len(s)))]))
    return [A[i] for i in rng.permutation(len(A))]
Y,X=np.mgrid[0:28,0:28];G=np.stack([X.ravel(),Y.ravel()],1).astype(np.float32)
def even(s,n=40):
    s=np.asarray(s,np.float32)
    if len(s)==1:return np.repeat(s,2,0)
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(s,axis=0).T))]
    if d[-1]<1e-6:return s[:2]
    t=np.linspace(0,d[-1],n);return np.stack([np.interp(t,d,s[:,0]),np.interp(t,d,s[:,1])],1).astype(np.float32)
def raster(a):
    (label,ss),seed=a;P=[even(s) for s in ss]
    if seed is not None:
        r=np.random.default_rng(seed)
        if label==0 and len(P)==1 and len(P[0])>9 and r.random()<.5: # a 0 that stops short, or runs on over its start
            n=len(P[0]);k=int(r.integers(0,8));P=[P[0][:n-k] if r.random()<.5 else np.concatenate([P[0],P[0][1:k+1]+r.uniform(-.06,.06,2)*np.ptp(P[0])])]
        elif label<10 and r.random()<.3: # ends a little cut
            P=[p[int(r.integers(0,3)):len(p)-int(r.integers(0,3))] if len(p)>9 else p for p in P]
        t=r.uniform(-.2,.2);M=np.array([[r.uniform(.72,1.35)*math.cos(t),-math.sin(t)+r.uniform(-.25,.25)],[math.sin(t),math.cos(t)]],np.float32)
        z=np.ptp(np.concatenate(P),0).max();P=[p@M.T+(r.normal(0,.02,2)*z if len(P)>1 else 0) for p in P]
    A=np.concatenate(P);lo,hi=A.min(0),A.max(0);k=22/max((hi-lo).max(),1e-3);c=(lo+hi)/2;d=np.full(784,99.,np.float32)
    for p in P:
        p=((p-c)*k+13.5).astype(np.float32);u,v=p[:-1],np.diff(p,axis=0);L=(v*v).sum(1)+1e-6
        w=G[:,None]-u;t=np.clip((w*v).sum(2)/L,0,1);d=np.minimum(d,((w-t[...,None]*v)**2).sum(2).min(1))
    return np.clip((1.9-np.sqrt(d))*255,0,255).astype(np.uint8)
def main():
    rng=np.random.default_rng(1);torch.manual_seed(1);t0=time.time()
    tr=finger(D+'corr_train.json')+pen(D+'orig.tra');te=finger(D+'corr_test.json');pt=pen(D+'orig.tes');N=draws(rng);nq=N[-1500:];N=N[:-1500]
    al=[(q,i) for i,q in enumerate(tr*4+N*2)]
    torch.set_num_threads(4)
    with Pool(4) as pool:
        T=lambda q:torch.tensor(np.stack(pool.map(raster,q,chunksize=200))).view(-1,1,28,28)
        XX=T(al);Xt,Xp,Xq=(T([(q,None) for q in S]) for S in (te,pt,nq))
    y=lambda S:torch.tensor([q[0] for q in S]);YY=torch.tensor([q[0][0] for q in al]);print('digits',len(tr),'drawings',len(N),'rows',len(al),round(time.time()-t0),'s',flush=True)
    C=(12,24,48)
    net=nn.Sequential(*[l for a,b in zip((1,)+C,C) for l in (nn.Conv2d(a,b,3,padding=1),nn.BatchNorm2d(b),nn.ReLU(),nn.MaxPool2d(2))],nn.Flatten(),nn.Dropout(.3),nn.Linear(C[2]*9,11))
    E,B,n=int(sys.argv[2]) if len(sys.argv)>2 else 6,256,len(XX);opt=torch.optim.AdamW(net.parameters(),1e-3,weight_decay=1e-3);sch=torch.optim.lr_scheduler.OneCycleLR(opt,8e-3,total_steps=E*(n//B+1))
    for e in range(E):
        net.train();p=torch.randperm(n);tot=0
        for i in range(0,n,B):
            j=p[i:i+B];l=F.cross_entropy(net(XX[j].float()/255),YY[j],label_smoothing=.03);opt.zero_grad();l.backward();opt.step();sch.step();tot+=l.item()*len(j)
        print(e,round(tot/n,4),round(time.time()-t0),'s',flush=True)
    net.eval()
    def show(net,w):
        with torch.no_grad():
            f=lambda X:torch.cat([net(x.float()/255).softmax(1) for x in X.split(2000)])
            a,b,c=f(Xt),f(Xp),f(Xq);print(w,'finger, new people %.4f'%(a[:,:10].argmax(1)==y(te)).float().mean(),'pen, new people %.4f'%(b[:,:10].argmax(1)==y(pt)).float().mean())
            for h in (.35,.5,.7,.8,.9):print('  drawing if over',h,': digits lost %.4f'%(a[:,10]>h).float().mean(),'0s lost %.4f'%(a[y(te)==0,10]>h).float().mean(),'drawings kept %.4f'%(c[:,10]>h).float().mean())
    show(net,'float')
    # batch norms folded into the convolutions, then 8 bits
    flat=nn.Sequential(*[l for i in (0,4,8) for l in (torch.nn.utils.fuse_conv_bn_eval(net[i],net[i+1]),nn.ReLU(),nn.MaxPool2d(2))],nn.Flatten(),net[-1]);W=[]
    for t in flat.parameters():
        a=t.detach().numpy();s=float(np.abs(a).max()/127);q=np.round(a/s).astype(np.int8);t.data=torch.tensor(q*s,dtype=torch.float32);W.append([s,base64.b64encode(q.tobytes()).decode()])
    show(flat,'8 bit');open('net.ts','w').write('// Made by train.py. Each entry: a scale, and weights of 8 bits in base64.\nexport const NET: [number, string][] = '+json.dumps(W)+';\n');print(len(json.dumps(W)),'bytes',round(time.time()-t0),'s')
if __name__=='__main__':main()
