"""sk2.py: local statement (S_k), l=k-2 >= 6.  u_1<..<u_(l-1) red path, W = l+4 vertices all greater than u_(l-1), no blue K3, no red T_k, and
(C1) every u_a u_(a+2) is blue, or
(C2) every u_a u_(a+3) is blue and no two red chords u_a u_(a+2), u_b u_(b+2) with b>=a+2.       Expect UNSAT.
usage: sk2.py case k...   |  sk2.py cnf case k file"""
import sys,time,enc
def cnf(k,case,W=None):
    l=k-2;U=l-1;W=W or l+4;n=U+W;v,cl,x=enc.build(k,n);cl=list(cl)
    for a in range(U-1):cl.append([x[a,a+1]])
    d=2 if case==1 else 3
    for a in range(U-d):cl.append([-x[a,a+d]])
    if case==2:
        for a in range(U-2):
            for b in range(a+2,U-2):cl.append([-x[a,a+2],-x[b,b+2]])
    return v,cl,x,n
if __name__=='__main__':
    if sys.argv[1]=='cnf':
        v,cl,x,n=cnf(int(sys.argv[3]),int(sys.argv[2]));enc.write(sys.argv[4],v,cl);sys.exit()
    from pysat.solvers import Cadical153
    case=int(sys.argv[1])
    for k in map(int,sys.argv[2:]):
        t=time.time();v,cl,x,n=cnf(k,case);r=Cadical153(bootstrap_with=cl).solve();print('S',k,'case',case,'n',n,'SAT' if r else 'UNSAT',f'{time.time()-t:.1f}s',flush=True)
