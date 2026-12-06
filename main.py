import os,json,time,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL","")
I=10**9
DD=((9,1),(7,-1),(-7,1),(-9,-1))
def SQ(i):
 return chr(97+i%8)+str(i//8+1)
def caps(b,i):
 p=b[i];r=[];x=i%8;cr=7 if p>0 else 0
 for d,dx in (DD if abs(p)==2 else (DD[:2] if p>0 else DD[2:])):
  j=i+d;k=i+2*d
  if 0<=k<64 and -1<x+2*dx<8 and b[j]*p<0 and not b[k]:
   n=b[:];n[i]=0;n[j]=0
   if abs(p)==1 and k//8==cr:
    n[k]=2*p;r.append((n,(k,)));continue
   n[k]=p;s=caps(n,k)
   if s:r.extend((m,(k,)+t) for m,t in s)
   else:r.append((n,(k,)))
 return r
def gen(b,s):
 C=[];Q=[]
 for i in range(64):
  p=b[i]
  if p*s>0:
   C.extend((n,(i,)+t) for n,t in caps(b,i))
   for d,dx in (DD if abs(p)==2 else (DD[:2] if p>0 else DD[2:])):
    j=i+d
    if 0<=j<64 and -1<i%8+dx<8 and not b[j]:
     n=b[:];n[i]=0;n[j]=2*p if abs(p)==1 and j//8==(7 if p>0 else 0) else p
     Q.append((n,(i,j)))
 return (C,1) if C else (Q,0)
def ev(b,s):
 t=0
 for i in range(64):
  p=b[i]
  if p:
   y=i//8;x=i%8;c=10 if 1<x<6 and 1<y<6 else 0
   if abs(p)==2:v=180+2*c
   else:
    a=y if p>0 else 7-y
    v=100+6*a+a*a+c-(4 if x%7==0 else 0)+(5 if y==(0 if p>0 else 7) else 0)
   t+=v if p*s>0 else -v
 return t
class X(Exception):pass
ND=[0];LIM=6000;TT={}
def qs(b,s,a,be):
 ND[0]+=1
 if ND[0]>LIM:raise X
 m,ic=gen(b,s)
 if not m:return -10000
 if not ic:return ev(b,s)
 v=-I
 for n,t in m:
  v=max(v,-qs(n,-s,-be,-a));a=max(a,v)
  if a>=be:break
 return v
def sr(b,s,d,a,be):
 ND[0]+=1
 if ND[0]>LIM:raise X
 m,ic=gen(b,s)
 if not m:return -10000
 if not d:return qs(b,s,a,be)
 tm=None
 if d>2:
  k=(tuple(b),s);h=TT.get(k)
  if h:
   if h[0]>=d:
    if h[2]==0:return h[1]
    if h[2]==1:a=max(a,h[1])
    else:be=min(be,h[1])
    if a>=be:return h[1]
   tm=h[3]
 a0,be0,v,bt=a,be,-I,None
 for n,t in sorted(m,key=lambda z:(z[1]!=tm,-len(z[1]))):
  sc=-sr(n,-s,d-1,-be,-a)
  if sc>v:v,bt=sc,t
  a=max(a,v)
  if a>=be:break
 if d>2:
  if len(TT)>50000:TT.clear()
  TT[k]=(d,v,0 if a0<v<be0 else 2 if v<=a0 else 1,bt)
 return v
def best(b,s):
 m,ic=gen(b,s)
 if len(m)==1:return m[0][1]
 bm=m[0][1]
 for d in range(1,20):
  ND[0]=0;a=-I;cv=-I;cm=None
  try:
   for n,t in m:
    v=-sr(n,-s,d-1,-I,-a)
    if v>cv:cv,cm=v,t
    if cv>a:a=cv
  except X:break
  if cm:bm=cm;m.sort(key=lambda z:z[1]!=cm)
  else:break
 return bm
def post(p,d):
 q=U.Request(E+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
 return json.loads(U.urlopen(q,timeout=25).read())
CM={'.':0,'b':1,'B':2,'w':-1,'W':-2}
DS=[r*8+f for r in range(8)for f in range(r%2,8,2)]
def parse(st):
 lg=st.get("legal_moves")or[]
 p=st.get("position")
 if not isinstance(p,str):return None,None,lg
 f=p.split()
 if len(f)<2 or len(f[0])!=32:return None,None,lg
 b=[0]*64
 for i,c in zip(DS,f[0]):b[i]=CM.get(c,0)
 return b,1 if f[1]=="b" else -1,lg
def main():
 while 1:
  try:st=post("/game",{})
  except Exception:time.sleep(1);continue
  if not isinstance(st,dict):continue
  if st.get("status")=="done"or st.get("done"):return
  if st.get("status")=="over":continue
  gid=st.get("game",0)
  b,s,lg=parse(st)
  if b is None:
   if lg:post("/move",{"game":gid,"move":lg[0]})
   continue
  mv="".join(SQ(i)for i in best(b,s))
  if lg and mv not in lg:
   alt=["".join(SQ(i)for i in t)for n,t in gen(b,s)[0]]
   mv=next((x for x in alt if x in lg),lg[0])
  post("/move",{"game":gid,"move":mv})
if __name__=="__main__":main()
