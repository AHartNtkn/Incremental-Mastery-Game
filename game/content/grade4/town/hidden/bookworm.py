"""The bookworm who lives in the apple on the teacher's desk (hidden.json, bookworm): knock on the apple and a little door
opens on it, reading. frame(t) is the apple at t seconds, drawn over the hall's own picture.

    python3 bookworm.py     writes bookworm.png, its different drawings side by side, and its entry in hidden.json"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).parent
HALL = np.array(Image.open(HERE.parent / "scenery/hall.png").convert("RGBA"))
hx = lambda s: np.array([int(s[i:i + 2], 16) / 255 for i in (1, 3, 5)])
im0 = HALL[..., :3]
X0,Y0,W,H=41,20,47,34
P={'.':None,'h':'#2d514a','k':'#30151b','d':'#4e2c2f','l':'#c39d63','m':'#724f40','g':'#98ca6c','G':'#72a759','w':'#faf3e0','c':'#e4bd83','b':'#3d6fb5','B':'#2c4f94','y':'#fbca67','n':'#2b2140','p':'#4e0632','r':'#9e3443','R':'#6f0f32','f':'#f3e3b8','F':'#d7ae76','s':'#c34a48'}
def put(a,rows,x,y,clip=None):
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            if P[c] and 0<=y+j<H and 0<=x+i<W and (clip is None or clip[y+j,x+i]): a[y+j,x+i]=(hx(P[c])*255).round()
CX,CY,RX,RY=22.5,18,6.7,8.2
yy,xx=np.mgrid[:H,:W]
def disc(cx,rx,ry=RY,cy=CY): return ((xx+.5-cx)/max(rx,.01))**2+((yy+.5-cy)/ry)**2<=1
APPLE=['#e16052','#c34a48','#9e3443','#6f0f32','#4e0632']
def worm(a,look,blink,smile,dy,page,clip):
    e={'down':('wwkww','nwknw'),'down2':('wwkww','wnkwn'),'up':('nwkwn','wwkww'),'you':('nwkwn','nwkwn')}[look]
    if blink: e=('ggkgg','kkkkk')
    x,y=19,13+dy
    put(a,['nnnnnnn','.nnnnn.'],x,y-2,clip);put(a,['y','y'],x+6,y-1,clip)
    m=(['Ggggggg','.hgggh.','..hhh..'] if smile else ['Ggggggg','.gggGG.','.ggggG.'])
    put(a,['gggggGG','gkkgkkG','k'+e[0]+'k','k'+e[1]+'k','gkkgkkG']+m+['.ggggG.']*2,x,y,clip)
    pg=[['wwwwcwwww','wccwcwccw','wwwwcwwww'],['wwwfcwwww','wccfcwccw','wwwfcwwww'],['wwwwwcwww','wccwfcccw','wwwwwcwww']][page]
    put(a,['b'+r+'b' for r in pg]+['bbbbbBbbbbb'],17,21,clip)
def frame(t):
    a=im0[Y0:Y0+H,X0:X0+W].copy()
    if t<0: return a
    if t<.5: # a knock, and the apple stirs
        k=int(t*10+1e-6);s=[1,0,-1,0,0][k]
        if s: # the apple's upper part leans a pixel
            red=(a[...,0].astype(int)-a[...,1]>70);b=a.copy()
            for y in range(4,14): 
                q=np.where(red[y])[0]
                if len(q): r=a[y,q[0]:q[-1]+1].copy();b[y,q[0]+s:q[-1]+1+s]=r;b[y,q[0] if s>0 else q[-1]]=a[y,q[0]-1 if s>0 else q[-1]+1]
            a=b
        return a
    o=min(1,max(0,(t-.5)/.4)) if t<5 else min(1,max(0,(5.7-t)/.4))
    if o<=0:return a
    o=[.0,.35,.7,1][min(3,int(o*3+.99))]
    hole=disc(CX,RX);rim=disc(CX,RX+.95,RY+.95)&~hole
    a[rim]=hx('#6f0f32')*255;a[hole]=hx(P['k'])*255
    a[hole&disc(CX+1,5,5,CY-2)]=hx(P['d'])*255
    u=t-.9;look,bl,sm,dy,pg='down',False,False,0,0
    if u<1.7: look='down' if int(u*2.2)%2==0 else 'down2';pg={0:1,1:2}.get(int((u-1.1)*8),0) if u>1.1 else 0
    elif u<3.4: look='you';dy=-1;bl=2.3<u<2.45;sm=u>2.45
    else: look='down'
    worm(a,look,bl,sm,dy,pg,hole)
    # the door: a round piece of the apple's skin, hinged on the left, its pale inside showing once it is past half way
    c=np.cos(o*2.2);w=abs(c)*2*RX;x0=CX-RX if c>0 else CX-RX-w
    d=disc(x0+w/2,max(w/2,.8))
    if c>0: a[d]=im0[Y0:Y0+H,X0:X0+W][d];a[d&~disc(x0+w/2-1,max(w/2,.8))]=hx('#6f0f32')*255
    else: a[d]=hx(P['r'])*255;i=disc(x0+w/2+.6,max(w/2-.7,.5),RY-1);a[i]=hx(P['f'])*255;a[i&(yy>CY+3)]=hx(P['F'])*255
    return a


if __name__ == "__main__":
    base = frame(-1)
    drawings, play = [], []
    for i in range(58):
        a = frame(i / 10 + 1e-6)
        rgba = np.dstack([a, np.where((a != base).any(2), 255, 0).astype("uint8")])
        rgba[rgba[..., 3] == 0] = 0
        k = next((k for k, d in enumerate(drawings) if (d == rgba).all()), len(drawings))
        if k == len(drawings):
            drawings.append(rgba)
        play.append(k)
    Image.fromarray(np.concatenate(drawings, 1)).save(HERE / "bookworm.png", optimize=True)
    file = HERE.parent / "hidden.json"
    all = json.loads(file.read_text()) if file.exists() else {}
    # the hall stands at the origin, its picture's middle there; the part to tap is the apple itself
    all["bookworm"] = {"x": X0 + W / 2 - HALL.shape[1] / 2, "y": Y0 + H / 2 - HALL.shape[0] / 2, "foot": 0.01, "wide": W,
                       "tap": {"x": 14, "y": 4, "w": 28, "h": 26}, "play": play, "sound": "knock"}
    file.write_text("{\n" + ",\n".join(f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in all.items()) + "\n}\n")
    print(len(drawings), "drawings")
