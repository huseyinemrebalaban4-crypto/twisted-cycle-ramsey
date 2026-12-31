"""treeK.py: for each structure of a pattern look for a base set K with an UNSAT, complete end problem.
T(c) = 6 + #(single levels j, lev(c)<j<=m) if c is alone on its level or red to the whole next level (then h_c = level - lev(c)+1); else 6."""
import sys,itertools,time
from multiprocessing import Pool
from tree import verts,structures,fix,label
from endT import solveT
def Tof(pat,R,c):
    i=int(c[1:]);m=len(pat);t=6
    nxt=[v for v in verts(pat) if int(v[1:])==i+1]
    if pat[i-1]=='1' or (nxt and all((c,v) in R for v in nxt)): t+=sum(pat[j-1]=='1' for j in range(i+1,m+1))
    return t
def info(pat,R,K):
    T={c:Tof(pat,R,c) for c in K};I={c:sum(b==c for a,b in R) for c in K};return T,sum(2*max(0,T[c]-I[c]) for c in K)
def work(a):
    pat,R,maxNF,tl,tot,smax=a;V=verts(pat);t0=time.time();un=[];tried=0
    Ks=sorted(((info(pat,R,K)[1],K) for s in range(1,smax+1) for K in itertools.combinations(V,s)),key=lambda x:(x[0],len(x[1])))
    Ks=[x for x in Ks if x[0]<=maxNF]
    # larger K first inside budget would be stronger; go by NF but skip K when SAT for a superset already
    sat=[]
    for NF,K in sorted(Ks,key=lambda x:(-len(x[1]),x[0])) if False else Ks:
        if time.time()-t0>tot:break
        if any(set(K)<=s for s in sat):continue
        r,e,t=solveT(pat,NF,info(pat,R,K)[0],tl,fix(pat,R));tried+=1
        if r=='UNSAT':return pat,label(pat,R),'UNSAT',K,NF,round(t,1),round(time.time()-t0,1),un
        if r=='SAT':sat.append(set(K))
        else:un.append((K,NF))
    return pat,label(pat,R),'OPEN',tried,len(Ks),0,round(time.time()-t0,1),un[:6]
if __name__=='__main__':
    maxNF,tl,tot,smax,np=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);J=[]
    for p in sys.argv[6:]:J+=[(p,R,maxNF,tl,tot,smax) for R in structures(p)]
    n=o=0
    with Pool(np) as P:
        for r in P.imap_unordered(work,J):
            n+=1;o+=r[2]=='OPEN';print(*r,flush=True)
    print('total',n,'open',o)
