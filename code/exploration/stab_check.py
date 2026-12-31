"""Check each counting claim of the 3k+O(1) argument on data.
threshold th: 'high' = longest red path from c has >= th vertices. th=k+1 in the proof; th=k-2 = sharp version."""
import sys,itertools,collections,lb
def analyse(B,k,th):
    n=len(B);red=lambda a,b:not B[a][b]
    lam=[1]*n
    for v in range(n):
        for u in range(v):
            if red(u,v):lam[v]=max(lam[v],lam[u]+1)
    L=max(lam);v=lam.index(L);c=[v]
    while lam[c[-1]]>1:
        v=c[-1];c.append(next(u for u in range(v) if red(u,v) and lam[u]==lam[v]-1))
    c=c[::-1]
    def h(s):
        g=[0]*n;g[s]=1
        for v in range(s+1,n):
            for u in range(s,v):
                if g[u] and red(u,v):g[v]=max(g[v],g[u]+1)
        return g
    out=[]
    g3=h(c[2]);g4=h(c[3])
    H3={v for v in range(n) if g3[v]>=th};H4={v for v in range(n) if g4[v]>=th}
    assert H4<=H3
    pair=[sum(1 for v in H3 if red(c[i],v) and red(c[j],v)) for i,j in((0,1),(0,2),(1,2))]
    E={v for v in H3 if sum(red(c[i],v) for i in range(3))>=2}
    e34={v for v in H4 if red(c[2],v) and red(c[3],v)}
    C=set(c)
    U={v for v in range(n) if lam[v]>=4 and g3[v]==0}
    W=(U|H4)-E-e34
    clique=all(red(a,b) for a,b in itertools.combinations(W,2))
    R={v for v in range(n) if lam[v]<=3 and g3[v]==0}
    Low={v for v in range(n) if 1<=g3[v]<th}
    assert len(Low)+len(R)+len(U)+len(H3)==n
    return dict(Lambda=L,pair=max(pair),E=len(E),e34=len(e34),H3notC=len(H3-C),R=len(R),U=len(U),H3=len(H3),W=len(W),clique=clique,Low=len(Low))
if __name__=='__main__':
    for k in (13,20,37,60,101):
        for th in (k+1,k-2):
            V,B=lb.construct(k);print('constr k',k,'th',th-k,analyse(B,k,th))
    for k,n,f in((7,18,'wit/ext_k7_n18.txt'),(8,21,'wit/ext_k8_n21.txt')):
        for th in (k+1,k-2):
            c=collections.Counter()
            for w in open(f):
                it=iter(w.strip());B=[[0]*n for _ in range(n)]
                for a in range(n):
                    for b in range(a+1,n):B[a][b]=B[b][a]=int(next(it)=='0')
                r=analyse(B,k,th);c[(r['pair'],r['E'],r['e34'],r['H3notC'],r['clique'],r['R'])]+=1
            print('extremal k',k,'th',th-k,'(maxpair,|E|,|e34|,|H3-C|,W clique,|R|):',dict(c))
