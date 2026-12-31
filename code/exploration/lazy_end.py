"""Same abstract model as endlemma.py, but vertex-cover constraints added lazily (CEGAR), so many late vertices are possible."""
import sys,itertools,time
from pysat.solvers import Cadical153
import endlemma as EL
def cover(edges,b):
    if not edges:return set()
    if b==0:return None
    a,c=edges[0]
    # branch on endpoint with larger degree first
    for v in (a,c):
        r=cover([e for e in edges if v not in e],b-1)
        if r is not None:return r|{v}
    return None
def solve(pat,NF,K,cov=5,show=False,tl=600,extra=None):
    cnt,cl,V,r,bef,reach,T,rest,nE=build(pat,NF,K)
    if extra: cl+=extra(V,r,bef,reach,T,rest,nE)
    s=Cadical153(bootstrap_with=cl[0]);n=len(V);idx={e:i for i,e in enumerate(V[:nE])};it=0;t=time.time()
    q=cl[1]
    while s.solve():
        it+=1;M=s.get_model();val=lambda l:M[abs(l)-1]==l if l>0 else M[-l-1]==l
        new=False
        for kk in K:
            if kk not in idx:continue
            c=idx[kk];o=[v for v in range(n) if v!=c]
            R=[v for v in o if val(rest[c,v])]
            ed=[(a,b) for a,b in itertools.combinations(R,2) if not val(r[a,b])]
            deg={v:sum(v in e for e in ed) for v in R};ed.sort(key=lambda e:-max(deg[e[0]],deg[e[1]]))
            S=cover(ed,cov)
            if S is not None:
                new=True
                s.add_clause([q[c,a,b] for a,b in itertools.combinations([v for v in o if v not in S],2)])
        if not new:
            return True,it,(V,r,bef,reach,T,rest,nE,set(l for l in M if l>0))
        if time.time()-t>tl:return None,it,None
    return False,it,None
def build(pat,NF,K):
    cnt,cl,V,r,bef,reach,T,rest,nE=EL.build(pat,NF,[],5)
    idx={e:i for i,e in enumerate(V[:nE])};lv=[e[1] for e in V[:nE]];n=len(V);q={}
    def nv():
        nonlocal cnt;cnt+=1;return cnt
    for kk in K:
        if kk not in idx: continue
        c=idx[kk];o=[v for v in range(n) if v!=c]
        for v in o: rest[c,v]=nv()
        for v in range(nE):
            if v==c: continue
            if lv[v]>lv[c]:
                cl.append([-rest[c,v],-r[c,v]])
                for w in range(nE):
                    if w!=c and lv[c]<lv[w]<lv[v]: cl.append([-rest[c,v],-r[w,v],rest[c,w]])
        for f in range(nE,n): cl.append([-rest[c,f],-reach[c,f],T[c,f,0]])
        for a,b in itertools.combinations(o,2):
            z=nv();q[c,a,b]=z;cl+= [[-z,-r[a,b]],[-z,rest[c,a]],[-z,rest[c,b]]]
    return cnt,(cl,q),V,r,bef,reach,T,rest,nE
def show(m):
    V,r,bef,reach,T,rest,nE,M=m;n=len(V);nm=[a+str(b) for a,b in V]
    for a in range(nE):
        print(nm[a],'red E:',' '.join(nm[b] for b in range(nE) if b!=a and r[a,b] in M),'| red F:',' '.join(nm[f][1:] for f in range(nE,n) if r[a,f] in M),'| h-l:',' '.join(f"{nm[f][1:]}:{max([j for j in range(5) if T[a,f,j] in M],default='l' if reach[a,f] in M else 'U')}" for f in range(nE,n)))
    for f in range(nE,n): print(nm[f],'blue F:',' '.join(nm[g][1:] for g in range(nE,n) if g!=f and r[f,g] not in M))
if __name__=='__main__':
    pat=sys.argv[1];K=[(a[0],int(a[1])) for a in sys.argv[3].split(',')]
    for NF in map(int,sys.argv[2].split(',')):
        t=time.time();a,it,m=solve(pat,NF,K,tl=float(sys.argv[4]) if len(sys.argv)>4 else 60);print(pat,'NF',NF,'K',sys.argv[3],{True:'SAT',False:'UNSAT',None:'TIMEOUT'}[a],'iters',it,f'{time.time()-t:.1f}s',flush=True)
        if a: show(m);break
