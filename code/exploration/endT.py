"""endT.py: like endcert.py, but base c only has to satisfy tau(blue[rest_c]) >= T[c] (T<=6 is a WEAKER demand, so UNSAT is a stronger statement).
Completeness: a tau-critical graph with cover number t has <=2t vertices, so NF = sum_c 2(T[c]-i(c)) late vertices suffice, i(c)=min |I(c)| (0 on level 1, else >=1)."""
import sys,itertools,time
from pysat.solvers import Cadical153
from skolem import mincover
from endcert import Enc,show
def cover(e,c,S):
    S=set(S);return [e.q[c,a,b] for a,b in itertools.combinations([x for x in range(e.N) if x!=c and x not in S],2)]
def need(T): return sum(2*(t-(0 if c[1:]=='1' else 1)) for c,t in T.items())
def solveT(pat,NF,T,tl=60,extra=None):
    e=Enc(pat,NF,list(T));TT={e.idx[c]:t for c,t in T.items()}
    if extra: extra(e)
    sol=Cadical153(bootstrap_with=e.cl);t=time.time();e.covers=[]
    while True:
        if not sol.solve():return 'UNSAT',e,time.time()-t
        md=sol.get_model();val=lambda l:md[l-1]>0 if l>0 else md[-l-1]<0;new=False
        for c in e.K:
            I=[a for a in range(e.nE) if e.lv[a]<e.lv[c] and val(e.r[a,c])];b=TT[c]-1-len(I)
            if b<0:continue
            R=[x for x in range(e.N) if x!=c and x not in I and val(e.rest[c,x])]
            S=mincover([(x,y) for x,y in itertools.combinations(R,2) if not val(e.r[x,y])],b,lambda x:0)
            if S is None:continue
            new=True;S=list(S)+I
            # pad to full budget (stronger clause)
            for x in sorted(R,key=lambda x:-sum(not val(e.r[x,y]) for y in R if y!=x)):
                if len(S)>=TT[c]-1:break
                if x not in S:S.append(x)
            sol.add_clause(cover(e,c,S));e.covers.append((c,tuple(sorted(S))))
        if not new:e.model=set(l for l in md if l>0);return 'SAT',e,time.time()-t
        if time.time()-t>tl:return 'TO',e,time.time()-t
def job(a):
    pat,T,tl,NF=a;NF=NF or need(T);r,e,t=solveT(pat,NF,T,tl);return pat,T,NF,r,len(e.covers),round(t,1)
if __name__=='__main__':
    from multiprocessing import Pool
    tl=float(sys.argv[1]);J=[]
    for s in sys.argv[2:]:
        p=s.split(':');J.append((p[0],{x[:2]:int(x[3:]) for x in p[1].split(',')},tl,int(p[2]) if len(p)>2 else 0))
    with Pool(3) as P:
        for r in P.imap(job,J):print(*r,flush=True)
