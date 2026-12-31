# Trains the sign reader inside board.html (its NET): ten digits, and an eleventh answer, "a drawing". Needs numpy and
# torch, and in the working directory: mnist.npz (tf-keras-datasets), UCI pendigits-orig .tra and .tes unpacked as orig.tra
# and orig.tes, and the starts of some Quick, Draw! simplified drawings as q_<name>.nd. Writes w2.json, which is NET.
import re,numpy as np,torch,torch.nn as nn,torch.nn.functional as F,base64,json,math
rng=np.random.default_rng(1);torch.manual_seed(1);torch.set_num_threads(4)
def parse(p):
    out=[];cur=None;st=None
    for l in open(p,errors='ignore'):
        m=re.match(r'\.SEGMENT DIGIT.*"(\d)"',l)
        if m: cur=[int(m[1]),[]];out.append(cur);continue
        if l.startswith('.PEN_DOWN'): st=[];cur and cur[1].append(st)
        elif l.startswith('.PEN_UP'): st=None
        elif st is not None:
            q=l.split()
            if len(q)==2:
                try: st.append((float(q[0]),-float(q[1])))
                except: pass
    return [(d,[np.array(s) for s in ss if len(s)]) for d,ss in out if any(len(s) for s in ss)]
Y,X=np.mgrid[0:28,0:28];G=np.stack([X.ravel(),Y.ravel()],1).astype(np.float32)
def raster(ss,aug=False):
    P=[s.astype(np.float32) for s in ss]
    if aug:
        a=rng.uniform(-.2,.2);sh=rng.uniform(-.25,.25);sx=rng.uniform(.75,1.25)
        M=np.array([[sx*math.cos(a),-math.sin(a)+sh],[math.sin(a),math.cos(a)]],np.float32);P=[p@M.T for p in P]
    A=np.concatenate(P);lo,hi=A.min(0),A.max(0);s=20/max((hi-lo).max(),1e-3);c=(lo+hi)/2
    d=np.full(784,9.,np.float32)
    for p in P:
        p=(p-c)*s+13.5
        if len(p)>26: p=p[np.linspace(0,len(p)-1,26).round().astype(int)]
        if len(p)==1:p=np.repeat(p,2,0)
        a,b=p[:-1],p[1:];v=b-a;L=(v*v).sum(1)+1e-6
        t=np.clip(((G[:,None]-a)*v).sum(2)/L,0,1);q=G[:,None]-a-t[...,None]*v
        d=np.minimum(d,np.sqrt((q*q).sum(2).min(1)))
    return np.clip(1.9-d,0,1).reshape(28,28)
tr,te=parse('orig.tra'),parse('orig.tes');print(len(tr),len(te),sum(len(s)>1 for _,s in tr))
def ds(D,n,aug): return np.stack([raster(s,aug) for _ in range(n) for _,s in D]),np.array([d for _ in range(n) for d,_ in D])
import glob
def draws():
    A=[]
    for f in sorted(glob.glob('q_*.nd')):
        for l in open(f).read().split('\n')[:-1][:420]:
            try: d=json.loads(l)
            except: continue
            s=[np.array(list(zip(*q)),float) for q in d['drawing']]
            if not d.get('recognized'): continue
            A.append((10,s))
            if len(s)>3: A.append((10,s[:int(rng.integers(2,len(s)))]))
    return [A[i] for i in rng.permutation(len(A))]
N=draws();nt=len(N)-900;print('drawings',len(N))
Xa,ya=ds(tr,3,True);Xt,yt=ds(te,1,False);Xn,yn=ds(N[:nt],2,True);Xq,yq=ds(N[nt:],1,False)
m=np.load('mnist.npz')
def rec(I):
    o=np.zeros((len(I),28,28),np.float32)
    for i,im in enumerate(I):
        r=np.where(im.max(1)>40)[0];c=np.where(im.max(0)>40)[0];g=im[r[0]:r[-1]+1,c[0]:c[-1]+1][:26,:26]/255.
        a,b=(28-g.shape[0])//2,(28-g.shape[1])//2;o[i,a:a+g.shape[0],b:b+g.shape[1]]=g
    return o
Xm,Xmt=rec(m['x_train'][:16000]),rec(m['x_test'][:3000])
XX=torch.tensor(np.concatenate([Xa,Xn,Xm]),dtype=torch.float32)[:,None];YY=torch.tensor(np.concatenate([ya,yn,m['y_train'][:16000]])).long()
net=nn.Sequential(nn.Conv2d(1,10,5,stride=2),nn.ReLU(),nn.Conv2d(10,20,3,stride=2),nn.ReLU(),nn.Flatten(),nn.Dropout(.25),nn.Linear(20*5*5,48),nn.ReLU(),nn.Linear(48,11))
E=9;B=128;n=len(XX);opt=torch.optim.Adam(net.parameters(),2e-3);sch=torch.optim.lr_scheduler.OneCycleLR(opt,4e-3,total_steps=E*(n//B+1))
for e in range(E):
    net.train();p=torch.randperm(n)
    for i in range(0,n,B):
        j=p[i:i+B];l=F.cross_entropy(net(XX[j]),YY[j]);opt.zero_grad();l.backward();opt.step();sch.step()
net.eval()
def acc(X,y):
    with torch.no_grad(): return (net(torch.tensor(X,dtype=torch.float32)[:,None]).argmax(1).numpy()==y).mean()
print('unseen writers',acc(Xt,yt),'mnist',acc(Xmt,m['y_test'][:3000]))
with torch.no_grad():
    z=net(torch.tensor(Xq,dtype=torch.float32)[:,None]).softmax(1).numpy();y=net(torch.tensor(Xt,dtype=torch.float32)[:,None]).softmax(1).numpy()
    print('drawings kept as drawings',(z[:,10]>.35).mean(),'digits wrongly kept',(y[:,10]>.35).mean())
W=[]
for t in net.parameters():
    a=t.detach().numpy();s=float(np.abs(a).max()/127);q=np.round(a/s).astype(np.int8);t.data=torch.tensor(q*s,dtype=torch.float32);W.append([s,base64.b64encode(q.tobytes()).decode()])
print('int8',acc(Xt,yt));json.dump(W,open('w2.json','w'));json.dump([[d,[s.tolist() for s in ss]] for d,ss in te[::7]],open('test.json','w'))
import os;print(os.path.getsize('w2.json'))
