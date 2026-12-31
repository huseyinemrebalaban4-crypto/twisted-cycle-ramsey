"""s9.py: k=9 (l=7) without the big certificate. By Lemma 17: Case 1 -> (S_9),(C1) [UNSAT]. Case 2: |Left|+|Right| = 2l+8 = 22, so
 (a) one side has >= 12 vertices: (S_9),(C2) with |W|=12, or (b) |Left|=|Right|=11: two-sided problem on all 25 vertices.
usage: s9.py one W k | s9.py two k | s9.py cnf two k file"""
import sys,time,enc,itertools
from sk2 import cnf
def two(k,Lsz,Rsz):
    """Case 2: vertices 0..n-1; Left = first Lsz, Mid = q_4..q_(l-1) (consecutive), Right = last Rsz. q_1,q_2,q_3 in Left, q_l,q_(l+1),q_(l+2) in Right (positions chosen by the solver)."""
    l=k-2;n=Lsz+(l-4)+Rsz;v,cl,x=enc.build(k,n);cl=list(cl);cnt=[v]
    def nv():cnt[0]+=1;return cnt[0]
    N=l+2;Q={}
    for i in range(1,N+1):
        dom=range(Lsz) if i<=3 else [Lsz+i-4] if i<=l-1 else range(Lsz+l-4,n)
        Q[i]={w:nv() for w in dom}
        cl.append(list(Q[i].values()))
        for a,b in itertools.combinations(Q[i].values(),2):cl.append([-a,-b])
    S2={a:nv() for a in range(1,N-1)}                                       # S2[a]: chord q_a q_(a+2) red
    for i in range(1,N+1):
        for d in (1,2,3):
            if i+d>N:continue
            for a,A in Q[i].items():
                for b,Bv in Q[i+d].items():
                    if a>=b:cl.append([-A,-Bv]);continue
                    if d==1:cl.append([-A,-Bv,x[a,b]])
                    if d==3:cl.append([-A,-Bv,-x[a,b]])
                    if d==2:cl.append([-A,-Bv,-x[a,b],S2[i]])
    for a in S2:
        for b in S2:
            if b>=a+2:cl.append([-S2[a],-S2[b]])
    return cnt[0],cl,x,n
if __name__=='__main__':
    from pysat.solvers import Cadical153
    t=time.time()
    if sys.argv[1]=='one':v,cl,x,n=cnf(int(sys.argv[3]),2,int(sys.argv[2]))
    elif sys.argv[1]=='two':v,cl,x,n=two(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))
    elif sys.argv[1]=='cnf1':v,cl,x,n=cnf(int(sys.argv[3]),2,int(sys.argv[2]));enc.write(sys.argv[4],v,cl);sys.exit()
    elif sys.argv[1]=='cnf2':v,cl,x,n=two(int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]));enc.write(sys.argv[5],v,cl);sys.exit()
    print(sys.argv[1:],'n',n,'SAT' if Cadical153(bootstrap_with=cl).solve() else 'UNSAT',f'{time.time()-t:.1f}s')
