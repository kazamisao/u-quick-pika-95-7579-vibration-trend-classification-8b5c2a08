import json,math,os
from bisect import bisect_left,bisect_right
from statistics import median as M
I="insufficient_data";N="no_change"
def Q(a,f):
 a=sorted(a);i=f*(len(a)-1);j=int(i);return a[j]if j>=len(a)-1 else a[j]*(j+1-i)+a[j+1]*(i-j)
def F(t,v,g):
 n=len(t);s0=float(n);s1=s2=a0=a1=0.
 for x,y in zip(g,v):s1+=x;s2+=x*x;a0+=y;a1+=x*y
 d=s0*s2-s1*s1
 if abs(d)<1e-12:return
 b=(a0*s2-a1*s1)/d;a=(s0*a1-s1*a0)/d;r=sorted((y-b-a*x)**2 for x,y in zip(g,v));k=max(1,int(.9*n));return sum(r[:k]),b,a
def W(x):return min(max(x,0.),1.)
def C(T,V):
 n=len(T);o=sorted(range(n),key=lambda i:T[i]);t=[T[i]for i in o];y=[math.log(V[i])for i in o]
 s=sorted(y);gi=-1;gr=0.
 for i in range(n-1):
  g=s[i+1]-s[i]
  if g>gr:gr,gi=g,i
 H=None;L5=math.log(5)
 if gr>=L5 and gi>=0:
  A,Z=s[:gi+1],s[gi+1:]
  if M(A)<=M(Z)-L5:
   th=(s[gi]+s[gi+1])/2;u=[k for k in range(n)if y[k]<th];v=[k for k in range(n)if y[k]>=th]
   if not(len(v)<15 and len(u)>=15 and t[u[-1]]-t[u[0]]>=14):H=th
 at=[(t[k],y[k])for k in range(n)if H is None or y[k]>=H]
 if len(at)<15 or at[-1][0]-at[0][0]<14:return I,None
 cl=[]
 for k in range(len(at)):
  tk,yk=at[k]
  if 0<k<len(at)-1:
   a,b=at[k-1][1],at[k+1][1]
   if abs(yk-a)>1.8 and abs(yk-b)>1.8 and abs(a-b)<.35:continue
  cl.append((tk,yk))
 bs=max(1,-(-len(cl)//48))
 if len(cl)>=72:bs=max(bs,3)
 bt=[];bv=[];bq=[]
 for i in range(0,len(cl),bs):
  z=cl[i:i+bs];bt.append(M([p[0]for p in z]));bv.append(max(p[1]for p in z));bq.append(Q([p[1]for p in z],.65))
 nb=len(bt);TT=bt[-1]-bt[0]
 if TT<=0:return N,None
 rr=[abs(bv[i]-M([(bv[i-1]if i>0 else bv[i]),bv[i],(bv[i+1]if i<nb-1 else bv[i])]))for i in range(nb)]
 sg=max(.02,1.4826*M(rr));lm=2*sg*sg*math.log(max(nb,3));md=M(bv);r=sorted((v-md)**2 for v in bv);k=max(1,int(.9*nb));B=(sum(r[:k]),"const",None,0.)
 cd=[]
 for i in range(nb):
  p=[x for x in cl if x[0]<bt[i]]
  if len(p)>=6 and p[-1][0]-p[0][0]>=10:cd.append(i)
 if len(cd)>24:cd=[cd[int(j*(len(cd)-1)/23)]for j in range(24)]
 def D(s,k,p,d):
  nonlocal B
  if s<B[0]:B=(s,k,p,d)
 def L(a,b):
  v=[bv[i]for i in range(nb)if a<=bt[i]<b];return M(v)if v else None
 T0=bt[0];Te=bt[-1]
 S=[lambda u:u,lambda u:u*u]
 for K in(2.,8.,32.,128.):S.append(lambda u,K=K:math.log(1+K*u)/math.log(1+K))
 for K in(8.,32.,128.):S.append(lambda u,K=K:math.log(1+K*u*u)/math.log(1+K))
 for i in cd:
  sv=bt[i]
  for sh in S:
   g=[sh(max(x-sv,0.)/TT)for x in bt];f=F(bt,bv,g)
   if f:
    p=L(T0,sv);e=L(Te-.15*TT,Te+1);d=(e-p)if p is not None and e is not None else f[2]*max(g);D(f[0]+3*lm,"rise",(sv,sh),d)
 for i in cd:
  sv=bt[i]
  for j in range(i,nb):
   ev=bt[j];g=[(1. if x>sv else 0.)if ev<=sv else W((x-sv)/(ev-sv))for x in bt];f=F(bt,bv,g)
   if f:
    p=L(T0,sv);q=L(ev,Te+1);d=(q-p)if p is not None and q is not None else f[2]*max(g);D(f[0]+3*lm,"step",(sv,ev),d)
 E=max(1.,TT/48);pk=sorted(range(nb),key=lambda i:-bv[i])[:4]
 for mi in pk:
  for si in range(max(0,mi-6),mi):
   sv=bt[si]
   for ri in range(mi+1,min(nb,mi+7)):
    rv=bt[ri];g=[min(W((x-sv)/E),W((rv-x)/E))for x in bt];f=F(bt,bv,g)
    if f:
     p=L(T0,sv);d=(max(bv[si:ri+1])-p)if p is not None else f[2];D(f[0]+4*lm,"spike",(sv,rv),d)
 sc,kd,par,dl=B;nd=max(.18,3*sg)
 if kd=="const" or abs(dl)<nd:
  ba=M(bv);tc=max(.18,3*sg)
  for kk in range(2,6):
   if len(cl)<kk+1:break
   tl=cl[-kk:];pr=[p for p in at if p[0]<tl[0][0]][-1]
   if min(p[1]for p in tl)<=ba+.15:continue
   if M([p[1]for p in tl])<=ba+tc:continue
   if tl[0][0]-pr[0]>5:continue
   q=0;ve=False
   for p in cl[:-kk]:
    q=q+1 if p[1]>ba+tc else 0
    if q>=2:ve=True;break
   if ve:continue
   mid=(pr[0]+tl[0][0])/2
   if at[-1][0]-mid<7:return I,None
  return N,None
 if kd=="rise":
  sv,sh=par;on=sv
  if dl*(sh(max(Te-sv,0.)/TT)-sh(max(Te-.2*TT-sv,0.)/TT))<.03:kd="step"
 elif kd=="step":
  sv,ev=par;on=sv
  if Te-ev<5:kd="rise"
 else:
  sv,rv=par;on=sv;p=L(T0,sv);q=L(rv,Te+1);pk=max(bv[i]for i in range(nb)if sv<=bt[i]<=rv)
  if p is None or q is None or q-p>.3 or pk-p<nd:return N,None
 pl=[bq[i]for i in range(nb)if bt[i]<on]
 if pl:
  b=Q(pl,.6);th=max(.12,2.5*sg);st=max(at[0][0],on-25);ct=[p[0]for p in cl]
  for ix in range(len(cl)):
   tk,yk=cl[ix]
   if tk<st or yk<=b+th:continue
   nx=[p[1]for p in cl[ix+1:ix+4]]
   if len(nx)>=2 and sum(1 for v in nx if v>b+th)<2:continue
   wn=[p[1]for p in cl[bisect_left(ct,tk+.5):bisect_right(ct,tk+4)]]
   if len(wn)<3:wn=[p[1]for p in cl[ix+1:ix+6]]
   t2=max(th,.7*dl)if kd=="step" else max(th,.4*dl)if kd=="spike" else .2
   if len(wn)>=3 and M(wn)<=b+t2:continue
   on=tk;break
 pr=[p for p in cl if p[0]<on];po=[p for p in cl if p[0]>=on]
 if len(pr)<6 or(pr and pr[-1][0]-pr[0][0]<10):return I,None
 if len(po)<7 or(po and po[-1][0]-po[0][0]<14):return I,None
 at_t=[p[0]for p in at]
 if not any(abs(x-on)<=.5 for x in at_t):
  lo=[x for x in at_t if x<on];hi=[x for x in at_t if x>=on]
  if lo and hi:on=(lo[-1]+hi[0])/2
  elif hi:on=hi[0]
 return{"rise":"sustained_rise","step":"step_stable","spike":"spike_recovery"}[kd],on
def main():
 i=os.environ.get("MAKEFUN_INPUT_DIR","/input");o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
 for n in sorted(f for f in os.listdir(i)if f.endswith(".in")):
  d=json.load(open(os.path.join(i,n),encoding="utf-8"));l,on=C(d["timestamps"],d["values"]);os.makedirs(o,exist_ok=True);open(os.path.join(o,n[:-3]+".out"),"w",encoding="utf-8").write(json.dumps({"label":l,"onset_time":on})+"\n")
if __name__=="__main__":main()
