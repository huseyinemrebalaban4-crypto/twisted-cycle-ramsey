"""Finite certificate for the 'early end' lemma.  l=k-2, n>=3l+4 assumed.
E = all vertices of level<=m (levels from longest red increasing path ending at v), pattern pat in {1,2}^m.
Named late vertices g (level>m): every name denotes SOME real late vertex; names may coincide (eq).
Axiom groups are commented A1..A9 and match kararlilik.md.  Statement(c,S), |S|<=5 (<=RC-1 if c rigid):
blue[rest_c] has an edge avoiding S."""
import sys,itertools,time
from pysat.solvers import Cadical153
J=4   # thresholds l..l+3
class Model:
    def __init__(s,pat,RC=8):
        s.pat=pat;s.m=len(pat);s.RC=RC;s.cnt=0;s.cl=[];s.E=[];s.lv=[]
        for i,ch in enumerate(pat,1):
            s.E.append(('c',i));s.lv.append(i)
            if ch=='2':s.E.append(('d',i));s.lv.append(i)
        s.nE=len(s.E);s.idx={e:i for i,e in enumerate(s.E)};s.r={};s.bef={};s.reach={};s.T={};s.rest={};s.lt={};s.eq={};s.G=[];s.ecan={};s.log=[]
        nE=s.nE;R=range(nE);lv=s.lv
        for a,b in itertools.combinations(R,2): s.r[a,b]=s.r[b,a]=s.v()
        for t in itertools.combinations(R,3): s.add([s.r[t[0],t[1]],s.r[t[1],t[2]],s.r[t[0],t[2]]])      #A1
        for a,b in itertools.combinations(R,2): x=s.v();s.bef[a,b]=x;s.bef[b,a]=-x
        for a,b,c in itertools.permutations(R,3): s.add([-s.bef[a,b],-s.bef[b,c],s.bef[a,c]])              #A3
        for a,b in itertools.combinations(R,2):                                                           #A2
            if lv[a]==lv[b]: s.add([-s.r[a,b]])
            else:
                u,w=(a,b) if lv[a]<lv[b] else (b,a); s.add([-s.r[a,b],s.bef[u,w]])
        for i in range(2,s.m+1):                                                                          #A2
            s.add([s.r[s.idx['c',i-1],s.idx['c',i]]])
            if ('d',i) in s.idx: s.add([s.r[u,s.idx['d',i]] for u in R if lv[u]==i-1])
        s.rigid=[s.v() for _ in R]
        for c in R:                                                                                       #A8 (early part)
            for v in R:
                if v!=c: s.rest[c,v]=s.v()
            for v in R:
                if v!=c and lv[v]>lv[c]:
                    s.add([-s.rest[c,v],-s.r[c,v]])
                    for w in R:
                        if w!=c and lv[c]<lv[w]<lv[v]: s.add([-s.rest[c,v],-s.r[w,v],s.rest[c,w]])
    def v(s): s.cnt+=1;return s.cnt
    def add(s,c): s.cl.append(c)
    def name(s,tag):
        g=s.nE+len(s.G);s.G.append(tag);R=range(s.nE);lv=s.lv;old=range(s.nE,g)
        for e in R: s.r[e,g]=s.r[g,e]=s.v()
        for e in R:
            s.reach[e,g]=s.v();s.rest[e,g]=s.v()
            for j in range(J): s.T[e,g,j]=s.v()
        for a,b in itertools.combinations(R,2): s.add([s.r[a,b],s.r[a,g],s.r[b,g]])                         #A1
        for e in R:                                                                                       #A5
            s.add([-s.r[e,g],s.reach[e,g]]);s.add([-s.T[e,g,0],s.reach[e,g]])
            for j in range(1,J): s.add([-s.T[e,g,j],s.T[e,g,j-1]])
            for e2 in R:
                if lv[e2]>lv[e]:
                    s.add([-s.r[e,e2],-s.reach[e2,g],s.reach[e,g]])
                    for j in range(J): s.add([-s.r[e,e2],-s.T[e2,g,j],s.T[e,g,min(j+1,J-1)]])
            s.add([-s.rest[e,g],-s.reach[e,g],s.T[e,g,0]])                                                #A8
        s.add([s.reach[e,g] for e in R if lv[e]==s.m])                                                    #A7
        for h in old:
            x=s.r[h,g]=s.r[g,h]=s.v();s.lt[h,g]=s.v();s.lt[g,h]=s.v();q=s.eq[h,g]=s.eq[g,h]=s.v()
            s.add([s.lt[h,g],s.lt[g,h],q]);s.add([-s.lt[h,g],-s.lt[g,h]]);s.add([-q,-s.lt[h,g]]);s.add([-q,-s.lt[g,h]]);s.add([-q,x])
            for e in R:
                s.add([s.r[e,h],s.r[e,g],x])                                                               #A1
                for A,B in ((h,g),(g,h)):
                    s.add([-q,-s.r[e,A],s.r[e,B]]);s.add([-q,-s.reach[e,A],s.reach[e,B]])
                    for j in range(J): s.add([-q,-s.T[e,A,j],s.T[e,B,j]])
                    s.add([-q,-s.rest[e,A],s.rest[e,B]])
                    s.add([-s.lt[A,B],-x,-s.reach[e,A],s.reach[e,B]])                                       #A5
                    for j in range(J): s.add([-s.lt[A,B],-x,-s.T[e,A,j],s.T[e,B,min(j+1,J-1)]])
            for A,B in ((h,g),(g,h)):                                                                     #A6
                for a,b in itertools.permutations(R,2):
                    base=[-s.bef[a,b],-s.lt[A,B],-s.r[a,A],-s.r[a,B],-s.r[b,B]]
                    s.add(base+[-s.T[b,A,0],s.rigid[b]])
                    s.add(base+[-s.T[b,A,0],s.T[b,A,1]])
                    s.add(base+[-s.T[b,A,3]])
            for h2 in old:
                if h2<h:
                    s.add([s.r[h,h2],s.r[h,g],s.r[h2,g]])                                                  #A1
                    for A,B,C in itertools.permutations((h,h2,g)):                                        #A4 order/equality
                        s.add([-s.lt[A,B],-s.lt[B,C],s.lt[A,C]]);s.add([-s.eq[A,B],-s.lt[B,C],s.lt[A,C]]);s.add([-s.lt[A,B],-s.eq[B,C],s.lt[A,C]])
                        s.add([-s.eq[A,B],-s.eq[B,C],s.eq[A,C]]);s.add([-s.eq[A,B],-s.r[B,C],s.r[A,C]])
        for (a,b),e in s.ecan.items(): s.canon(a,b,e,g)
        return g
    def canon(s,a,b,e,g):                                                                                 #A9
        if e==g:return
        base=[-s.bef[a,b],-s.r[a,g],-s.r[b,g],s.eq[e,g]]
        s.add(base+[-s.T[b,g,0],s.rigid[b]]);s.add(base+[-s.T[b,g,3]])
    def addcanon(s,a,b):
        e=s.name(f'e({s.nm(a)},{s.nm(b)})');s.ecan[a,b]=e
        for g in range(s.nE,s.nE+len(s.G)): s.canon(a,b,e,g)
    def nm(s,v): return s.E[v][0]+str(s.E[v][1]) if v<s.nE else s.G[v-s.nE]+f'#{v-s.nE}'
    def statement(s,c,S):
        """blue[rest_c] has an edge avoiding S"""
        S=list(S);lit=[] if len(S)<=5 else [-s.rigid[c]]
        assert len(S)<=5 or len(S)<=s.RC-1
        i=len(s.log);p=s.name(f'p{i}');q=s.name(f'q{i}');s.log.append((c,tuple(S)))
        good=lambda g:[-s.eq[g,x] for x in S if x>=s.nE]
        o=[u for u in range(s.nE) if u!=c and u not in S]
        for a,b in itertools.combinations(o,2):
            z=s.v();lit.append(z);s.add([-z,-s.r[a,b]]);s.add([-z,s.rest[c,a]]);s.add([-z,s.rest[c,b]])
        for a in o:
            z=s.v();lit.append(z);s.add([-z,-s.r[a,p]]);s.add([-z,s.rest[c,a]]);s.add([-z,s.rest[c,p]])
            for l in good(p): s.add([-z,l])
        z=s.v();lit.append(z);s.add([-z,-s.r[p,q]]);s.add([-z,s.rest[c,p]]);s.add([-z,s.rest[c,q]])
        for l in good(p)+good(q): s.add([-z,l])
        s.add(lit)
