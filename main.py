import os,json,urllib.request as H
U=os.environ['MAKEFUN_ENV_URL']
def P(p,d):
 q=H.Request(U+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
 return json.load(H.urlopen(q))
A=[(1,-1),(1,1),(-1,-1),(-1,1)]
S=[[] for _ in range(32)]
J=[[] for _ in range(32)]
for i in range(32):
 r=i>>2;f=2*(i&3)+(r&1)
 for d,(dr,df) in enumerate(A):
  r2=r+dr;f2=f+df
  if 0<=r2<8 and 0<=f2<8:
   j=r2*4+(f2-(r2&1))//2;S[i].append((j,d))
   r3=r+2*dr;f3=f+2*df
   if 0<=r3<8 and 0<=f3<8:J[i].append((j,r3*4+(f3-(r3&1))//2,d))
PM=[(i>>2)*5+(4 if i<4 else 0) for i in range(32)]
PK=[10-abs(4*(i&3)+2*(i>>2&1)-7)-abs(2*(i>>2)-7) for i in range(32)]
def E(B,t):
 s=0
 for x,v,W,g in((B[0],100,PM,1),(B[1],300,PK,1),(B[2],100,PM,-1),(B[3],300,PK,-1)):
  while x:
   y=x&-x;i=y.bit_length()-1;x^=y;s+=g*(v+W[i if g>0 else 31-i])
 return s if t==0 else -s
def F(B,t,s,k,oc,p,O):
 f=0
 for m,j,d in J[s]:
  if k or (d<2)==(t==0):
   if (B[2-2*t]>>m&1 or B[3-2*t]>>m&1) and not oc>>j&1:
    f=1;N=list(B);o=2*t
    N[2-2*t]&=~(1<<m);N[3-2*t]&=~(1<<m)
    if k:N[o+1]^=(1<<s)|(1<<j)
    elif (j>>2)==(7 if t==0 else 0):
     N[o]&=~(1<<s);N[o+1]|=1<<j;O.append((p+[j],tuple(N),len(p)));continue
    else:N[o]^=(1<<s)|(1<<j)
    F(N,t,j,k,oc&~(1<<s)&~(1<<m)|(1<<j),p+[j],O)
 if not f and len(p)>1:O.append((p,tuple(B),len(p)-1))
def G(B,t):
 oc=B[0]|B[1]|B[2]|B[3];O=[]
 me=B[2*t]|B[2*t+1];km=B[2*t+1];m=me
 while m:
  y=m&-m;s=y.bit_length()-1;m^=y
  F(B,t,s,km>>s&1,oc,[s],O)
 if O:O.sort(key=lambda z:-z[2]);return O
 m=me
 while m:
  y=m&-m;s=y.bit_length()-1;m^=y
  k=km>>s&1
  for j,d in S[s]:
   if (k or (d<2)==(t==0)) and not oc>>j&1:
    N=list(B);o=2*t
    if k:N[o+1]^=(1<<s)|(1<<j)
    elif (j>>2)==(7 if t==0 else 0):N[o]&=~(1<<s);N[o+1]|=1<<j
    else:N[o]^=(1<<s)|(1<<j)
    O.append(([s,j],tuple(N),0))
 return O
T={};C=[0];BD=20000
class X(Exception):pass
def V(B,t,d,al,be,nc,pl):
 C[0]+=1
 if C[0]>BD:raise X
 if nc>=40:return 0
 k=B+(t,);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 M=G(B,t)
 if not M:return -99990+pl
 if d<=0:return Q(B,t,al,be,nc,pl,0,M)
 v=-10**9;bp=None;fl=2
 if e:
  for i,m in enumerate(M):
   if m[0]==e[3]:M.insert(0,M.pop(i));break
 for p,N2,n in M:
  v2=-V(N2,1-t,d-1,-be,-al,0 if n else nc+1,pl+1)
  if v2>v:v=v2;bp=p
  if v>=be:fl=1;break
  if v>al:al=v;fl=0
 T[k]=(d,v,fl,bp)
 return v
def Q(B,t,al,be,nc,pl,q,M):
 C[0]+=1
 if C[0]>BD:raise X
 if nc>=40:return 0
 if q>32:return E(B,t)
 if not M:return -99990+pl
 V=[m for m in M if m[2]]
 if not V:return E(B,t)
 v=-10**9
 for p,N2,n in V:
  v=max(v,-Q(N2,1-t,-be,-al,0,pl+1,q+1,G(N2,1-t)))
  if v>=be:break
  al=max(al,v)
 return v
def R(B,t,nc):
 global T
 M=G(B,t)
 if len(M)==1:return M[0][0]
 T={};C[0]=0;best=M[0][0]
 for d in range(1,14):
  try:
   v=-10**9;al=-10**9;db=best;W=[]
   for z in M:
    p,N2,n=z
    v2=-V(N2,1-t,d-1,-10**9,-al,0 if n else nc+1,1)
    W.append((v2,z))
    if v2>v:v=v2;db=p
    if v>al:al=v
   best=db;W.sort(key=lambda z:-z[0]);M=[z for _,z in W]
  except X:break
 return best
def NM(i):return chr(97+2*(i&3)+(i>>2&1))+str((i>>2)+1)
def PS(z):
 p,s,n=z.split();B=[0,0,0,0]
 for i,ch in enumerate(p):
  if ch!='.':B['bBwW'.index(ch)]|=1<<i
 return tuple(B),0 if s=='b' else 1,int(n)
def main():
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   B,t,nc=PS(g['position'])
   m=''.join(NM(i) for i in R(B,t,nc))
   if m not in g['legal_moves']:m=g['legal_moves'][0]
   for x in [m]+[y for y in g['legal_moves'] if y!=m]:
    try:g=P('/move',{'game':g['game'],'move':x});break
    except Exception:pass
   else:return
if __name__=='__main__':main()
