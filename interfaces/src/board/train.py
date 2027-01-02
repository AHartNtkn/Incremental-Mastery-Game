# Trains the reader's two networks and writes net.ts, in about five minutes. Needs numpy and torch, and a data folder (first
# argument) holding:
#  corr_train.json, corr_test.json, uji_train.json, uji_test.json: made by train_data.py
#  orig.tra, orig.tes: UCI pendigits-orig, unpacked
#  qd/q_<name>.nd: starts of Quick, Draw! simplified drawings. No round ones: a loop the size of a digit is a 0.
#  own.json, if there is one: digits written by players, [digit, strokes, finger, person, row]. Never put it in the repo.
# A second argument 'check' instead trains three times, without own.json and then with half of its rows, each time
# measured on the rows left out, and writes check_<which>.json.
import os
os.environ.setdefault('OMP_NUM_THREADS','4')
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
def curve(P,n=12): # through the points
    P=np.asarray(P,float);Q=np.r_[P[:1],P,P[-1:]];t=np.linspace(0,1,n,endpoint=False)[:,None];a,b,c,d=(Q[i:len(P)-1+i] for i in range(4))
    return np.concatenate([.5*(2*b[i]+(c[i]-a[i])*t+(2*a[i]-5*b[i]+4*c[i]-d[i])*t*t+(3*b[i]-a[i]-3*c[i]+d[i])*t**3) for i in range(len(b))]+[P[-1:]])
def drawn(rng,n): # 9s with a narrow, leaning loop, whose stem rises above the loop's start and is crossed by it, and as many 4s with
    # a closed top, which look most like them. Few people here write either, and players do. The stem runs from (0,0) to y = 1.
    r,out=rng,[];J=lambda *p:[(x+r.normal(0,.02),y+r.normal(0,.02)) for x,y in p]
    for _ in range(n):
        foot=r.uniform(-.15,.3);up=r.uniform(0,.3);low=up+r.uniform(.3,.6);w=r.uniform(.3,.75);stem=lambda y:(foot*y*y,y)
        tail=r.uniform(-.05,.45);bow=r.uniform(-.06,.1);left=-w*r.uniform(.85,1)
        loop=curve(J((tail,up),(-.3*w,up+r.uniform(.05,.2)*(low-up)),(-.72*w-bow/2,up+r.uniform(.35,.55)*(low-up)),(left,low-.12*(low-up)),(-.72*w,low),(-.32*w,low-r.uniform(.1,.3)*(low-up)),(-.06-bow/3,up+r.uniform(.15,.4)*(low-up)),(0,0)))
        down=curve(J((0,0),stem(.35),stem(.7),stem(1)));u=r.random()
        out.append((9,[np.concatenate([loop,down[1:]])] if u<.6 else [loop,down] if u<.8 else [loop[:-int(r.integers(8,22))],down] if u<.95 else [down,loop[:-int(r.integers(8,22))]]))
        bar=r.uniform(.45,.75);top=r.uniform(-.12,.12),r.uniform(-.1,.15);right=r.uniform(.05,.5);k=r.uniform(-.06,.06)
        side=J(top,(-w*.5+k,(top[1]+bar)/2+k),(-w,bar));across=J((-w,bar),(-w*.3,bar+r.uniform(-.05,.05)),(right,bar+r.uniform(-.12,.08)))
        side,across=curve(side),curve(across);down=curve(J((0,r.uniform(-.1,.1)),stem(.35),stem(.7),stem(1)));u=r.random();L=np.concatenate([side,across])
        out.append((4,[L,down] if u<.6 else [np.concatenate([L,down])] if u<.75 else [side,across,down] if u<.85 else [down,L]))
    return out
