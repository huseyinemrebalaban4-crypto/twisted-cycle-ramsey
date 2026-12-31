"""levels.py k n file: level structure of extremal colourings. level(v)=#vertices of longest red increasing path ending at v.
Every level is a blue clique (<=2)."""
import sys,collections
k,n,fn=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
def mat(w):
    it=iter(w);B=[[0]*n for _ in range(n)]
    for a in range(n):
        for b in range(a+1,n):
            if next(it)=='0':B[a][b]=B[b][a]=1
    return B
def lev(B):
    l=[1]*n
    for v in range(n):
        for u in range(v):
            if not B[u][v]: l[v]=max(l[v],l[u]+1)
    return l
C=collections.Counter()
for w in open(fn):
    B=mat(w.strip());l=lev(B);L=max(l);c=collections.Counter(l)
    singles=tuple(i if i<=L//2 else i-L-1 for i in range(1,L+1) if c[i]==1)
    C[(L,singles)]+=1
for key,v in sorted(C.items()):print('Lambda',key[0],'single levels (neg=from top)',key[1],':',v)
