"""construction_check.py [k0 k1] : the colouring of Section 3 (lb.construct) for k0<=k<=k1 (default 7..40).
Two separate tests for a red T_k: lb.hasT (bit sets) and verify_witnesses.good (backtracking from the definition)."""
import sys,lb
from verify_witnesses import good
k0,k1=map(int,sys.argv[1:3]) if len(sys.argv)>2 else (7,40);bad=0
for k in range(k0,k1+1):
    V,B=lb.construct(k);n=len(V);w=''.join('0' if B[a][b] else '1' for a in range(n) for b in range(a+1,n))
    r=(n==3*k-3,lb.bluetri(B),lb.hasT(B,k),good(w,n,k));ok=r==(True,False,False,None);bad+=not ok
    print(f"k={k} vertices {n} (3k-3={3*k-3}) blue edges {w.count('0')} blue triangle: {'yes' if r[1] else 'no'} red T_k: {'yes' if r[2] else 'no'} second test: {r[3] or 'good'} -> {'OK' if ok else 'FAIL'}",flush=True)
print('failures',bad);sys.exit(bad>0)
