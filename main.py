# L=20000 nodes: fixed deterministic search budget
import json as j,os,sys,urllib.request as u,urllib.error as e
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("x")
L=20000
I=10**9
R=[i//4 for i in range(32)]
F=[i%4*2+i//4%2 for i in range(32)]
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for i in range(32):
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r,f=R[i]+a,F[i]+b
  if 0<=r<8 and 0<=f<8:S[i][d]=r*4+f//2
  r,f=R[i]+2*a,F[i]+2*b
  if 0<=r<8 and 0<=f<8:J[i][d]=r*4+f//2
D=[(),(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
def A(n):return (ord(n[1])-49)*4+(ord(n[0])-97)//2
def B(p):return [".bBwW".index(c) for c in p.split()[0]]
def C(b,p):
 n=b[p[0]]
 for a,c in zip(p,p[1:]):
  if abs(R[c]-R[a])==2:b[(R[a]+R[c])//2*4+(F[a]+F[c])//2//2]=0
  b[a]=0;b[c]=n
 if n%2:
  if n<3 and p[-1]>27:b[p[-1]]=2
  elif n>2 and p[-1]<4:b[p[-1]]=4
def K(b,t,s,p,o):
 n=b[s];f=0
 for d in D[n]:
  m,l=S[s][d],J[s][d]
  if m<0 or l<0 or b[l]:continue
  v=b[m]
  if not v or (v<3)==(t==0):continue
  b[m]=0;b[s]=0;b[l]=n
  if n%2 and ((t==0 and l>27) or (t and l<4)):o.append(p+(l,));f=1
  elif K(b,t,l,p+(l,),o):f=1
  else:o.append(p+(l,));f=1
  b[m]=v;b[s]=n;b[l]=0
 return f
def H(b,t):
 for s in range(32):
  n=b[s]
  if n and (n<3)==(t==0):
   for d in D[n]:
    l=S[s][d]
    if l>=0 and not b[l]:return 1
 return 0
def M(b,t):
 o=[]
 for s in range(32):
  n=b[s]
  if n and (n<3)==(t==0):K(b,t,s,(s,),o)
 if o:return o
 for s in range(32):
  n=b[s]
  if n and (n<3)==(t==0):
   for d in D[n]:
    l=S[s][d]
    if l>=0 and not b[l]:o.append((s,l))
 return o
def V(b):
 s=0
 for i,n in enumerate(b):
  if not n:continue
  v=100 if n%2 else 200
  c=3-abs(2*F[i]-7)//2
  if n%2:
   r=R[i] if n<3 else 7-R[i];v+=r*r+c*2
   if (n<3 and i<4) or (n>2 and i>27):v+=6
  else:v+=(c+3-abs(2*R[i]-7)//2)*3
  s+=v if n<3 else -v
 return s
N=[0];T={};W=[() for _ in range(64)];Y=[0]*1024;G=[0]
class X(Exception):pass
def Q(b,t,a,z,y):
 N[0]+=1
 if N[0]>L:raise X
 o=[]
 for s in range(32):
  n=b[s]
  if n and (n<3)==(t==0):K(b,t,s,(s,),o)
 if not o:
  if not H(b,t):return -99999+y
  return V(b)*(1 if t==0 else -1)+5
 for m in o:
  c=b[:];C(c,m);v=-Q(c,1-t,-z,-a,y+1)
  if v>=z:return z
  if v>a:a=v
 return a
def P(b,t,d,a,z,y):
 N[0]+=1
 if N[0]>L:raise X
 if d<=0:return Q(b,t,a,z,y)
 k=(bytes(b),t,d);g=T.get(k);r=None
 if g:
  v,f,r=g
  if f==0:return v
  if f==1 and v>=z:return v
  if f==2 and v<=a:return v
 o=M(b,t)
 if not o:return -99999+y
 l=W[y] if y<64 else ()
 o.sort(key=lambda m:(m!=r,m not in l,-len(m),-Y[m[0]*32+m[-1]],0 if (t==0 and m[-1]>27) or (t and m[-1]<4) else 1))
 w=a;B=-I;r=None
 for m in o:
  c=b[:];C(c,m);v=-P(c,1-t,d-1,-z,-a,y+1)
  if v>B:B=v;r=m
  if v>a:a=v
  if a>=z:
   if len(m)==2 and y<64:
    if m not in W[y]:W[y]=(m,)+W[y][:1]
    Y[m[0]*32+m[-1]]+=d*d
   break
 T[k]=(B,0 if w<B<z else 1 if B>=z else 2,r)
 return B
def O(p,g,n):
 if g!=G[0]:G[0]=g;T.clear()
 b=B(p);t=0 if p.split()[1]=="b" else 1
 if len(n)==1:return n[0]
 m=[]
 for s in n:m.append((tuple(A(s[i:i+2]) for i in range(0,len(s),2)),s))
 m.sort(key=lambda x:-len(x[0]))
 N[0]=0
 for i in range(64):W[i]=()
 for i in range(1024):Y[i]=0
 q=m[0][1];d=1
 while d<=20:
  try:
   a=-I;h=q
   for x,s in m:
    c=b[:];C(c,x);v=-P(c,1-t,d-1,-I,-a,1)
    if v>a:a=v;h=s
   q=h;d+=1
  except X:break
 return q
def Z(p,y):
 r=u.Request(E+p,data=j.dumps(y).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r) as s:return j.load(s)
while True:
 g=Z("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:g=Z("/move",{"game":g["game"],"move":O(g["position"],g["game"],g["legal_moves"])})
  except e.HTTPError:g=Z("/move",{"game":g["game"],"move":g["legal_moves"][0]})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
