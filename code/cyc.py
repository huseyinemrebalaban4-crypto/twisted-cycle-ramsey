"""cyc.py k n: cyclic Ramsey number of T_k vs K_3. SAT iff some colouring of [n] has no blue K3 and no red copy of any rotation of T_k.
Direct encoding, one clause per k-subset and rotation. 'mono' as third argument uses M_k instead (control: must give 3k-3)."""
import sys,itertools
from pysat.solvers import Cadical153
k,n=int(sys.argv[1]),int(sys.argv[2]);mono=len(sys.argv)>3
E=[(i,i+1) for i in range(k-1)]+[(0,k-1)] if mono else [(i,i+1) for i in range(1,k-2)]+[(0,k-2),(0,k-1),(1,k-1)]
rots={tuple(sorted(tuple(sorted(((a+r)%k,(b+r)%k))) for a,b in E)) for r in range(k)}
X={e:i+1 for i,e in enumerate(itertools.combinations(range(n),2))}
s=Cadical153()
for a,b,c in itertools.combinations(range(n),3):s.add_clause([X[a,b],X[b,c],X[a,c]])
for S in itertools.combinations(range(n),k):
    for R in rots:s.add_clause([-X[S[a],S[b]] for a,b in R])
r=s.solve()
if r:
    m=set(x for x in s.get_model() if x>0)
    assert all(X[a,b] in m or X[b,c] in m or X[a,c] in m for a,b,c in itertools.combinations(range(n),3))
    assert not any(all(X[S[a],S[b]] in m for a,b in R) for S in itertools.combinations(range(n),k) for R in rots)
print('mono' if mono else 'T',k,'n=%d'%n,'rotations',len(rots),'SAT' if r else 'UNSAT',flush=True)
