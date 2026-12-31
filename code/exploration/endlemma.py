"""Abstract end analysis. Early vertices E = all vertices of level<=m (level pattern pat: string over 1/2), late vertices F (level>m), ordered f0<f1<...
Assume n>=3l+4 (l=k-2). For base c: |Low_c|<=2l-3 (heights 1..l-1), so rest_c has >= l+7 vertices, red cliques have <= l+1,
hence blue[rest_c] has no vertex cover of size <=5.  Every axiom below holds in a real colouring (given exact shortening)."""
import sys,itertools,time
from pysat.solvers import Cadical153
def build(pat,NF,K,cover=5,J=5):
    m=len(pat);Ev=[];lev=[];
    for i,ch in enumerate(pat,1):
        Ev.append(('c',i));
        if ch=='2':Ev.append(('d',i))
    nE=len(Ev);V=Ev+[('f',j) for j in range(NF)];n=len(V);lv=[e[1] for e in Ev]
    cnt=0;cl=[]
    def nv():
        nonlocal cnt;cnt+=1;return cnt
    r={}
    for a,b in itertools.combinations(range(n),2): r[a,b]=r[b,a]=nv()
    for a,b,c in itertools.combinations(range(n),3): cl.append([r[a,b],r[b,c],r[a,c]])
    idx={e:i for i,e in enumerate(Ev)}
    bef={}
    for a,b in itertools.combinations(range(nE),2):
        x=nv();bef[a,b]=x;bef[b,a]=-x
    for a,b,c in itertools.permutations(range(nE),3): cl.append([-bef[a,b],-bef[b,c],bef[a,c]])
    for a,b in itertools.combinations(range(nE),2):
        if lv[a]==lv[b]: cl.append([-r[a,b]])
        else:
            u,w=(a,b) if lv[a]<lv[b] else (b,a); cl.append([-r[a,b],bef[u,w]])
    for i in range(2,m+1):
        cl.append([r[idx['c',i-1],idx['c',i]]])
        if ('d',i) in idx: cl.append([r[u,idx['d',i]] for u in range(nE) if lv[u]==i-1])
    F=range(nE,n)
    reach={(s,f):nv() for s in range(nE) for f in F};T={(s,f,j):nv() for s in range(nE) for f in F for j in range(J)}
    for s in range(nE):
        for f in F:
            cl.append([-r[s,f],reach[s,f]]);cl.append([-T[s,f,0],reach[s,f]])
            for j in range(1,J): cl.append([-T[s,f,j],T[s,f,j-1]])
            for s2 in range(nE):
                if lv[s2]>lv[s]:
                    cl.append([-r[s,s2],-reach[s2,f],reach[s,f]])
                    for j in range(J): cl.append([-r[s,s2],-T[s2,f,j],T[s,f,min(j+1,J-1)]])
            for g in F:
                if g>f:
                    cl.append([-r[f,g],-reach[s,f],reach[s,g]])
                    for j in range(J): cl.append([-r[f,g],-T[s,f,j],T[s,g,min(j+1,J-1)]])
    for x,s in itertools.permutations(range(nE),2):
        for t in F:
            for y in F:
                if t<y: cl.append([-bef[x,s],-T[s,t,0],-r[x,t],-r[x,y],-r[s,y]])
    rest={}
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
        for f in F: cl.append([-rest[c,f],-reach[c,f],T[c,f,0]])
        q={}
        for a,b in itertools.combinations(o,2):
            z=nv();q[a,b]=z;cl+= [[-z,-r[a,b]],[-z,rest[c,a]],[-z,rest[c,b]]]
        for S in itertools.combinations(o,cover):
            Ss=set(S);cl.append([q[a,b] for a,b in itertools.combinations([v for v in o if v not in Ss],2)])
    return cnt,cl,V,r,bef,reach,T,rest,nE
def solve(pat,NF,K,cover=5,show=False):
    cnt,cl,V,r,bef,reach,T,rest,nE=build(pat,NF,K,cover)
    s=Cadical153(bootstrap_with=cl);ok=s.solve()
    if ok and show:
        M=set(l for l in s.get_model() if l>0);n=len(V);nm=[a+str(b) for a,b in V]
        order=sorted(range(nE),key=lambda a:sum((bef[b,a] in M) if bef[b,a]>0 else (-bef[b,a] not in M) for b in range(nE) if b!=a))
        print('E order',[nm[i] for i in order])
        for a in range(nE):
            print(nm[a],'red E:',[nm[b] for b in range(nE) if b!=a and r[a,b] in M],'| red F:',[nm[f] for f in range(nE,n) if r[a,f] in M],'| height-l:',{nm[f]:max([j for j in range(5) if T[a,f,j] in M],default='low' if reach[a,f] in M else 'U') for f in range(nE,n)})
        for f in range(nE,n): print(nm[f],'blue F:',[nm[g] for g in range(nE,n) if g!=f and r[f,g] not in M])
    return ok
if __name__=='__main__':
    pat=sys.argv[1];NF=int(sys.argv[2]);K=[(a[0],int(a[1])) for a in sys.argv[3].split(',')]
    t=time.time();print(pat,NF,K,solve(pat,NF,K,show=True),f'{time.time()-t:.1f}s')
