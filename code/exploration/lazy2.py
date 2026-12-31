"""Fixed number NF of late vertices, with rigid flags + axiom A7; vertex-cover constraints lazily. Exploration only (NF bounded)."""
import sys,itertools,time
from multiprocessing import Pool
from pysat.solvers import Cadical153
from skolem import Model,mincover
def solve(pat,NF,K,RC=8,tl=60,rig=True,K2=None):
    M=Model(pat,RC);K=[M.idx[k] for k in K if k in M.idx]
    for i in range(NF): M.name('f')
    N=M.nE+NF
    for g,h in itertools.combinations(range(M.nE,N),2): M.add([M.lt[g,h]])
    if not rig:
        for x in M.rigid:M.add([-x])
    q={}
    for c in K:
        for a,b in itertools.combinations([v for v in range(N) if v!=c],2):
            z=q[c,a,b]=M.v();M.add([-z,-M.r[a,b]]);M.add([-z,M.rest[c,a]]);M.add([-z,M.rest[c,b]])
    s=Cadical153(bootstrap_with=M.cl);t=time.time();it=0
    while s.solve():
        md=s.get_model();val=lambda l:md[abs(l)-1]>0 if l>0 else md[-l-1]<0;new=False;it+=1
        for c in K:
            R=[v for v in range(N) if v!=c and val(M.rest[c,v])];b=RC-1 if val(M.rigid[c]) else 5
            S=mincover([(x,y) for x,y in itertools.combinations(R,2) if not val(M.r[x,y])],b,lambda v:0)
            if S is not None:
                new=True;s.add_clause(([] if len(S)<=5 else [-M.rigid[c]])+[q[c,a,b] for a,b in itertools.combinations([v for v in range(N) if v!=c and v not in S],2)])
        if not new:return 'SAT',it,(M,md)
        if time.time()-t>tl:return 'TO',it,None
    return 'UNSAT',it,None
def job(a):
    p,NF,top,rig,tl=a;t=time.time();r=solve(p,NF,[(x,i) for i in range(1,top+1) for x in 'cd'],rig=rig,tl=tl);
    rg=[r[2][0].nm(i) for i in range(r[2][0].nE) if r[2][1][r[2][0].rigid[i]-1]>0] if r[2] else ''
    return p,r[0],rg,round(time.time()-t,1)
if __name__=='__main__':
    m,NF,top,rig,tl=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
    d={}
    with Pool(3) as P:
        for r in P.imap_unordered(job,[(''.join(p),NF,top,rig,tl) for p in itertools.product('12',repeat=m)]):d.setdefault(r[1],[]).append((r[0],r[2]) if r[2] else r[0])
    for k,v in d.items():print('m',m,'NF',NF,'K<=',top,'rigid allowed',rig,k,len(v),sorted(v,key=str)[:12],flush=True)
