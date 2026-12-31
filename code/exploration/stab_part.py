"""stab_part.py k n file: independent recheck (blue K3 / red T_k from the definition) of every colouring + stab_check claims."""
import sys,collections,itertools
from stab_check import analyse
k,n,f=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];c=collections.Counter();bad=0;N=0
def hasT(R):
    l=k-2
    for s in range(1,n):
        # P[v] = bitmask of path lengths (vertex counts) from s to v
        P=[0]*n;P[s]=2
        for v in range(s+1,n):
            for u in range(s,v):
                if P[u] and R[u][v]:P[v]|=P[u]<<1
        for t in range(s+1,n):
            if P[t]>>l&1:
                for y in range(t+1,n):
                    if R[s][y] and any(R[x][t] and R[x][y] for x in range(s)):return True
    return False
for w in open(f):
    it=iter(w.strip());B=[[0]*n for _ in range(n)]
    for a in range(n):
        for b in range(a+1,n):B[a][b]=B[b][a]=int(next(it)=='0')
    N+=1;m=[sum(1<<j for j in range(n) if B[i][j]) for i in range(n)]
    if any(B[a][b] and m[a]&m[b] for a in range(n) for b in range(a)) or hasT([[a!=b and not B[a][b] for b in range(n)] for a in range(n)]):bad+=1
    for th in (k+1,k-2):
        r=analyse(B,k,th);c[(th-k,r['pair'],r['E'],r['e34'],r['H3notC'],r['clique'],r['R'])]+=1
print('checked',N,'bad',bad,dict(c))