Y,X=np.mgrid[0:28,0:28];MAPS=7
G=np.stack([X.ravel(),Y.ravel()],1).astype(np.float32)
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
        # 4 and 9 are told apart by where the hand starts and turns, not by how many strokes it takes or whether the loop
        # closes, and the people here don't write them in enough ways to show that
        p,u=P[0],r.random();size=np.ptp(np.concatenate(P),0).max()
        if label==4 and len(P)==2 and min(map(len,P))>9:
            if u<.35:P=[even(np.concatenate(P))]
            elif u<.55:P=[p+(P[1][0]-p[0])*np.linspace(1,0,len(p))[:,None]**2,P[1]]
        elif label==9 and len(P)==1 and len(p)>30:
            if r.random()<.35: # the top starts out past the stem, and the stem crosses it
                P=[p+np.array([r.uniform(.05,.4),r.uniform(-.12,.06)])*size*(np.linspace(1,0,len(p))[:,None]**r.uniform(2,5))];p=P[0]
            elif u<.35:P=[even(p[int(r.integers(1,13)):])]
            elif u<.5:i=14+int(np.argmin(p[14:32,1]));P=[even(p[:i]),even(p[i:])]
        elif label==9 and len(P)==2 and u<.35:P=[even(np.concatenate(P))]
        if r.random()<.5: # no two are quite alike
            z=np.ptp(np.concatenate(P),0).max();w=r.uniform(-.05,.05,(2,2));f=r.uniform(.6,1.6,2)*2*np.pi/z;h=r.uniform(0,6.3,2)
            P=[p+np.stack([w[0,0]*z*np.sin(p[:,1]*f[0]+h[0]),w[1,0]*z*np.sin(p[:,0]*f[1]+h[1])],1) for p in P]
        t=r.uniform(-.2,.2);M=np.array([[r.uniform(.72,1.35)*math.cos(t),-math.sin(t)+r.uniform(-.25,.25)],[math.sin(t),math.cos(t)]],np.float32)
        z=np.ptp(np.concatenate(P),0).max();P=[p@M.T+(r.normal(0,.02,2)*z if len(P)>1 else 0) for p in P]
        if r.random()<.25: # the first turn of a stroke cut straight
            z=np.ptp(np.concatenate(P),0).max();g=r.uniform(.1,.4)*z;P=[np.concatenate([p[:1],p[1:][np.cumsum(np.hypot(*(p[1:]-p[0]).T)>g)>0]]) if len(p)>9 and np.hypot(*(p-p[0]).T).max()>g else p for p in P];P=[even(p) for p in P]
        # the motion is a help, never the rule: some people draw a stroke backwards, or the strokes in another order
        if r.random()<.08: r.shuffle(P)
        if r.random()<.08: i=int(r.integers(len(P)));P[i]=P[i][::-1]
    A=np.concatenate(P);lo,hi=A.min(0),A.max(0);k=22/max((hi-lo).max(),1e-3);c=(lo+hi)/2;I=np.zeros((MAPS,784),np.float32)
    # map 0 is the shape. 1 to 4: the parts drawn rightward, leftward, downward, upward. 5: how late each part was drawn.
    # 6: the way of the lifted finger, from the end of a stroke to the start of the next.
    P=[((p-c)*k+13.5).astype(np.float32) for p in P];total=sum(len(p) for p in P);n=0
    def dist(p):
        u,v=p[:-1],np.diff(p,axis=0);L=(v*v).sum(1)+1e-6;w=G[:,None]-u;t=np.clip((w*v).sum(2)/L,0,1);return np.clip(1.9-np.sqrt(((w-t[...,None]*v)**2).sum(2)),0,1)
    for q,p in enumerate(P):
        h=dist(p);v=np.diff(p,axis=0);v=v/(np.hypot(*v.T)[:,None]+1e-6);late=(n+np.arange(1,len(p)))/total;n+=len(p)
        for m,f in enumerate((np.ones(len(v)),v[:,0].clip(0),(-v[:,0]).clip(0),v[:,1].clip(0),(-v[:,1]).clip(0),late)):I[m]=np.maximum(I[m],(h*f).max(1))
        if q:I[6]=np.maximum(I[6],dist(np.stack([P[q-1][-1],p[0]])).max(1))
    return (I*255).astype(np.uint8)
