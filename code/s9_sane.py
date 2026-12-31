"""s9_sane.py: the two-sided encoding is not vacuous: smaller sides are SAT, and every model is re-checked from the definition
(no blue K3, no red T_k, path q_1..q_(l+2) with middle part consecutive, chords blue)."""
import sys,itertools,time
from pysat.solvers import Cadical153
import s9
def good(R,k,n):
    if any(not R[a][b] and not R[b][c] and not R[a][c] for a,b,c in itertools.combinations(range(n),3)):return False
    l=k-2
    for s in range(1,n):
        E={s}
        for _ in range(l-1):E={w for v in E for w in range(v+1,n) if R[v][w]}
        for t in E:
            for y in range(t+1,n):
                if R[s][y] and any(R[x][t] and R[x][y] for x in range(s)):return False
    return True
def findq(R,k,L,n):
    l=k-2;mid=list(range(L,L+l-4))
    if not all(R[a][a+1] for a in mid[:-1]):return None
    for a in itertools.combinations(range(L),3):
        if not(R[a[0]][a[1]] and R[a[1]][a[2]] and R[a[2]][L]):continue
        for b in itertools.combinations(range(L+l-4,n),3):
            q=list(a)+mid+list(b)
            if all(R[q[i]][q[i+1]] for i in range(l+1)) and all(not R[q[i]][q[i+3]] for i in range(l-1)):
                c=[i for i in range(l) if R[q[i]][q[i+2]]]
                if all(j-i<2 for i in c for j in c if j>i):return q
for a in sys.argv[1:]:
    k,L,Rr=map(int,a.split(':'));t=time.time();v,cl,x,n=s9.two(k,L,Rr);s=Cadical153(bootstrap_with=cl)
    if s.solve():
        m=set(z for z in s.get_model() if z>0);R=[[a!=b and x[a,b] in m for b in range(n)] for a in range(n)]
        print(a,'n',n,'SAT, recount good:',good(R,k,n),'path',findq(R,k,L,n),f'{time.time()-t:.1f}s',flush=True)
    else:print(a,'n',n,'UNSAT',f'{time.time()-t:.1f}s',flush=True)
