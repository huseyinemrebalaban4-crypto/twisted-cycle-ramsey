"""endcert.py: finite 'early end' lemma.  l=k-2; suppose n>=3l+4, no blue K3, no red T_k, every early vertex flexible.
E = vertices of level<=m (pattern pat), F = NF late vertices f0<f1<... (some may be ghosts = absent).
Requirement for c in K: tau(blue[rest_c \\ I(c)]) >= 6-|I(c)|, I(c)=red in-neighbours of c.
A tau-critical graph with cover number t has <=2t vertices, so NF >= sum_c 2(6-min|I(c)|) late vertices are enough for all n."""
import sys,itertools,time
from pysat.solvers import Cadical153
from skolem import mincover
J=4
class Enc:
    def __init__(s,pat,NF,K,rig=False,RC=6):
        s.pat=pat;s.NF=NF;s.cnt=0;s.cl=[];E=s.E=[];lv=s.lv=[];m=len(pat);s.RC=RC
        for i,ch in enumerate(pat,1):
            E.append(f'c{i}');lv.append(i)
            if ch=='2':E.append(f'd{i}');lv.append(i)
        nE=s.nE=len(E);N=s.N=nE+NF;s.idx={e:i for i,e in enumerate(E)};s.K=[s.idx[c] for c in K if c in s.idx]
        v=s.v;add=s.cl.append;Er=range(nE);F=range(nE,N)
        r=s.r={}
        for a,b in itertools.combinations(range(N),2): r[a,b]=r[b,a]=v()
        bef={}
        for a,b in itertools.combinations(Er,2): x=v();bef[a,b]=x;bef[b,a]=-x
        s.bef=bef;gh=s.gh={f:v() for f in F}
        reach=s.reach={(e,f):v() for e in Er for f in F};T=s.T={(e,f,j):v() for e in Er for f in F for j in range(J)}
        s.rigid=[v() for _ in Er]
        if not rig:
            for x in s.rigid:add([-x])
        for a,b,c in itertools.combinations(range(N),3): add([r[a,b],r[b,c],r[a,c]])                      # A1 no blue triangle
        for a,b in itertools.combinations(Er,2):                                                          # A2 levels
            if lv[a]==lv[b]: add([-r[a,b]])
            else:
                u,w=(a,b) if lv[a]<lv[b] else (b,a);add([-r[a,b],bef[u,w]])
        for i in range(2,m+1):
            add([r[s.idx[f'c{i-1}'],s.idx[f'c{i}']]])
            if f'd{i}' in s.idx: add([r[u,s.idx[f'd{i}']] for u in Er if lv[u]==i-1])
        for a,b,c in itertools.permutations(Er,3): add([-bef[a,b],-bef[b,c],bef[a,c]])                      # A3 order on E
        for f in F:
            if f+1<N: add([-gh[f],gh[f+1]])
            for e in Er:
                add([-gh[f],r[e,f]]);add([-r[e,f],reach[e,f]]);add([-T[e,f,0],reach[e,f]])                  # A5 heights
                for j in range(1,J): add([-T[e,f,j],T[e,f,j-1]])
                for e2 in Er:
                    if lv[e2]>lv[e]:
                        add([-r[e,e2],-reach[e2,f],reach[e,f]])
                        for j in range(J): add([-r[e,e2],-T[e2,f,j],T[e,f,min(j+1,J-1)]])
            add([reach[e,f] for e in Er if lv[e]==m])                                                      # A7
            for g in range(f+1,N):
                for e in Er:
                    add([gh[g],-r[f,g],-reach[e,f],reach[e,g]])
                    for j in range(J): add([gh[g],-r[f,g],-T[e,f,j],T[e,g,min(j+1,J-1)]])
                for a,b in itertools.permutations(Er,2):                                                  # A6 no red T_k
                    base=[gh[g],-bef[a,b],-r[a,f],-r[a,g],-r[b,g]]
                    if rig: add(base+[-T[b,f,0],s.rigid[b]]);add(base+[-T[b,f,0],T[b,f,1]]);add(base+[-T[b,f,3]])
                    else: add(base+[-T[b,f,0]])
        rest=s.rest={}                                                                                    # A8 rest_c
        for c in s.K:
            for x in range(N):
                if x!=c: rest[c,x]=v()
            for x in Er:
                if x!=c and lv[x]>lv[c]:
                    add([-rest[c,x],-r[c,x]])
                    for w in Er:
                        if w!=c and lv[c]<lv[w]<lv[x]: add([-rest[c,x],-r[w,x],rest[c,w]])
            for f in F: add([-rest[c,f],-reach[c,f],T[c,f,0]]);add([-rest[c,f],-gh[f]])
        q=s.q={}
        for c in s.K:
            for a,b in itertools.combinations([x for x in range(N) if x!=c],2):
                z=q[c,a,b]=v();add([-z,-r[a,b]]);add([-z,rest[c,a]]);add([-z,rest[c,b]])
    def v(s): s.cnt+=1;return s.cnt
    def cover_clause(s,c,S):
        S=set(S);cl=[s.q[c,a,b] for a,b in itertools.combinations([x for x in range(s.N) if x!=c and x not in S],2)]
        if len(S)>5: assert len(S)<s.RC;cl.append(-s.rigid[c])
        return cl
    def solve(s,tl=60,maxit=10**9):
        sol=Cadical153(bootstrap_with=s.cl);t=time.time();s.covers=[]
        while True:
            if not sol.solve():return 'UNSAT'
            md=sol.get_model();val=lambda l:md[l-1]>0 if l>0 else md[-l-1]<0;new=False
            for c in s.K:
                I=[a for a in range(s.nE) if s.lv[a]<s.lv[c] and val(s.r[a,c])]
                b=(s.RC-1 if val(s.rigid[c]) else 5)-len(I)
                if b<0:continue
                R=[x for x in range(s.N) if x!=c and x not in I and val(s.rest[c,x])]
                S=mincover([(x,y) for x,y in itertools.combinations(R,2) if not val(s.r[x,y])],b,lambda x:0)
                if S is None:continue
                new=True;S=list(S)+I
                cc=s.cover_clause(c,S);sol.add_clause(cc);s.covers.append((c,tuple(sorted(S))))
            if not new:s.model=set(l for l in md if l>0);return 'SAT'
            if time.time()-t>tl:return 'TO'
def show(s):
    M=s.model;N=s.N;nE=s.nE;nm=lambda x:s.E[x] if x<nE else str(x-nE);F=[f for f in range(nE,N) if s.gh[f] not in M]
    print('order',sorted(range(nE),key=lambda a:sum(((s.bef[b,a] in M) if s.bef[b,a]>0 else (-s.bef[b,a] not in M)) for b in range(nE) if b!=a)),s.E)
    for a in range(nE):
        print(nm(a),'red E:',' '.join(nm(b) for b in range(nE) if b!=a and s.r[a,b] in M),'| red F:',' '.join(nm(f) for f in F if s.r[a,f] in M),'| h-l:',' '.join(f"{nm(f)}:{max([j for j in range(J) if s.T[a,f,j] in M],default='l' if s.reach[a,f] in M else 'U')}" for f in F))
    for f in F: print(nm(f),'blue F:',' '.join(nm(g) for g in F if g!=f and s.r[f,g] not in M))
if __name__=='__main__':
    pat,NF,K,tl=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(','),float(sys.argv[4])
    t=time.time();e=Enc(pat,NF,K);res=e.solve(tl);print(pat,NF,K,res,'covers',len(e.covers),f'{time.time()-t:.1f}s',flush=True)
    if res=='SAT':show(e)