def fit(XX,YY,sees,E,seed):
    torch.manual_seed(seed);C=(16,32,48) if sees>1 else (12,24,48);B,n=256,len(XX)
    net=nn.Sequential(*[l for a,b in zip((sees,)+C,C) for l in (nn.Conv2d(a,b,3,padding=1),nn.BatchNorm2d(b),nn.ReLU(),nn.MaxPool2d(2))],nn.Flatten(),nn.Dropout(.3),nn.Linear(C[2]*9,11))
    opt=torch.optim.AdamW(net.parameters(),1e-3,weight_decay=1e-3);sch=torch.optim.lr_scheduler.OneCycleLR(opt,8e-3,total_steps=E*(n//B+1))
    for e in range(E):
        net.train();p=torch.randperm(n)
        for i in range(0,n,B):
            j=p[i:i+B];l=F.cross_entropy(net(XX[j,:sees].float()/255),YY[j],label_smoothing=.03);opt.zero_grad();l.backward();opt.step();sch.step()
    net.eval()
    # batch norms folded into the convolutions, then 8 bits
    flat=nn.Sequential(*[l for i in (0,4,8) for l in (torch.nn.utils.fuse_conv_bn_eval(net[i],net[i+1]),nn.ReLU(),nn.MaxPool2d(2))],nn.Flatten(),net[-1]);W=[]
    for t in flat.parameters():
        a=t.detach().numpy();s=float(np.abs(a).max()/127);q=np.round(a/s).astype(np.int8);t.data=torch.tensor(q*s,dtype=torch.float32);W.append([s,base64.b64encode(q.tobytes()).decode()])
    return flat,W
def main():
    rng=np.random.default_rng(1);t0=time.time();check='check' in sys.argv
    tr=finger(D+'corr_train.json')+pen(D+'orig.tra')+finger(D+'uji_train.json')*3;N=draws(rng);nq=N[-1500:];N=N[:-1500];M=drawn(rng,4000)
    own=[q for q in json.load(open(D+'own.json'))] if os.path.exists(D+'own.json') else [];OWN=60
    tests={'finger, new people':finger(D+'corr_test.json'),'pen, new people':finger(D+'uji_test.json')+pen(D+'orig.tes')[::3],'drawings':nq}
    with Pool(4) as pool:
        T=lambda q:torch.tensor(np.stack(pool.map(raster,q,chunksize=100))).view(-1,MAPS,28,28)
        X=T([(q,i) for i,q in enumerate(tr*3+N+M)]);Y=torch.tensor([q[0] for q in tr*3+N+M])
        Xt={k:T([(q,None) for q in v]) for k,v in tests.items()}
        if own:Xo=T([((q[0],q[1]),10**7+i) for i,q in enumerate(own*OWN)]);Yo=torch.tensor([q[0] for q in own*OWN]);X1=T([((q[0],q[1]),None) for q in own]);Y1=torch.tensor([q[0] for q in own]);R1=torch.tensor([q[4] for q in own])%2
    print('digits',len(tr),'rows',len(X),'own',len(own),round(time.time()-t0),'s',flush=True)
    for which in ('none','0','1') if check else ('all',):
        XX,YY=X,Y
        if own and which!='none':k=torch.ones(len(Yo),dtype=bool) if which=='all' else R1.repeat(OWN)==int(which);XX,YY=torch.cat([X,Xo[k]]),torch.cat([Y,Yo[k]])
        nets=[fit(XX,YY,s,5,1) for s in (1,MAPS)]
        with torch.no_grad():
            f=lambda Z:sum(torch.cat([net(z[:,:s].float()/255).softmax(1) for z in Z.split(1000)]) for (net,_),s in zip(nets,(1,MAPS)))/2
            for k,v in tests.items():
                a=f(Xt[k]);y=torch.tensor([q[0] for q in v]);g=a[:,:10].argmax(1)
                print(which,'|',k,'drawings kept %.4f'%(a[:,10]>.8).float().mean() if k=='drawings' else 'right %.4f'%(g==y).float().mean()+' lost %.4f'%(a[:,10]>.8).float().mean()+' 9 as 4 %d, 4 as 9 %d'%(((y==9)&(g==4)).sum(),((y==4)&(g==9)).sum()))
            if own:
                k=torch.ones(len(Y1),dtype=bool) if which in('none','all') else R1!=int(which);g=f(X1[k])[:,:10].argmax(1);y=Y1[k]
                print(which,'| own'+('' if which=='none' else ' (trained on)' if which=='all' else ', rows left out'),'right %d of %d, 9s %d of %d'%((g==y).sum(),len(y),((g==y)&(y==9)).sum(),(y==9).sum()),' wrong:',[(int(a),int(b)) for a,b in zip(y,g) if a!=b],round(time.time()-t0),'s',flush=True)
        W=[w for _,w in nets]
        if check:json.dump(W,open(f'check_{which}.json','w'))
        else:
            with open('net.ts','w') as o:
                o.write('// Made by train.py. Each entry: a scale, and weights of 8 bits in base64.\n')
                for name,w in zip(('SHAPE','MOTION'),W):o.write(f'export const {name}: [number, string][] = {json.dumps(w)};\n')
if __name__=='__main__':main()
