"""enumk.py k n limit out: enumerate colourings (no red T_k, no blue K3) with blue graph MAXIMAL triangle-free, modulo reversal (lex-leader)"""
import sys,time
from pysat.solvers import Cadical153,Glucose4
import enc,genc
k,n,lim,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
v,cl,x=enc.build(k,n,sym=True,maxi=True)
s=Glucose4(bootstrap_with=cl);E=genc.T(k);pairs=[(a,b) for a in range(n) for b in range(a+1,n)]
f=open(out,'w');c=0;t=time.time();ended=False
while c<lim:
    if not s.solve(): ended=True;break
    m=set(l for l in s.get_model()[:len(pairs)] if l>0)
    w=''.join('01'[x[p] in m] for p in pairs);f.write(w+'\n');f.flush();c+=1
    # maximal triangle-free blue graphs are an antichain: block all supersets of this blue set
    s.add_clause([x[p] for p in pairs if x[p] not in m])
print('count',c,'complete' if ended else 'NOT complete',f'{time.time()-t:.0f}s')
