"""Variable-elimination CNF encoding of 'no red ordered F, no blue K3' on n vertices.
x(a,b) true=red. Eliminating F-vertex v joins all factors containing v; interaction graph = F u {i,i+1}
so every order constraint is checked in some clause."""
import itertools
def best_order(k,E):
    base={v:set() for v in range(k)}
    for a,b in list(E)+[(i,i+1) for i in range(k-1)]: base[a].add(b);base[b].add(a)
    best=None
    def rec(g,o,cost):
        nonlocal best
        if best and cost>=best[0]:return
        if not g: best=(cost,o);return
        for v in g:
            N=g[v];c=cost+{0:1,1:20,2:300,3:3000,4:20000,5:100000,6:500000}[len(N)]
            h={u:(g[u]|(N if u in N else set()))-{u,v} for u in g if u!=v}
            rec(h,o+[v],c)
    rec(base,[],0);return best[1]
def symmetric(k,E):
    return {tuple(sorted((k-1-a,k-1-b))) for a,b in E}=={tuple(sorted(e)) for e in E}
def build(k,E,n,sym=False):
    """E: 0-based edges"""
    x={};c=0
    for a in range(n):
        for b in range(a+1,n): c+=1;x[a,b]=c
    cl=[[x[a,b],x[b,d],x[a,d]] for a,b,d in itertools.combinations(range(n),3)]
    fac=[(tuple(sorted(e)),None) for e in E]
    g={v:set() for v in range(k)}
    for a,b in list(E)+[(i,i+1) for i in range(k-1)]: g[a].add(b);g[b].add(a)
    for v in best_order(k,E):
        N=g[v];sc=tuple(sorted(N|{v}));rest=tuple(sorted(N))
        use=[f for f in fac if v in f[0]];fac=[f for f in fac if v not in f[0]];tab={}
        for t in itertools.combinations(range(n),len(sc)):
            if any(t[i]<sc[i] or n-1-t[i]<k-1-sc[i] for i in range(len(sc))) or any(t[i+1]-t[i]<sc[i+1]-sc[i] for i in range(len(sc)-1)):continue
            m=dict(zip(sc,t));lits=[];ok=True
            for s,T in use:
                key=tuple(m[u] for u in s)
                if T is None: lits.append(-x[key])
                elif key in T: lits.append(-T[key])
                else: ok=False;break
            if not ok:continue
            r=tuple(m[u] for u in rest)
            if rest:
                if r not in tab: c+=1;tab[r]=c
                lits.append(tab[r])
            cl.append(lits)
        if rest: fac.append((rest,tab))
        for u in N: g[u]=(g[u]|N)-{u,v}
        del g[v]
    if sym:
        assert symmetric(k,E);e=None
        for i in range(1,n-1):
            A=x[0,i];B=x[n-1-i,n-1];p=[-e] if e else []
            cl.append(p+[-A,B])
            if i<n-2: c+=1;cl.append(p+[A,B,c]);cl.append(p+[-A,-B,c]);e=c
    return c,cl,x
def text(c,cl): return f'p cnf {c} {len(cl)}\n'+''.join(' '.join(map(str,q))+' 0\n' for q in cl)
def T(k): return [(i,i+1) for i in range(1,k-2)]+[(0,k-2),(0,k-1),(1,k-1)]
def recheck(k,E,n,bits):
    """independent brute-force check of upper-triangular 0/1 string (1=red)"""
    it=iter(bits);R=[[0]*n for _ in range(n)]
    for a in range(n):
        for b in range(a+1,n): R[a][b]=R[b][a]=int(next(it))
    if any(not R[a][b] and not R[b][d] and not R[a][d] for a,b,d in itertools.combinations(range(n),3)):return False
    E=sorted(tuple(sorted(e)) for e in E);back=[[a for a,b in E if b==j] for j in range(k)]
    def ext(s):
        j=len(s)
        if j==k:return True
        return any(all(R[s[a]][v] for a in back[j]) and ext(s+[v]) for v in range(s[-1]+1 if s else 0,n))
    return not ext([])
