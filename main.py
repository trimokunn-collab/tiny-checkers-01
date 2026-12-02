import json,os,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL")
C=44067036856320;D=86570434560;E=int('aa55'*4,16);NA=int('fe'*8,16);EG=0xaa01800180018055;V=b"+)!,-<FY(*,15DY}"
N=[0];Q=[0];T={};H=[0]*4096;c=int.bit_count
def P(p,d):
 try:return json.load(u.urlopen(U+p,json.dumps(d).encode()))
 except:return
def B(x):
 while x:yield(x&-x).bit_length()-1;x&=x-1
def nm(p):return"".join(chr(97+s%8)+str(s//8+1)for s in p)
def ps(s):return[sum(1<<i*2+i//4%2 for i,c in enumerate(s)if c==t)for t in"bBwW"]
def jp(s,p,t,k,e,oc,b,c):
 f=s&7;g=0
 for o in(7,9,-7,-9):
  if k or(o>0)==b:
   dr=1-(o<0)*2;df=o-8*dr;m=s+o;l=m+o
   if 0<f+df<7>0<(s>>3)+dr<7 and(e&~t)>>m&1 and((~oc|t)>>l&1 or l==p[0]):
    g=1;q=t|1<<m;w=p+(l,);jp(l,w,q,k,e,oc,b,c)if k or l>>3!=7*b else c.append((w,q,1))
 len(p)>1>g and c.append((p,t,0))
def gn(A,bt):
 mM,mK,oM,oK=A if bt else A[2:]+A[:2]
 fo=oM|oK;o=mM|mK;oc=fo|o;cp=[]
 ds=(7,9,-7,-9)if bt else(-7,-9,7,9);mm=o,o,mK,mK;la=0
 for d,m in zip(ds,mm):
  mk=NA>>(d%16>7);x=(m&mk)<<d*(d>0)>>-d*(d<0)&fo&mk;la|=x<<d*(d>0)>>-d*(d<0)
 if la&E&~oc:
  for k,m in(0,mM),(1,mK):
   for s in B(m):jp(s,(s,),0,k,fo,oc,bt,cp)
  if cp:cp.sort(key=lambda m:-c(m[1]));return cp
 return qs(ds,mm,bt,mM,oc)
def qs(ds,mm,bt,mM,oc):
 T=0
 for d,m in zip(ds,mm):T|=(m&NA>>(d%16>7))<<d*(d>0)>>-d*(d<0)
 return[((s,t),0,mM>>s&1*(t>>3==7*bt))for t in B(T&E&~oc)for d,m in zip(ds,mm)for s in[t-d]if 0<=s<64 and(m&NA>>(d%16>7))>>s&1]
def ap(A,bt,m):
 p,t,c=m;s=p[0];e=p[-1];A=A[:];i=2-2*bt;u=1<<s|1<<e
 if c:A[i]^=1<<s;A[i+1]|=1<<e
 else:A[i+(A[i+1]>>s&1)]^=u
 A[2-i]&=~t;A[3-i]&=~t;return A
def kd(k,t):
 for i in range(9):
  if k&t or i>7:return i
  u=k&NA;v=k&NA>>1;k=(u<<7|v<<9|v>>7|u>>9)&E
def ev(A,bt,nc):
 m,k,a,v=A;b=m|k;w=a|v;n=c(b|w);e=E^b^w;d=c(k)-c(v);x=y=-1;z=100*(c(m)-c(a))+130*d
 s=z+5*d+3*(c(b&C)-c(w&C))+5*(c(k&D)-c(v&D))+23*(c(m&65535)*(a>0)-c(a>>48)*(m>0))+(4+2*(n<9))*(c((b<<7|b<<9|k>>7|k>>9)&e)-c((w>>7|w>>9|v<<7|v<<9)&e))
 if n<15:
  x=a>>8|(a&NA)>>7|a>>9&NA>>10;y=m<<8|m<<7&NA<<6|m<<9&NA<<9
  for _ in 8,16,32:x|=x>>_;y|=y<<_
 s+=sum((V[i]-32)*(c(m&(r:=255<<8*i))-c(a&(q:=255<<56-8*i)))+(V[i+8]-32)*(c(m&~x&r)-c(a&~y&q))for i in range(8))
 if n<11:
  if d>0 and z>=-50 or not d and k and z>=100:s+=40-9*kd(k,w)+3*c(v&EG)
  if d<0 and z<=50 or not d and v and z<=-100:s-=40-9*kd(v,b)+3*c(k&EG)
 s-=12+2*s*(1-bt)
 return s+abs(s)//(2-(s>0))*max(0,nc-20)//40
def sr(A,bt,d,al,be,nc,pl):
 N[0]+=d>0;Q[0]+=d<=0
 if max(N+Q)>7000:raise EOFError
 if nc>=40:g=(-1)**pl;return-55*g*(ev(A,bt,20)*g>=-80)
 ms=gn(A,bt);nb=not bt;q=pl+1
 if not ms:return-10**5+pl
 if d<=0:
  if d<-8 or not ms[0][1]:return ev(A,bt,nc)
  for m in ms:
   al=max(al,-sr(ap(A,bt,m),nb,d-1,-be,-al,0,q))
   if al>=be:return al
  return al
 k=(*A,bt);bm=None
 if(e:=T.get(k))and e[0]>=d:
  f,v,bm=e[1:]
  if(1,v>=be,v<=al)[f]:return v
 a0=al;bv=-1e9
 if d>1>ms[0][1]:ms.sort(key=lambda m:-H[m[0][0]<<6|m[0][-1]])
 ms.sort(key=lambda m:m!=bm)
 for i,m in enumerate(ms):
  B2=ap(A,bt,m);e=d-(not m[1]);n2=(nc+1)*(e<d)
  s=-sr(B2,nb,e,-be,-al,n2,q)if not i else-sr(B2,nb,d-1-(i>2<d>e),-al-1,-al,n2,q)
  if i and s>al:s=-sr(B2,nb,e,-be,-al,n2,q)
  if s>bv:bv=s;bb=m
  if s>al:al=s
  if al>=be:fl=1;H[m[0][0]<<6|m[0][-1]]+=d*d*(e<d);break
 else:fl=2-2*(bv>a0)
 if len(T)>3e5:T.clear()
 T[k]=(d,fl,bv,bb);return bv
def ch(A,bt,nc):
 ms=gn(A,bt)
 if len(ms)<2:return ms and nm(ms[0][0])or None
 N[0]=Q[0]=0;pw=0;F=-1e9,1e9
 for d in range(1,13):
  try:
   for a,b in((pw-40,pw+40),F)[d<3:]:
    w=a
    for m in ms:
     B2=ap(A,bt,m);n2=(nc+1)*(m[1]<1)
     s=-sr(B2,not bt,d-1,-b,-w,n2,1)
     if s>w:s=-sr(B2,not bt,d-1,-b,F[1],n2,1)
     if s>w:w=s;c=m
     if w>=b:break
    if a<w<b:break
   pw=w;ms.sort(key=c.__ne__)
  except EOFError:break
 return nm(ms[0][0])
while 1:
 g=P("/game",{})
 if not g or g["status"]=="done":break
 while g["status"]=="your_move":
  x,bt,nc=g["position"].split();A=ps(x);bt=bt=="b";nc=int(nc);G=g["game"]
  m=ch(A,bt,nc);L=g["legal_moves"]
  m in L or(m:=L[0])
  h=P("/move",J:={"game":G,"move":m})or P("/move",J|{"move":L[0]})
  if not h:P("/resign",{"game":G});break
  g=h
