"""(1) Removal lemma: red increasing path p1..p37, no blue triangle => for D=3,4,5 exactly D inner vertices can be skipped.
SAT: assume impossible for D; expect UNSAT. L[v][s]=path p1..pv skipping s vertices.
(2) Lemma B test on the construction for k=37..46: no x<s<t<y with xt,xy,sy red and red path s->t on >=k+1 vertices."""
from pysat.solvers import Cadical153
import itertools,lb
def removal(N,D):
    c=0;x={}
    for a in range(N):
        for b in range(a+1,N): c+=1;x[a,b]=c
    s=Cadical153()
    for a in range(N-1): s.add_clause([x[a,a+1]])
    for t in itertools.combinations(range(N),3): s.add_clause([x[t[0],t[1]],x[t[1],t[2]],x[t[0],t[2]]])
    L={}
    for v in range(N):
        for r in range(D+1): c+=1;L[v,r]=c
    s.add_clause([L[0,0]])
    for v in range(N):
        for w in range(v+1,N):
            g=w-v-1
            for r in range(D+1-g): s.add_clause([-L[v,r],-x[v,w],L[w,r+g]])
    s.add_clause([-L[N-1,D]]);return s.solve()
for D in (3,4,5):
    print('D',D,'smallest N with removal forced:',next(N for N in range(D+2,38) if not removal(N,D)),'N=37 counterexample exists:',removal(37,D))
for k in range(37,47):
    V,B=lb.construct(k);n=len(V);R=[[not B[a][b] for b in range(n)] for a in range(n)];bad=0;hi=0
    for s in range(1,n):
        h=[0]*n;h[s]=1
        for v in range(s+1,n): h[v]=max([h[u]+1 for u in range(s,v) if h[u] and R[u][v]],default=0)
        for t in range(s+1,n):
            if h[t]>=k+1:
                hi+=1
                bad+=any(R[s][y] and R[x][y] and R[x][t] for y in range(t+1,n) for x in range(s))
    if k in(37,46) or bad:print('k',k,'high (s,t) pairs',hi,'violations',bad)
