"""(1) Lemma B by SAT: x<p1<..<pm<y, red path p, x-pm, x-y, p1-y red, no blue triangle, no red T_k. UNSAT expected for m=k+1..k+3.
(2) the counting steps (1),(2) of the theorem on the 3k-3 vertex construction."""
import enc,lb,itertools
from pysat.solvers import Cadical153
for k in range(7,17):
    r=[]
    for m in (k+1,k+2,k+3):
        n=m+2;v,cl,x=enc.build(k,n);s=Cadical153(bootstrap_with=cl)
        for i in range(1,m): s.add_clause([x[i,i+1]])
        for e in((0,m),(0,m+1),(1,m+1)): s.add_clause([x[e]])
        r.append('SAT' if s.solve() else 'UNSAT')
    print('Lemma B k',k,'m=k+1..k+3',r,flush=True)
for k in (13,20,37,60,100):
    V,B=lb.construct(k);n=len(V);D=n-3*(k-1);A={}
    for i in range(12):
        h=[0]*n;h[i]=1
        for v in range(i+1,n): h[v]=max([h[u]+1 for u in range(i,v) if h[u] and not B[u][v]],default=0)
        L=sum(1<=h[v]<=k for v in range(i+1,n));A[i]={v for v in range(i+1,n) if h[v]>=k+1 and not B[i][v]}
        assert L<=2*(k-1) and len(A[i])>=D-(i+1)
        for a in range(i): assert sum(not B[a][v] for v in A[i])<=1
    print('k',k,'counting steps ok, |A_i|=',[len(A[i]) for i in A])
