"""main_E.py k n: colouring of K_n without blue K3 in which (E) is imposed as an axiom:
no x<s<t<y with xt,xy,sy red and a red path s->t on >= l=k-2 vertices.  Expect UNSAT for n=3l+4, SAT for n=3l+3."""
import sys,itertools,time
from pysat.solvers import Cadical153
def run(k,n):
    l=k-2;c=[0]
    def nv():c[0]+=1;return c[0]
    x={};cl=[]
    for a in range(n):
        for b in range(a+1,n):x[a,b]=x[b,a]=nv()
    for a,b,d in itertools.combinations(range(n),3):cl.append([x[a,b],x[b,d],x[a,d]])
    pre={}
    for v in range(n):
        for w in range(v+1,n):
            p=None
            for s in range(1,v):
                q=nv();cl.append([-x[s-1,v],-x[s-1,w],q])
                if p:cl.append([-p,q])
                p=q;pre[s,v,w]=q
    for s in range(1,n):
        P={}
        for v in range(s+1,n):P[2,v]=x[s,v]
        for j in range(3,l+1):
            for v in range(s+j-1,n):
                P[j,v]=nv()
                for u in range(s+j-2,v):cl.append([-P[j-1,u],-x[u,v],P[j,v]])
        for v in range(s+l,n):           # monotone: >= l
            for u in range(s+l-1,v):cl.append([-P[l,u],-x[u,v],P[l,v]])
        for v in range(s+l-1,n):
            for w in range(v+1,n):cl.append([-P[l,v],-x[s,w],-pre[s,v,w]])
    return Cadical153(bootstrap_with=cl).solve()
for a in sys.argv[1:]:
    k,n=map(int,a.split(':'));t=time.time();print('k',k,'n',n,'(3l+%d)'%(n-3*(k-2)),'SAT' if run(k,n) else 'UNSAT',f'{time.time()-t:.1f}s',flush=True)