def run(pat,K,tl=60,maxst=40,canon=None,verbose=False,RC=8):
    M=Model(pat,RC);K=[M.idx[k] for k in K if k in M.idx];t0=time.time()
    top=max(M.lv[c] for c in K)
    for a,b in itertools.permutations(range(M.nE),2):
        if M.lv[a]<M.lv[b]<=top or (M.lv[a]==M.lv[b]<=top): M.addcanon(a,b) if (canon is None or canon(M,a,b)) else None
    sol=Cadical153();done=0
    while True:
        for c in M.cl[done:]: sol.add_clause(c)
        done=len(M.cl)
        if not sol.solve(): return 'UNSAT',M,time.time()-t0
        md=sol.get_model();val=lambda l:md[abs(l)-1]>0 if l>0 else md[-l-1]<0
        N=M.nE+len(M.G);rep=list(range(N))
        for g in range(M.nE,N):
            for h in range(M.nE,g):
                if val(M.eq[h,g]): rep[g]=rep[h];break
        V=[v for v in range(N) if rep[v]==v];added=False
        for c in K:
            R=[v for v in V if v!=c and val(M.rest[c,v])];b=M.RC-1 if val(M.rigid[c]) else 5
            ed=[(x,y) for x,y in itertools.combinations(R,2) if not val(M.r[x,y])]
            S=mincover(ed,b,lambda v:(0 if v<M.nE else 1 if M.G[v-M.nE][0]=='e' else 2))
            if S is None: continue
            # pad: early in-neighbours, then canonical names touching c, then recent names
            pad=[v for v in range(M.nE) if v!=c and v not in S and val(M.r[v,c]) and M.lv[v]<M.lv[c]]
            pad+=[rep[e] for (a,b2),e in M.ecan.items() if b2==c and rep[e] not in S and val(M.rest[c,e]) and val(M.r[c,e])]
            pad+=[v for v in R if v>=M.nE and val(M.r[c,v])]
            S=list(S)
            for v in pad:
                if len(S)>=b:break
                if v not in S:S.append(v)
            M.statement(c,S);added=True
            if verbose:print('  st',len(M.log),M.nm(c),[M.nm(x) for x in S],flush=True)
            break
        if not added:return 'SAT',M,time.time()-t0
        if time.time()-t0>tl or len(M.log)>=maxst:return 'LIMIT',M,time.time()-t0
def mincover(ed,b,w):
    best=[None]
    def rec(ed,S,b):
        if best[0] is not None and (len(S),sum(map(w,S)))>=best[0][0]:return
        if not ed: best[0]=((len(S),sum(map(w,S))),set(S));return
        if b==0:return
        deg={}
        for e in ed:
            for v in e:deg[v]=deg.get(v,0)+1
        v=max(deg,key=lambda v:(deg[v],-w(v)))
        rec([e for e in ed if v not in e],S+[v],b-1)
        nb=[a if c==v else c for a,c in ed if v in (a,c)]
        if len(nb)<=b: rec([e for e in ed if not(set(e)&set(nb))],S+nb,b-len(nb))
    rec(ed,[],b);return best[0][1] if best[0] else None
if __name__=='__main__':
    pat=sys.argv[1];K=[(a[0],int(a[1])) for a in sys.argv[2].split(',')]
    r,M,t=run(pat,K,tl=float(sys.argv[3]) if len(sys.argv)>3 else 60,verbose=True);print(pat,sys.argv[2],r,'statements',len(M.log),'names',len(M.G),'vars',M.cnt,'clauses',len(M.cl),f'{t:.1f}s')
