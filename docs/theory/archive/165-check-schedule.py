N,L,P=285,12,5; w=0.2
F_max=(1+w)/(1+w-w*P); d=(F_max-1)/L; beta=(F_max-1)/P
g=1.000681; gam=[0,0]+[6]*10
b=[1,2.4903530220826808,3.2963455436177065,6.6205354589069954,21.827067107778547,22.427422388656996,145.74653274545437,145.86053561236892,146.26105041618627,147.77270184968165,149.36215872911302,151.77093655306743]
m=[266.94738415001092,644.95299305060144,971.13927108238192,911.03692327369254,403.54892762956035]
o=[57,114,171,228,285]
lv=[]; W=0.0; B=0.0; s=0; J=0; maxratio=0; nopurchase=0; maxprice=0; ok=True
for n in range(1,N+1):
    lv.append(0)
    U=sum(lv); F=1+beta*s
    I=F*(n+d*U); B+=n+d*U; Wc=W; W+=I
    bought=0
    for p in [p for p in range(P) if o[p]==n]:
        M=m[p]*g**J
        openmax=max(b[l]*g**J for l in range(L) if n>=gam[l])
        if not (Wc< M <= Wc+I and M>openmax): ok=False; print("monument rule fails",p,Wc,M,Wc+I,openmax)
        W-=M; J+=1; s+=1; W+=beta*B; bought+=1; maxprice=max(maxprice,M)
    while True:
        cand=[(b[l]*g**J,i) for i,l in enumerate(lv) if l<L and n>=gam[l]]
        if not cand: break
        pr,i=min(cand)
        if W>=pr: W-=pr; lv[i]+=1; J+=1; bought+=1; maxprice=max(maxprice,pr)
        else: break
    if bought==0: nopurchase+=1
    Fn=1+beta*s; Inext=Fn*(n+1+d*sum(lv))
    if n<N: maxratio=max(maxratio,W/I)
print("ok",ok,"J",J,"of",L*N+P,"lessons without purchase",nopurchase,"max wallet/payment",round(maxratio,4),"final wallet",round(W,2),"final payment",round(I,2),"max price",round(maxprice,2))
