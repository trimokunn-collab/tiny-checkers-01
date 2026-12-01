import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
C=44067036856320;D=86570434560;E=0xaa55aa55aa55aa55
N=[0];T={};BD=14000;K=[(0,0)]*64
def P(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode())
 try:
  with u.urlopen(q)as x:return json.load(x)
 except Exception:return None
def B(x):
 while x:
  l=x&-x;yield l.bit_length()-1;x^=l
def nm(s):return chr(97+(s&7))+str(s//8+1)
def ps(s):
 A=[0,0,0,0]
 for i,c in enumerate(s):
  if c!='.':A["bBwW".index(c)]|=1<<(i//4)*8+2*(i%4)+((i//4)&1)
 return A
def gn(A,bt):
 bm,bk,wm,wk=A
 if bt:mM,mK,oM,oK=bm,bk,wm,wk
 else:mM,mK,oM,oK=wm,wk,bm,bk
 fo=oM|oK;oc=fo|mM|mK;cp=[];qm=[]
 def jp(s,p,t,k):
  f=s&7;r=s>>3;g=0
  for o in(7,9,-7,-9):
   if k or(bt and o>0)or(not bt and o<0):
    df=1 if o in(9,-7)else-1;dr=1 if o>0 else-1;m=s+o;l=s+2*o
    if 0<=f+2*df<8 and 0<=r+2*dr<8 and fo>>m&1 and not t>>m&1 and(not oc>>l&1 or t>>l&1 or l==p[0]):
     g=1;q=t|1<<m;w=p+(l,)
     if not k and r+2*dr==7*bt:cp.append((w,q,1))
     else:jp(l,w,q,k)
  if not g and len(p)>1:cp.append((p,t,0))
 def st(s,k):
  f=s&7;r=s>>3
  for o in((7,9,-7,-9)if k else((7,9)if bt else(-9,-7))):
   df=1 if o in(9,-7)else-1;dr=1 if o>0 else-1;l=s+o
   if 0<=f+df<8 and 0<=r+dr<8 and not oc>>l&1:qm.append(((s,l),0,1 if not k and r+dr==7*bt else 0))
 for s in B(mM):jp(s,(s,),0,0)
 for s in B(mK):jp(s,(s,),0,1)
 if cp:
  cp.sort(key=lambda m:-m[1].bit_count());return cp
 for s in B(mM):st(s,0)
 for s in B(mK):st(s,1)
 return qm
def ap(A,bt,m):
 p,t,c=m;s=p[0];e=p[-1];bm,bk,wm,wk=A
 if bt:
  if bk>>s&1:bk^=(1<<s)|(1<<e)
  elif c:bm^=1<<s;bk|=1<<e
  else:bm^=(1<<s)|(1<<e)
  wm&=~t;wk&=~t
 else:
  if wk>>s&1:wk^=(1<<s)|(1<<e)
  elif c:wm^=1<<s;wk|=1<<e
  else:wm^=(1<<s)|(1<<e)
  bm&=~t;bk&=~t
 return[bm,bk,wm,wk]
def ev(A,bt,nc):
 bm,bk,wm,wk=A;bc=int.bit_count;b=bm|bk;w=wm|wk;em=E&~(b|w)
 s=100*(bc(bm)-bc(wm))+130*(bc(bk)-bc(wk))
 s+=sum((i*i+i)*(bc(bm&255<<8*i)-bc(wm&255<<8*(7-i)))for i in range(7))
 s+=4*(bc(b&C)-bc(w&C))+4*(bc(bk&D)-bc(wk&D))
 s+=5*(bc(bm&65535)*(wm>0)-bc(wm&65535<<48)*(bm>0))+(2+4*(bc(b|w)<=8))*(bc((b<<7|b<<9|bk>>7|bk>>9)&em)-bc((w>>7|w>>9|wk<<7|wk<<9)&em))
 if not bt:s=-s
 if nc>20:s+=(s if s>0 else-s//2)*(nc-20)//40
 return s
class X(Exception):pass
def sr(A,bt,d,al,be,nc,pl):
 N[0]+=1
 if N[0]>BD:raise X
 if nc>=40:g=(-1)**pl;return 0 if ev(A,bt,20)*g<-80 else-40*g
 ms=gn(A,bt)
 if not ms:return-10**5+pl
 if d<=0:
  if not ms[0][1]:return ev(A,bt,nc)
  for m in ms:
   s=-sr(ap(A,bt,m),not bt,0,-be,-al,0,pl+1)
   if s>al:al=s
   if al>=be:return al
  return al
 k=(*A,bt);e=T.get(k);bm=None
 if e and e[0]>=d:
  _,f,v,bm=e
  if f==0:return v
  if f==1 and v>=be or f==2 and v<=al:return v
 a0=al;bv=-10**9;bb=None
 for km in K[pl]+(bm,):
  if km in ms:ms.remove(km);ms.insert(0,km)
 for i,m in enumerate(ms):
  B2=ap(A,bt,m);n2=0 if m[1]else nc+1;e=d if m[1]else d-1
  if i==0:s=-sr(B2,not bt,e,-be,-al,n2,pl+1)
  else:
   s=-sr(B2,not bt,d-2 if i>2 and d>2 and not m[1]and not m[2]else d-1,-al-1,-al,n2,pl+1)
   if s>al:s=-sr(B2,not bt,e,-be,-al,n2,pl+1)
  if s>bv:bv=s;bb=m
  if s>al:al=s
  if al>=be:fl=1;K[pl]=(m,K[pl][0])if not m[1]else K[pl];break
 else:fl=0 if bv>a0 else 2
 if len(T)>3e5:T.clear()
 T[k]=(d,fl,bv,bb)
 return bv
def ch(A,bt,nc):
 ms=gn(A,bt)
 if not ms:return None
 if len(ms)==1:return"".join(nm(s)for s in ms[0][0])
 N[0]=0;bv=ms[0]
 for d in range(1,13):
  try:
   w=-10**9
   for m in ms:
    B2=ap(A,bt,m);n2=0 if m[1]else nc+1
    s=-sr(B2,not bt,d-1,-10**9,-w,n2,1)
    if s>w:s=-sr(B2,not bt,d-1,-10**9,10**9,n2,1)
    if s>w:w=s;c=m
   bv=c;ms.remove(c);ms.insert(0,c)
  except X:break
 return"".join(nm(s)for s in bv[0])
while 1:
 g=P("/game",{})
 if not g or g.get("status")=="done":break
 while g.get("status")=="your_move":
  p=g["position"].split();A=ps(p[0]);bt=p[1]=="b";nc=int(p[2])
  m=ch(A,bt,nc);L=g["legal_moves"]
  if m is None or m not in L:m=L[0]
  h=P("/move",{"game":g["game"],"move":m})
  if h is None:h=P("/move",{"game":g["game"],"move":L[0]})
  if h is None:
   P("/resign",{"game":g["game"]});break
  g=h
