import json,os,urllib.request
E=os.environ.get("MAKEFUN_ENV_URL")
F="abcdefgh"
A=[0,0,2,4,7,11,16,0]
def t(r,f): return r*4+f//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
NB=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 NB.append([(t(r+dr,f+df),t(r+2*dr,f+2*df)) for dr,df in((1,1),(1,-1),(-1,1),(-1,-1))])
NM=[F[(i&3)*2+((i>>2)&1)]+str((i>>2)+1) for i in range(32)]
V=[[0]*32 for _ in range(5)]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);c=3*(2<=r<=5 and 2<=f<=5)
 V[1][i]=100+A[r]+c;V[3][i]=-100-A[7-r]-c;V[2][i]=124+3*(min(f,7-f)+min(r,7-r));V[4][i]=-V[2][i]
for i,b in enumerate([0,8,4,8]): V[1][i]+=b;V[3][31-i]-=b
TT={};KL={};H={}
LIM=12000
N=[0]
class X(Exception): pass
def post(p,bo):
 try:
  q=urllib.request.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
  with urllib.request.urlopen(q,timeout=9) as r: return json.load(r)
 except Exception as e:print(p,"err",e)
def gen(b,c):
 out=[];pa=[];ca=[]
 DD=(0,1) if c==0 else (2,3)
 def jp(i,p):
  mv=False
  for d in range(4) if p%2==0 else DD:
   st,ln=NB[i][d]
   if ln<0 or b[ln] or not b[st] or (b[st]-1)//2==c: continue
   q=b[st];b[i]=0;b[st]=0
   cr=p&1 and ((c==0 and ln>>2==7) or (c==1 and ln>>2==0))
   b[ln]=p+1 if cr else p
   pa.append(ln);ca.append((st,q))
   if cr: out.append((tuple(pa),tuple(ca)))
   else: mv=True;jp(ln,b[ln])
   pa.pop();ca.pop();b[ln]=0;b[st]=q;b[i]=p
  if not mv and len(pa)>1: out.append((tuple(pa),tuple(ca)))
 for i,p in enumerate(b):
  if p and (p-1)//2==c:
   pa.append(i);jp(i,p);pa.pop()
 if out: return out
 for i,p in enumerate(b):
  if p and (p-1)//2==c:
   for d in range(4) if p%2==0 else DD:
    st=NB[i][d][0]
    if st>=0 and not b[st]: out.append(((i,st),()))
 return out
def ev(b):
 t=0;m=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;t+=V[p][i];v=100 if p&1 else 130;m+=v if p<3 else -v
 return t+int(m*(24-n)/96)
def app(b,m):
 p=b[m[0][0]];b[m[0][0]]=0
 for s,_ in m[1]: b[s]=0
 e=m[0][-1];cr=p&1 and ((p<3 and e>>2==7) or (p>2 and e>>2==0))
 b[e]=p+1 if cr else p
 return p
def unapp(b,m,p):
 e=m[0][-1];b[e]=0
 for s,q in m[1]: b[s]=q
 b[m[0][0]]=p
def qs(b,c,a,be,pl):
 N[0]+=1
 if N[0]>LIM: raise X
 ms=gen(b,c)
 if not ms: return -99999+pl
 cp=[m for m in ms if m[1]]
 if not cp or pl>60: return (1 if c==0 else -1)*ev(b)
 cp.sort(key=lambda m:-len(m[1]))
 for m in cp:
  p=app(b,m);v=-qs(b,1-c,-be,-a,pl+1);unapp(b,m,p)
  if v>a: a=v
  if a>=be: break
 return a
def sr(b,c,d,a,be,pl):
 N[0]+=1
 if N[0]>LIM: raise X
 ky=(tuple(b),c);e=TT.get(ky)
 if e and e[0]>=d and (e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=a): return e[1]
 ms=gen(b,c)
 if not ms: return -99999+pl
 if d<=0: return qs(b,c,a,be,pl)
 tm=e[3] if e else None
 kl=KL.get(pl,[])
 ms.sort(key=lambda m:(m!=tm,-len(m[1]),m not in kl,-H.get(m,0)))
 a0=a;best=-999999;bm=None
 for m in ms:
  p=app(b,m);v=-sr(b,1-c,d-1,-be,-a,pl+1);unapp(b,m,p)
  if v>best: best=v;bm=m
  if v>a: a=v
  if a>=be:
   if not m[1]: KL[pl]=([m]+kl)[:2];H[m]=H.get(m,0)+d*d
   break
 if len(TT)>300000: TT.clear()
 TT[ky]=(d,best,1 if best>=be else 2 if best<=a0 else 0,bm)
 return best
def s_of(m): return "".join(NM[s] for s in m[0])
def fb(l): return l[0]
def choose(pos,legal):
 f=pos.split();b=[".bBwW".find(ch) for ch in f[0]]
 c=f[1]=="w"
 ms=gen(b,c)
 if len(ms)==1: return s_of(ms[0])
 N[0]=0;best=None
 try:
  for d in range(1,13):
   bb=None;bs=-999999
   for m in sorted(ms,key=lambda m:(m!=best,-len(m[1]))):
    p=app(b,m);v=-sr(b,1-c,d-1,-999999,999999,1);unapp(b,m,p)
    if v>bs: bs=v;bb=m
   best=bb
   if bs>90000: break
 except X: pass
 s=s_of(best) if best else s_of(ms[0])
 return s if s in legal else fb(legal)
while True:
 g=post("/game",{})
 if not g or g.get("status")=="done": break
 while g["status"]=="your_move":
  try: mv=choose(g["position"],g["legal_moves"])
  except Exception: mv=g["legal_moves"][0]
  h=post("/move",{"game":g["game"],"move":mv})
  if h is None:
   h=post("/move",{"game":g["game"],"move":fb(g["legal_moves"])})
   if h is None: post("/resign",{"game":g["game"]});break
  g=h
print("done:",g['wins'],g['draws'],g['losses'])
