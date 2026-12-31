"""paper_check.py: Phi_k(n) and S^i_k written from scratch, only from the text of paper/paper.tex (Section 7.1 and Definition 5.4)."""
import itertools
from pysat.solvers import Cadical153
def Phi(k,n):
    l=k-2;c=itertools.count(1);X={};P={};C={};cl=[]
    for i in range(1,n+1):
        for j in range(i+1,n+1):X[i,j]=next(c)
    for h,i,j in itertools.combinations(range(1,n+1),3):cl.append([X[h,i],X[i,j],X[h,j]])
    for s in range(1,n+1):
        for v in range(s+1,n+1):
            P[s,2,v]=X[s,v]
            for j in range(3,l+1):P[s,j,v]=next(c)
        for v,w in itertools.combinations(range(s+1,n+1),2):
            C[s,v,w]=next(c)
            for j in range(3,l+1):cl.append([-P[s,j-1,v],-X[v,w],P[s,j,w]])
            if s>1:cl.append([-X[s-1,v],-X[s-1,w],C[s,v,w]]);cl.append([-C[s-1,v,w],C[s,v,w]])
            cl.append([-P[s,l,v],-X[s,w],-C[s,v,w]])
    return X,cl
def S(k,i):
    l=k-2;X,cl=Phi(k,2*l+3)
    cl+=[[X[a,a+1]] for a in range(1,l-1)]+[[-X[a,a+i+1]] for a in range(1,l-1-i)]
    if i==2:cl+=[[-X[a,a+2],-X[b,b+2]] for a in range(1,l-2) for b in range(a+2,l-2)]
    return cl
if __name__=='__main__':
    for k,n in((5,11),(5,12),(6,14),(6,15),(7,18)):print('Phi',k,n,'SAT' if Cadical153(bootstrap_with=Phi(k,n)[1]).solve() else 'UNSAT')
    for k in range(7,23):print('S',k,['SAT' if Cadical153(bootstrap_with=S(k,i)).solve() else 'UNSAT' for i in(1,2)],flush=True)
