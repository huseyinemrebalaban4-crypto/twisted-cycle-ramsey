"""verify_witnesses.py FILE... : recount good colourings straight from the definition; standard library only, imports nothing from this package.
A colouring of 1..n is a 0/1 string: upper triangle row by row (12,13,...,1n,23,...), 1 = red, 0 = blue. Lines starting with # are ignored.
k is computed from n = 3k-3 (or n = 3k-4, used for k = 5, 6). For each colouring: no blue triangle, and a backtracking search for a red T_k
(vertices a_1<...<a_k with a_i a_(i+1) red for 2<=i<=k-2 and a_1a_(k-1), a_1a_k, a_2a_k red) finds nothing."""
import sys
from math import isqrt
def good(w,n,k):
    R=[[False]*n for _ in range(n)];it=iter(w)
    for a in range(n):
        for b in range(a+1,n):R[a][b]=R[b][a]=next(it)=='1'
    for a in range(n):
        for b in range(a+1,n):
            if not R[a][b] and any(not R[a][c] and not R[b][c] for c in range(b+1,n)):return 'blue triangle'
    for a1 in range(n):                                  # a_1, a_k, a_2, then the path a_2..a_(k-1)
        for ak in range(a1+k-1,n):
            if not R[a1][ak]:continue
            for a2 in range(a1+1,ak):
                if not R[a2][ak]:continue
                dead=set()
                def ext(v,i):                            # v = a_i ; can the path be completed to a_(k-1)<a_k with a_1a_(k-1) red?
                    if i==k-1:return R[a1][v]
                    if (v,i) in dead:return False
                    if any(R[v][u] and ext(u,i+1) for u in range(v+1,ak-(k-2-i))):return True
                    dead.add((v,i));return False
                if ext(a2,2):return 'red T_k'
    return None
if __name__=='__main__':
    tot=bad=0
    for f in sys.argv[1:]:
        L=[w.strip() for w in open(f) if w.strip() and not w.startswith('#')];n=(1+isqrt(1+8*len(L[0])))//2;k=(n+4)//3
        assert n in (3*k-3,3*k-4) and all(len(w)==n*(n-1)//2 for w in L)
        r=[good(w,n,k) for w in L];b=sum(x is not None for x in r);tot+=len(L);bad+=b
        print(f"{f.split('/')[-1]}: k={k} n={n} colourings {len(L)} distinct {len(set(L))} bad {b}",flush=True)
    print('total',tot,'bad',bad);sys.exit(bad>0)
