"""iso.py k n file: classify blue graphs of listed colourings up to unordered isomorphism; stats"""
import sys,lb,collections
k,n,fn=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
bc=lambda x:bin(x).count('1')
def mat(w):
    it=iter(w);B=[0]*n
    for a in range(n):
        for b in range(a+1,n):
            if next(it)=='0':B[a]|=1<<b;B[b]|=1<<a
    return B
inv=lambda G:[(bc(G[v]),tuple(sorted(bc(G[v]&G[u]) for u in range(n) if u!=v))) for v in range(n)]
def iso(A,ia,B,ib):
    mp=[]
    def rec():
        i=len(mp)
        if i==n:return True
        for v in range(n):
            if v not in mp and ia[i]==ib[v] and all((A[i]>>j&1)==(B[v]>>mp[j]&1) for j in range(i)):
                mp.append(v)
                if rec():return True
                mp.pop()
        return False
    return rec()
V,B=lb.construct(k);C=[sum(1<<j for j in range(n) if B[i][j]) for i in range(n)] if len(V)==n else None
buckets=collections.defaultdict(list)
for l in open(fn):
    g=mat(l.strip());i=inv(g);key=tuple(sorted(i))
    for r in buckets[key]:
        if iso(r[0],r[1],g,i):r[2]+=1;break
    else:buckets[key].append([g,i,1])
R=[r for b in buckets.values() for r in b]
print(k,n,'iso classes',len(R),'sizes',sorted((r[2] for r in R),reverse=True)[:20],'edges',sorted(collections.Counter(sum(map(bc,r[0]))//2 for r in R).items()))
if C:
    maxl=all(C[a]>>b&1 or C[a]&C[b] for a in range(n) for b in range(a));print('construction maximal triangle-free:',maxl,'in class sizes',[r[2] for r in R if iso(r[0],r[1],C,inv(C))])
