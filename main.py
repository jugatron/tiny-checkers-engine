import json,os,sys,urllib.request as r
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("!")
def P(p,b):
 q=r.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with r.urlopen(q) as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
N=[];A=[0]*32;K=[0]*32;V=[[0]*32 for _ in range(5)]
for i in range(32):
 a=i//4;f=(i%4)*2+(a&1)
 A[i]=[0,0,2,4,7,11,16,0][a]+(3 if 2<=a<=5 and 2<=f<=5 else 0)-(1 if f in(0,7) else 0)+(8 if a==0 and f in(2,6) else 4 if a==0 and f==4 else 0)
 K[i]=3*(min(f,7-f)+min(a,7-a))-6
 V[1][i]=100+A[i];V[2][i]=130+K[i];V[3][i]=-(100+A[31-i]);V[4][i]=-(130+K[31-i])
 N.append([((a+d)*4+(f+e)//2 if 0<=a+d<8 and 0<=f+e<8 else -1,(a+2*d)*4+(f+2*e)//2 if 0<=a+2*d<8 and 0<=f+2*e<8 else -1) for d,e in((1,-1),(1,1),(-1,-1),(-1,1))])
BS=(0,1,1,-1,-1)
K1=[0]*64;K2=[0]*64
def I(s):return (int(s[1])-1)*4+((ord(s[0])-97)//2)
def J(a,c):
 for d in range(4):
  if N[a][d][1]==c:return N[a][d][0]
 return -1
def C(b,i,s,p,o):
 q=b[i];f=0
 for d in(range(4) if q in(2,4) else(0,1) if s>0 else(2,3)):
  t,j=N[i][d]
  if j>=0 and b[t] and BS[b[t]]==-s and b[j]==0:
   f=1;w=b[t];b[t]=0;b[i]=0;b[j]=q;p.append(j)
   if q in(1,3) and(j>=28 if s>0 else j<4):o.append(tuple(p))
   else:C(b,j,s,p,o)
   p.pop();b[t]=w;b[i]=q;b[j]=0
 if not f and len(p)>1:o.append(tuple(p))
def G(b,s):
 o=[];st=[];cap=0
 for i,q in enumerate(b):
  if BS[q]==s:
   D=range(4) if q in(2,4) else(0,1) if s>0 else(2,3)
   c=0
   for d in D:
    t,j=N[i][d]
    if j>=0 and b[t] and BS[b[t]]==-s and b[j]==0:c=1;break
   if c:C(b,i,s,[i],o);cap=1
   elif not cap:
    for d in D:
     t=N[i][d][0]
     if t>=0 and b[t]==0:st.append((i,t))
 return (o,1) if cap else(st,0)
def E(b,s):
 v=0;n=0;m=0
 for i,q in enumerate(b):
  v+=V[q][i];n+=q!=0;m+= (100 if q in(1,3) else 130 if q else 0)*(1 if q<3 else-1)
 return (v+m*(24-n)//96)*s
def Y(b,m):
 o=b[m[0]];b[m[0]]=0;t=[]
 for a,c in zip(m,m[1:]):
  if abs(a//4-c//4)==2:
   j=J(a,c);t.append((j,b[j]));b[j]=0
 if o in(1,3) and(m[-1]>=28 or m[-1]<4):b[m[-1]]=2 if o==1 else 4
 else:b[m[-1]]=o
 return o,t
def W(b,m,o,t):
 b[m[-1]]=0
 for j,v in t:b[j]=v
 b[m[0]]=o
class X(Exception):pass
BUDGET=13000
nodes=0
TT={}
def S(b,s,d,a,be,p):
 global nodes;nodes+=1
 if nodes>BUDGET:raise X
 k=(bytes(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms,cp=G(b,s)
 if not ms:return -99990+p
 if d<=0 and not cp:return E(b,s)
 ms.sort(key=len,reverse=True)
 for kl in(K2[p],K1[p]):
  if kl in ms:ms.remove(kl);ms.insert(0,kl)
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 w=-10**9;bm=ms[0];al=a
 for z,m in enumerate(ms):
  o,t=Y(b,m)
  if z==0:v=-S(b,-s,d-1,-be,-al,p+1)
  else:
   v=-S(b,-s,d-1,-al-1,-al,p+1)
   if al<v<be:v=-S(b,-s,d-1,-be,-al,p+1)
  W(b,m,o,t)
  if v>w:w=v;bm=m
  if v>al:al=v
  if al>=be:
   if not cp and K1[p]!=m:K2[p]=K1[p];K1[p]=m
   break
 fl=2 if w<=a else 1 if w>=be else 0
 if len(TT)<300000:TT[k]=(d,w,fl,bm)
 return w
def R(b,s,legal):
 ms=[]
 for m in legal:
  ms.append(tuple(I(m[i:i+2]) for i in range(0,len(m),2)))
 if len(ms)==1:return ms[0]
 global nodes,BUDGET
 n=sum(1 for q in b if q)
 BUDGET=6000 if n>=20 else 8000 if n>=12 else 12000
 best=ms[0]
 for d in range(1,13):
  nodes=0
  try:
   sc=[];a=-10**9
   for mv in ms:
    o,t=Y(b,mv)
    v=-S(b,-s,d-1,-10**9,-a,1)
    W(b,mv,o,t)
    sc.append((v,mv))
    if v>a:a=v
   sc.sort(key=lambda x:-x[0])
   ms=[m for _,m in sc];best=ms[0]
  except X:break
 return best
def nm(i):
 a=i//4;return "abcdefgh"[(i%4)*2+(a&1)]+str(a+1)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split();b=[0]*32
  for i,ch in enumerate(z[0]):b[i]="bBwW".find(ch)+1
  s=1 if z[1]=="b" else-1
  mv=R(b,s,g["legal_moves"])
  g=P("/move",{"game":g["game"],"move":"".join(nm(x) for x in mv)})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
