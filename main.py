import os,json,urllib.request as u
M={".":0,"b":1,"B":2,"w":-1,"W":-2}
C="abcdefgh"
x=9876543210987654321
Z=[]
for _ in range(161):
 x^=x<<13;x&=0xffffffffffffffff;x^=x>>7;x^=x<<17;x&=0xffffffffffffffff
 Z.append(x)
S=Z.pop()
Z=[Z[i*32:(i+1)*32] for i in range(5)]
J=(3,4,-5,-4)
ND=[0];TT={};KL={};HI={}
BUD=15000
INF=10**6
def st(q,d):
 r=q//4
 t=q+(3,4,-5,-4)[d]+(r&1)
 if (d in(0,2) and r%2==0 and q%4==0) or (d in(1,3) and r%2 and q%4==3) or (d<2 and r==7) or (d>1 and r==0):return -1
 return t
def ds(p):
 return (0,1,2,3) if p*p==4 else ((0,1) if p>0 else (2,3))
def cp(b,s,i,pa,ou):
 p=b[i];f=False
 for d in ds(p):
  j=st(i,d)
  if j<0:continue
  k=st(j,d)
  if k<0 or b[j]*s>=0 or b[k]:continue
  q=b[j];b[j]=0;b[i]=0;b[k]=p
  if (p==1 and k//4==7) or (p==-1 and k//4==0):
   ou.append(pa+[k]);f=True
  else:f=cp(b,s,k,pa+[k],ou) or f
  b[k]=0;b[i]=p;b[j]=q
 if not f and len(pa)>1:
  ou.append(pa);return True
 return f
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:cp(b,s,i,[i],c)
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in ds(p):
    t=st(i,d)
    if t>=0 and b[t]==0:q.append((i,t))
 return q
def ev(b,s):
 t=0
 for q,p in enumerate(b):
  if p:
   r=q//4;f=(q%4)*2+(r&1)
   if p*p==1:
    v=100+((r if p>0 else 7-r)*6)+(3-abs(f-3))*2
    if (p>0 and r==0) or (p<0 and r==7):v+=6
   else:v=150+((3-abs(f-3))+(3-abs(r-3)))*2
   t+=v if p>0 else -v
 return t*s
def h0(b,s):
 z=S if s>0 else 0
 for q,p in enumerate(b):
  if p:z^=Z[p+2][q]
 return z
def do(b,h,mv,s):
 n=list(b);z=h^S;p=n[mv[0]];z^=Z[p+2][mv[0]];n[mv[0]]=0
 for a,c in zip(mv,mv[1:]):
  if c//4-a//4 in(2,-2):
   m=(a+c)//2+(a//4&1);q=n[m];z^=Z[q+2][m];n[m]=0
 q=mv[-1]
 if p==1 and q//4==7:p=2
 elif p==-1 and q//4==0:p=-2
 n[q]=p;z^=Z[p+2][q]
 return n,z
def nm(q):
 return C[(q%4)*2+(q//4)%2]+str(q//4+1)
def od(b,s,ms,h,pl):
 e=TT.get(h);tm=e[3] if e else None;kl=KL.get(pl,())
 def k(mv):
  v=0
  if mv==tm:v+=10000
  for x,y in zip(mv,mv[1:]):
   if y//4-x//4 in(2,-2):
    q=b[(x+y)//2+(x//4&1)];v+=100 if q*q==1 else 150
  if abs(b[mv[0]])==1 and mv[-1]//4 in(0,7):v+=60
  if mv in kl:v+=500
  v+=HI.get((mv[0],mv[-1]),0)
  return -v
 return sorted(ms,key=k)
class A(Exception):pass
def qs(b,h,s,a,be,pl):
 ND[0]+=1
 if ND[0]>=BUD:raise A
 v=ev(b,s)
 if v>=be:return be
 if v>a:a=v
 ms=gn(b,s)
 if not ms:return -100000+pl
 ms=sorted(ms,key=lambda m:-abs(b[(m[0]+m[1])//2+(m[0]//4&1)]))
 for mv in ms:
  if abs(mv[1]//4-mv[0]//4)!=2:return a
  nb,nh=do(b,h,mv,s)
  v=-qs(nb,nh,-s,-be,-a,pl+1)
  if v>a:a=v
  if a>=be:return be
 return a
def sr(b,h,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>=BUD:raise A
 e=TT.get(h)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:be=min(be,e[2])
  if a>=be:return e[2]
 if d<=0:return qs(b,h,s,a,be,pl)
 ms=gn(b,s)
 if not ms:return -100000+pl
 ms=od(b,s,ms,h,pl)
 a0=a;bv=-INF;bm=ms[0]
 for mv in ms:
  nb,nh=do(b,h,mv,s)
  v=-sr(nb,nh,-s,d-1,-be,-a,pl+1)
  if v>bv:bv=v;bm=mv
  if v>a:a=v
  if a>=be:break
 fl=1 if a>=be else(0 if bv>a0 else 2)
 if a>=be:
  k=KL.setdefault(pl,[])
  if mv not in k:
   k.insert(0,mv);del k[2:]
   HI[(mv[0],mv[-1])]=HI.get((mv[0],mv[-1]),0)+d*d
 if abs(bv)<90000:TT[h]=(d,fl,bv,bm)
 return bv
def bt(b,h,s):
 ms=gn(b,s)
 if len(ms)==1:return ms[0]
 ND[0]=0;best=ms[0];d=1
 try:
  while d<=24:
   a=-INF;bv=-INF;bb=ms[0]
   for mv in od(b,s,ms,h,0):
    nb,nh=do(b,h,mv,s)
    v=-sr(nb,nh,-s,d-1,-INF,-a,1)
    if v>bv:bv=v;bb=mv
    if v>a:a=v
   best=bb;d+=1
 except A:pass
 return best
def ps(t):
 f=t.split()
 return [M[c] for c in f[0]],1 if f[1]=="b" else -1
def rq(p,o):
 for _ in range(3):
  try:
   q=u.Request(os.environ["MAKEFUN_ENV_URL"]+p,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
   return json.load(u.urlopen(q,timeout=9))
  except Exception:continue
 raise SystemExit(1)
while True:
 g=rq("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  b,s=ps(g["position"])
  try:mv=bt(b,h0(b,s),s)
  except Exception:mv=gn(b,s)[0]
  g=rq("/move",{"game":g["game"],"move":"".join(nm(x) for x in mv)})
