"""sound.py: soundness test of the abstract end model on REAL colourings.
For a real colouring (no blue K3, no red T_k) take pattern of levels 1..m, all late vertices that matter, and check that the real data satisfy every axiom clause
used by endcert.Enc (order, colours, heights T, reach, rest), and report tau(blue[rest_c]) for all early c."""
import sys,itertools,collections,random
import lb
from endcert import Enc,J
from skolem import mincover
def tau(ed):
    for b in range(40):
        if mincover(ed,b,lambda x:0) is not None:return b
def data(B,k,m):
    n=len(B);l=k-2;red=lambda a,b:a!=b and not B[a][b];lam=[1]*n
    for v in range(n):
        for u in range(v):
            if red(u,v):lam[v]=max(lam[v],lam[u]+1)
    def h(s):
        g=[0]*n;g[s]=1
        for v in range(s+1,n):
            for u in range(s,v):
                if g[u] and red(u,v):g[v]=max(g[v],g[u]+1)
        return g
    return n,l,red,lam,h
def check(B,k,m,NF=14,seed=0):
    n,l,red,lam,h=data(B,k,m);lev=collections.defaultdict(list)
    for v in range(n):lev[lam[v]].append(v)
    pat=''.join(str(len(lev[i])) for i in range(1,m+1))
    E=[]
    for i in range(1,m+1):
        L=lev[i][:]
        if i>1:
            # c_i must be red to c_(i-1)
            L.sort(key=lambda v:not red(prevc,v))
            if not red(prevc,L[0]):return pat,'nochain'
        prevc=L[0];E+=L
    H={e:h(e) for e in E};late=[v for v in range(n) if lam[v]>m]
    rest={c:[v for v in range(n) if v!=c and not 1<=H[c][v]<=l-1] for c in E}
    taus={c:tau([(a,b) for a,b in itertools.combinations(rest[c],2) if B[a][b]]) for c in E}
    F=sorted(random.Random(seed).sample(late,min(NF,len(late))))
    e=Enc(pat,len(F),[]);e2=Enc(pat,len(F),e.E)
    val={};N=e2.N;real=E+F
    for a,b in itertools.combinations(range(N),2):val[e2.r[a,b]]=red(real[a],real[b])
    for (a,b),x in e2.bef.items():
        if x>0:val[x]=real[a]<real[b]
    for f in range(e2.nE,N):
        val[e2.gh[f]]=False
        for a in range(e2.nE):
            hh=H[E[a]][real[f]];val[e2.reach[a,f]]=hh>0
            for j in range(J):val[e2.T[a,f,j]]=hh>=l+j
    for x in e2.rigid:val[x]=False
    for (c,x),v in e2.rest.items():val[v]=real[x] in rest[E[c]]
    for (c,a,b),v in e2.q.items():val[v]=val[e2.rest[c,a]] and val[e2.rest[c,b]] and not val[e2.r[a,b]]
    bad=sum(1 for cl in e2.cl if not any(val[abs(x)]==(x>0) for x in cl))
    return pat,'violated clauses',bad,'of',len(e2.cl),'max tau',max(taus.values()),'taus',tuple(taus[c] for c in E),'n-3l',n-3*l
if __name__=='__main__':
    for k in (13,20,37,60):
        V,B=lb.construct(k)
        for m in (3,4,5):print('construction k',k,'m',m,*check([list(map(int,r)) for r in B],k,m),flush=True)
