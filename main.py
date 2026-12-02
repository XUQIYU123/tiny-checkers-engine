import http.client,json,os
S=[];J=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  u,v=r+a,f+b;S.append(u*4+v//2 if 0<=u<8 and 0<=v<8 else -1);u+=a;v+=b;J.append(u*4+v//2 if 0<=u<8 and 0<=v<8 else -1)
M=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
K=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
D=((0,1),(2,3),(0,1,2,3))
T={};P=[[0,0] for _ in range(128)];N=[0];NL=[0]
MV=100;KV=130
def jm(ms,a,q,g,d,o,t,n,c):
 f=0
 for e in d:
  l=J[q*4+e]
  if l<0 or o>>l&1:continue
  y=S[q*4+e]
  if not t>>y&1:continue
  f=1;v=n|1<<y
  if not g and c>>l&1:ms.append(a|l<<5|1024|v<<11)
  else:jm(ms,a,l,g,d,o^1<<y,t^1<<y,v,c)
 if not f and n:ms.append(a|q<<5|n<<11)
def gn(b,w,k,s):
 v=b if s==0 else w;t=w if s==0 else b;o=b|w;c=4026531840 if s==0 else 15;ms=[];qs=[];p=v
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;e=(k>>q)&1;d=D[2 if e else s];jm(ms,q,q,e,d,o^1<<q,t,0,c)
  if not ms:
   for a in d:
    y=S[q*4+a]
    if y>=0 and not o>>y&1:qs.append(q|y<<5|(0 if e else(1024 if c>>y&1 else 0)))
 return ms or qs
def ev(b,w,k,s):
 a=0;p=0;c=0;m=b
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;c+=1
  if k>>q&1:a+=KV;p+=K[q]
  else:a+=MV;p+=M[q]
 m=w
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;c+=1
  if k>>q&1:a-=KV;p-=K[31-q]
  else:a-=MV;p-=M[31-q]
 a+=p+int(a*(24-c)/96)
 return a if s==0 else -a
class Ab(Exception):pass
def dm(b,w,k,s,m,n):
 f=m&31;t=m>>5&31;r=m>>10&1;x=[b,w];v=n
 while v:
  l=v&-v;v^=l;x[s^1]^=l;k&=~l
 o=(k>>f)&1;x[s]^=1<<f;k^=o<<f;o|=r;x[s]|=1<<t;k|=o<<t
 return x[0],x[1],k
def od(ms,k,y,v):
 a,b=P[y];r=[]
 for m in ms:
  n=m>>11
  if m==v:q=600000
  elif n:q=500000+n.bit_count()*8+(n&k).bit_count()*4+(m>>10&1)
  elif m>>10&1:q=400000
  elif m==a or m==b:q=300000
  else:q=0
  r.append((-q,m))
 r.sort();return [m for _,m in r]
def sr(b,w,k,s,q,y,c,d,a,B,p):
 N[0]+=1
 if NL[0] and N[0]>=NL[0]:raise Ab
 if q>=40:return 0
 ms=gn(b,w,k,s)
 if not ms:return -100000+p
 if y>=c:return 0
 v=ms[0]>>11!=0
 if p>=128 or d<=0 and not v:return ev(b,w,k,s)
 z=b|w<<32|k<<64|s<<96|q<<97
 f=T.get(z);t=-1
 if f:
  t=f[3]
  if f[0]>=d:
   x=f[2]
   if f[1]==1 or f[1]==2 and x>=B or f[1]==3 and x<=a:return x
 ms=od(ms,k,p,t);X=-100001;Y=ms[0];C=a
 for m in ms:
  n=m>>11;nb,nw,nk=dm(b,w,k,s,m,n)
  Q=-sr(nb,nw,nk,s^1,0 if n else q+1,y+1,c,d-1,-B,-a,p+1)
  if Q>X:X=Q;Y=m
  if Q>a:a=Q
  if a>=B:
   if not n and not m>>10&1:
    if P[p][0]!=m:P[p][1]=P[p][0];P[p][0]=m
   break
 if len(T)>300000:T.clear()
 if d>0 and(p<1 or abs(X)<99000):T[z]=(d,3 if X<=C else 2 if X>=B else 1,X,Y)
 return X
def th(b,w,k,s,q,y,c,G):
 ms=gn(b,w,k,s)
 if len(ms)==1:return ms[0]
 N[0]=0;d=1;X=ms[0];z=b|w<<32|k<<64|s<<96|q<<97
 while d<=64:
  NL[0]=G*(d>1)
  try:Q=sr(b,w,k,s,q,y,c,d,-100001,100001,0)
  except Ab:break
  f=T.get(z)
  if f:X=f[3]
  if Q>=100000-128:break
  d+=1
 return X
U=os.environ['MAKEFUN_ENV_URL'];O=U.split('/')[2]
def hc():
 return http.client.HTTPConnection(O,timeout=9)
C=hc()
def ps(a,b):
 global C
 for _ in range(2):
  try:
   C.request('POST',a,json.dumps(b),{'Content-Type':'application/json'});r=C.getresponse();x=r.read();return json.loads(x)
  except Exception:C=hc()
 raise Exception(a)
def pp(v):
 a,s,q=v.split();b=w=k=0
 for j,ch in enumerate(a):
  b|=(ch in 'bB')<<j;w|=(ch in 'wW')<<j;k|=ch.isupper()<<j
 return b,w,k,0 if s=='b' else 1,int(q)
def mk(c):
 z=[(int(c[j+1])-1)*4+(ord(c[j])-97)//2 for j in range(0,len(c),2)];v=0
 for a,b in zip(z,z[1:]):
  for d in range(4):
   if J[a*4+d]==b:v|=1<<S[a*4+d]
 return z[0],z[-1],v
while True:
 G=ps('/game',{})
 if G['status']=='done':break
 T.clear()
 for r in P:r[0]=r[1]=0
 while G['status']=='your_move':
  b,w,k,s,q=pp(G['position']);n=(b|w).bit_count();l=G.get('opponent_rating') or 0;g=(3000,8000,16000,24000)[(l>=700)+(l>=1100)+(l>=1400)]
  if n<=12:g=g*3//2
  m=th(b,w,k,s,q,G.get('plies',0),G.get('max_plies',400),g);z=(m&31,m>>5&31,m>>11)
  L=G['legal_moves'];mv=next((c for c in L if mk(c)==z),0) or next((c for c in L if mk(c)[:2]==z[:2]),L[0])
  G=ps('/move',{'game':G['game'],'move':mv})
