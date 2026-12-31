"""sk_direct.py: second, independent encoding of (S_k): every k-subset is forbidden to be a red T_k directly (no auxiliary variables), own variable order.
All colours forced by hypotheses are substituted first."""
import sys,itertools,time
from pysat.solvers import Glucose4,Cadical153
def run(k,case,W=None):
    l=k-2;U=l-1;W=W or l+4;n=U+W;x={};c=0;fix={}
    for a in range(n):
        for b in range(a+1,n):
            c+=1;x[a,b]=c
            if b<U:
                if b==a+1:fix[a,b]=1
                if b==a+(2 if case==1 else 3):fix[a,b]=0
    s=Glucose4();N=0
    for (a,b),v in fix.items():s.add_clause([x[a,b] if v else -x[a,b]])
    for a,b,d in itertools.combinations(range(n),3):s.add_clause([x[a,b],x[b,d],x[a,d]])
    if case==2:
        for a in range(U-2):
            for b in range(a+2,U-2):s.add_clause([-x[a,a+2],-x[b,b+2]])
    for S in itertools.combinations(range(n),k):
        E=[(S[i],S[i+1]) for i in range(1,k-2)]+[(S[0],S[-2]),(S[0],S[-1]),(S[1],S[-1])]
        if any(fix.get(e)==0 for e in E):continue
        s.add_clause([-x[e] for e in E if e not in fix]);N+=1
    return n,N,s.solve()
for a in sys.argv[1:]:
    k,case=map(int,a.split(':'));t=time.time();n,N,r=run(k,case);print('direct S',k,'C%d'%case,'n',n,'T_k clauses',N,'SAT' if r else 'UNSAT',f'{time.time()-t:.1f}s',flush=True)
