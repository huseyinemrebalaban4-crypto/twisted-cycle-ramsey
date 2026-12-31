"""validate two-colour encoding on C4 (known 14,10,11: Balko-Cibulka-Kral-Kyncl Prop.17) and monotone cycle vs K3 (3k-3)"""
import genc,itertools
from pysat.solvers import Cadical153
def diag(k,E,n):
    c,cl,x=genc.build(k,E,n);cl=cl[n*(n-1)*(n-2)//6:];N=n*(n-1)//2
    f=lambda l:(-l if abs(l)<=N else (l+c-N if l>0 else l-c+N));return Cadical153(bootstrap_with=cl+[[f(l) for l in q] for q in cl]).solve()
for nm,E in (('monotone C4',[(0,1),(1,2),(2,3),(0,3)]),('12,13,24,34',[(0,1),(0,2),(1,3),(2,3)]),('13,14,23,24',[(0,2),(0,3),(1,2),(1,3)])):
    print(nm,next(n for n in range(5,20) if not diag(4,E,n)))
from small import val
for k in (4,5,6,7): print('M_%d vs K3'%k,val(k,[(i,i+1) for i in range(k-1)]+[(0,k-1)],k,3*k))
for e in ('12,14,25,34,35','12,15,24,34,35','14,15,23,25,34'):
    E=[(int(t[0])-1,int(t[1])-1) for t in e.split(',')];print(e,'r=',next(n for n in range(10,20) if not diag(5,E,n)),flush=True)
