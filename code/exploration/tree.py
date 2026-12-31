"""tree.py: case tree for the early-end lemma. Node = level pattern + red/blue adjacency on E (up to swapping c_i,d_i).
For a node and a base set K the complete number of late vertices is NF = sum_{c in K} 2(6-|I(c)|).
extra unit clauses fix the adjacency; the order on E is left to the solver."""
import sys,itertools,time
from endT import solveT
def verts(pat): return [f'{x}{i+1}' for i,ch in enumerate(pat) for x in ('cd' if ch=='2' else 'c')]
def structures(pat):
    """all red graphs on E (frozenset of red pairs) with: levels blue, no blue K3, every vertex of level i>1 red to level i-1; mod swaps"""
    V=verts(pat);lev={v:int(v[1:]) for v in V};res=[frozenset()]
    done=[V[0]] if pat[0]=='1' else V[:2]
    for v in V[len(done):]:
        new=set()
        for R in res:
            low=[u for u in done if lev[u]<lev[v]]
            for bits in itertools.product((0,1),repeat=len(low)):
                N={u for u,b in zip(low,bits) if b}
                if not any(lev[u]==lev[v]-1 for u in N):continue
                bl=[u for u in done if u not in N]
                if any((a,b) not in R and (b,a) not in R for a,b in itertools.combinations(bl,2)):continue
                new.add(R|{(u,v) for u in N})
        res=list(new);done.append(v)
    dbl=[i+1 for i,ch in enumerate(pat) if ch=='2'];seen=set();out=[]
    for R in sorted(res,key=lambda R:(-len(R),sorted(R))):
        if R in seen:continue
        out.append(R)
        for s in itertools.product((0,1),repeat=len(dbl)):
            sw={}
            for i,b in zip(dbl,s):
                if b: sw[f'c{i}']=f'd{i}';sw[f'd{i}']=f'c{i}'
            seen.add(frozenset((sw.get(a,a),sw.get(b,b)) for a,b in R))
    return out
def fix(pat,R):
    V=verts(pat);lev={v:int(v[1:]) for v in V}
    def f(e):
        for a,b in itertools.combinations(V,2):
            if lev[a]!=lev[b]:
                x=e.r[e.idx[a],e.idx[b]];e.cl.append([x if (a,b) in R or (b,a) in R else -x])
    return f
def bad_chain(cl):pass
def NFof(R,K): return sum(2*max(0,6-sum(b==c for a,b in R)) for c in K)
def attempt(pat,R,K,tl):
    NF=NFof(R,K);r,e,t=solveT(pat,NF,{c:6 for c in K},tl,fix(pat,R));return r,NF,t,e
def label(pat,R):
    V=verts(pat);lev={v:int(v[1:]) for v in V}
    return 'blue:'+(','.join(a+b for a,b in itertools.combinations(V,2) if lev[a]!=lev[b] and (a,b) not in R) or '-')
if __name__=='__main__':
    for p in sys.argv[1:]:print(p,len(structures(p)))
