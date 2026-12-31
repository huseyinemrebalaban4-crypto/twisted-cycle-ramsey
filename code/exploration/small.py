import genc,sys
from pysat.solvers import Cadical153
def val(k,E,lo,hi):
    for n in range(lo,hi):
        c,cl,x=genc.build(k,E,n)
        s=Cadical153(bootstrap_with=cl)
        if not s.solve():return n
        last=n
    return f'>={hi}'
if __name__=='__main__':
    for m in range(4,9):
        P=[(i,i+1) for i in range(m-2)]+[(0,m-1)]
        print(m,'F\'_m: path 1..m-1 + {1,m}:',val(m,P,m,4*m),flush=True)
