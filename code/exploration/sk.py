"""sk.py: local statement (S_k), l=k-2.  u_1<..<u_(l-2) red path, W = l+4 vertices all greater than u_(l-2), no blue K3, no red T_k, and
(C1) every u_a u_(a+2) blue, or (C2) every u_a u_(a+3) blue. Expect UNSAT."""
import sys,time,enc
from pysat.solvers import Cadical153
def cnf(k,case,W=None,U=None):
    l=k-2;U=U or l-2;W=W or l+4;n=U+W;v,cl,x=enc.build(k,n);cl=list(cl)
    for a in range(U-1):cl.append([x[a,a+1]])
    d=2 if case==1 else 3
    for a in range(U-d):cl.append([-x[a,a+d]])
    return v,cl,x,n
if __name__=='__main__':
    case=int(sys.argv[1])
    for k in map(int,sys.argv[2:]):
        t=time.time();v,cl,x,n=cnf(k,case);r=Cadical153(bootstrap_with=cl).solve();print('S',k,'case',case,'n',n,'SAT' if r else 'UNSAT',f'{time.time()-t:.1f}s',flush=True)
