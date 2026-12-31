"""check_main.py: test the steps of the exact upper-bound proof on real colourings (blue 0/1 matrix B), l=k-2, n=|V|.
(E)  : no x<s<t<y with xt,xy,sy red and h_s(t)>=l
(P)  : blue pair before s => |A_s|<=2 and |I(s)| >= n-3l
(Z)  : in-neighbours of the j-th vertex of Z_(x3) lie in {x1,x2} u earlier Z
(M)  : for red x1x2x3: |E|<=2, H\\E red clique, |Low|<=2l-3
returns numbers of violations"""
import sys,itertools,collections,lb
def steps(B,k):
    n=len(B);l=k-2;red=lambda a,b:a!=b and not B[a][b]
    def h(s):
        g=[0]*n;g[s]=1
        for v in range(s+1,n):
            for u in range(s,v):
                if g[u] and red(u,v):g[v]=max(g[v],g[u]+1)
        return g
    G=[h(s) for s in range(n)];e=0;p1=p2=0
    for s in range(1,n):
        for x in range(s):
            Y=[y for y in range(s+1,n) if red(x,y) and red(s,y)]
            if Y and any(red(x,t) and G[s][t]>=l for t in range(s+1,max(Y))):e+=1
        if any(B[a][b] for a,b in itertools.combinations(range(s),2)):
            A=[v for v in range(s+1,n) if G[s][v]>=l and red(s,v)];I=[v for v in range(s) if red(v,s)]
            p1+=len(A)>2;p2+=len(I)<n-3*l
    g=G[2];Z=[v for v in range(3,n) if g[v]==0];H=[v for v in range(n) if g[v]>=l];low=sum(1<=g[v]<l for v in range(n))
    tri=red(0,1) and red(0,2) and red(1,2);E=[v for v in H if red(0,v)+red(1,v)+red(2,v)>=2];rest=[v for v in H if v not in E]
    cl=all(red(a,b) for a,b in itertools.combinations(rest,2))
    zok=all(set(u for u in range(z) if red(u,z))<=({0,1}|set(Z[:j])) for j,z in enumerate(Z))
    return dict(Efail=e,P1=p1,P2=p2,tri=tri,Z=len(Z),E=len(E),clique=cl,zok=zok,lowslack=2*l-3-low,sum_=low+2+len(Z)+len(H)-n)
if __name__=='__main__':
    if len(sys.argv)==1:
        for k in (7,8,9,10,11,13,20,37,60):print('construction k',k,steps([list(map(int,r)) for r in lb.construct(k)[1]],k),flush=True)
    else:
        k,n,f=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];c=collections.Counter()
        for w in open(f):
            it=iter(w.strip());B=[[0]*n for _ in range(n)]
            for a in range(n):
                for b in range(a+1,n):B[a][b]=B[b][a]=int(next(it)=='0')
            c[tuple(steps(B,k).items())]+=1
        for a,b in c.most_common(12):print(b,dict(a))
        print('kinds',len(c),'total',sum(c.values()))
