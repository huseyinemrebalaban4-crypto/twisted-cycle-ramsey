"""claims.py: SAT test of the two 'nothing in between' claims in the proof of (E), for path length parameters l=6..12, every admissible a.
Vertices q_1..q_N (path) plus v strictly between q_a,q_(a+1). Forbidden: blue K3; red path q_1->q_N of size exactly l; a longer red path q_a -> v -> q_(a+1).
Case 1: N=l+1, a=3..l-2.  Case 2: N=l+2, a=4..l-2.  Expect UNSAT; just outside the range SAT is allowed (printed)."""
import itertools
from pysat.solvers import Cadical153
def test(l,N,a):
    n=N+1;pos=[i for i in range(1,a+1)]+['v']+[i for i in range(a+1,N+1)];c=0;x={}
    for i in range(n):
        for j in range(i+1,n):c+=1;x[i,j]=c
    s=Cadical153();ix={p:i for i,p in enumerate(pos)}
    for t in itertools.combinations(range(n),3):s.add_clause([x[t[0],t[1]],x[t[1],t[2]],x[t[0],t[2]]])
    for i in range(1,N):s.add_clause([x[ix[i],ix[i+1]]])
    s.add_clause([-x[ix[a],ix['v']],-x[ix['v'],ix[a+1]]])
    P={(0,1):None}
    for sz in range(1,l+1):
        for v in range(n):
            c+=1;P[v,sz]=c
    s.add_clause([P[0,1]])
    for sz in range(1,l):
        for u in range(n):
            for w in range(u+1,n):s.add_clause([-P[u,sz],-x[u,w],P[w,sz+1]])
    s.add_clause([-P[n-1,l]]);return s.solve()
for l in range(6,13):
    r1={a:test(l,l+1,a) for a in range(1,l+1)};r2={a:test(l,l+2,a) for a in range(1,l+2)}
    ok1=all(not r1[a] for a in range(3,l-1));ok2=all(not r2[a] for a in range(4,l-1))
    print('l',l,'claim1',ok1,'claim2',ok2,'| SAT a, case1',[a for a in r1 if r1[a]],'case2',[a for a in r2 if r2[a]],flush=True)
