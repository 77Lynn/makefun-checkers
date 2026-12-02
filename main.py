# Checkers engine
import json,os
from urllib.request import Request,urlopen
N=[chr(97+((i&3)*2+(i>>2&1)))+str((i>>2)+1)for i in range(32)]
DR=((-1,1),(1,1),(-1,-1),(1,-1))
def NB(i,d,g):
 r,f=i>>2,(i&3)*2+(i>>2&1);a,b=f+d,r+g
 return b*4+(a>>1)if 0<=a<8 and 0<=b<8 else-1
S=[[NB(i,d,g)for d,g in DR]for i in range(32)]
J=[[NB(t,d,g)if t>=0 else-1 for t,(d,g)in zip(row,DR)]for row in S]
D={(a,J[a][d]):S[a][d]for a in range(32)for d in range(4)if J[a][d]>=0}
MP=[0]*32;KP=[0]*32
for i in range(32):
 r,f=i>>2,(i&3)*2+(i>>2&1);v=(0,1,3,5,8,12,17,0)[r]
 if i in(13,14,17,18):v+=4
 if f%7==0:v-=2
 if r==0:v+=(0,6,3,6)[i&3]
 MP[i]=v;KP[i]=3*(min(f,7-f)+min(r,7-r))-9
KV=150
def JP(s,k,o,e,w,c,p,u):
 g=0
 for d in(range(4)if k else w):
  m=S[s][d];l=J[s][d]
  if l<0 or not e>>m&1 or o>>l&1:continue
  g=1;p.append(l)
  if not k and l>>2==c:u.append(tuple(p))
  else:JP(l,k,o^(1<<s)^(1<<m)^(1<<l),e^(1<<m),w,c,p,u)
  p.pop()
 if not g and len(p)>1:u.append(tuple(p))
def G(bm,bk,wm,wk,sd):
 if sd:m,kg,em,ek,w,c=wm,wk,bm,bk,(2,3),0
 else:m,kg,em,ek,w,c=bm,bk,wm,wk,(0,1),7
 o=bm|bk|wm|wk;cp=[];mv=[];x=m|kg
 while x:
  b=x&-x;x^=b;s=b.bit_length()-1
  JP(s,kg>>s&1,o,em|ek,w,c,[s],cp)
  for d in(range(4)if kg>>s&1 else w):
   t=S[s][d]
   if t>=0 and not o>>t&1:mv.append((s,t))
 return cp or mv
def A(bm,bk,wm,wk,sd,p):
 if sd:m,kg,em,ek=wm,wk,bm,bk
 else:m,kg,em,ek=bm,bk,wm,wk
 s,e=p[0],p[-1];cap=0
 for a,b in zip(p,p[1:]):
  if abs(a//4-b//4)==2:cap|=1<<D[(a,b)]
 em&=~cap;ek&=~cap
 if kg>>s&1:kg=kg^(1<<s)^(1<<e)
 else:
  m^=1<<s
  if e>>2==(0 if sd else 7):kg|=1<<e
  else:m|=1<<e
 return(em,ek,m,kg)if sd else(m,kg,em,ek)
def E(bm,bk,wm,wk):
 s=0;q=0
 for x,v,tb,sg in((bm,100,MP,1),(bk,KV,KP,1),(wm,100,MP,-1),(wk,KV,KP,-1)):
  while x:
   b=x&-x;x^=b;i=b.bit_length()-1;s+=sg*(v+tb[i if sg>0 else 31-i]);q+=sg*v
 t=bm.bit_count()+bk.bit_count()+wm.bit_count()+wk.bit_count()
 return s+int(q*(24-t)/96)
TT={};KL={};ND=[0];LM=[0]
class TO(Exception):pass
def R(bm,bk,wm,wk,sd,dep,al,be,ply,nc):
 ND[0]+=1
 if ND[0]>LM[0]:raise TO
 key=(bm,bk,wm,wk,sd);e=TT.get(key);tm=None
 if e and dep>0:
  tm=e[3]
  if e[0]>=dep:
   if e[2]==0:return e[1]
   if e[2]==1:al=max(al,e[1])
   else:be=min(be,e[1])
   if al>=be:return e[1]
 mv=G(bm,bk,wm,wk,sd)
 if not mv:return ply-100000
 if dep<=0 and abs(mv[0][0]//4-mv[0][1]//4)!=2:
  v=E(bm,bk,wm,wk);return v if sd==0 else-v
 ek=bk if sd else wk;kil=KL.get(ply,());kd={}
 for m in mv:
  v=0
  for a,b in zip(m,m[1:]):
   if abs(a//4-b//4)==2:v+=3 if ek>>D[(a,b)]&1 else 1
  if v==0 and m in kil:v+=.5
  kd[m]=v
 mv.sort(key=kd.get,reverse=True)
 if tm in mv:mv.remove(tm);mv.insert(0,tm)
 best=-1e9;bmv=None;a0=al;cd=dep-1 if len(mv)>1 or dep<=0 else dep
 for m in mv:
  c=A(bm,bk,wm,wk,sd,m);ic=abs(m[0]//4-m[1]//4)==2;n2=0 if ic else nc+1
  if not ic and nc+1>=40:v=0
  else:v=-R(*c,1-sd,cd,-be,-al,ply+1,n2)
  if v>best:best=v;bmv=m
  if v>al:al=v
  if al>=be:
   if kd[m]<1:KL[ply]=(m,)
   break
 if dep>=0 and len(TT)<4e5:TT[key]=(dep,best,2 if best<=a0 else 1 if best>=be else 0,bmv)
 return best
def P(bm,bk,wm,wk,sd,ncp=0):
 mv=G(bm,bk,wm,wk,sd)
 if len(mv)==1:return mv[0]
 t=bm.bit_count()+bk.bit_count()+wm.bit_count()+wk.bit_count();ND[0]=0;LM[0]=5300+680*t;best=mv[0];d=0
 while d<40:
  d+=1
  try:
   bv=-1e9;nb=best;mv.sort(key=lambda m:m!=best)
   for m in mv:
    c=A(bm,bk,wm,wk,sd,m)
    v=-R(*c,1-sd,d-1,-1e9,-bv,1,0 if abs(m[0]//4-m[1]//4)==2 else ncp+1)
    if v>bv:bv=v;nb=m
   best=nb
  except TO:break
 return best
PO=lambda p,b:json.loads(urlopen(Request(U+p,data=json.dumps(b).encode())).read())
U=os.environ["MAKEFUN_ENV_URL"]
while 1:
 g=PO("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  L=g["legal_moves"];f=g["position"].split();bm=bk=wm=wk=0
  for i,c in enumerate(f[0]):
   if c=="b":bm|=1<<i
   elif c=="B":bk|=1<<i
   elif c=="w":wm|=1<<i
   elif c=="W":wk|=1<<i
  try:mv="".join(N[i]for i in P(bm,bk,wm,wk,0 if f[1]=="b"else 1,int(f[2])))
  except:mv=L[0]
  if mv not in L:mv=L[0]
  try:g=PO("/move",{"game":g["game"],"move":mv})
  except:g=PO("/move",{"game":g["game"],"move":L[0]})
