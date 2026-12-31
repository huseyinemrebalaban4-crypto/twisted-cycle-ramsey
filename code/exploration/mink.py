import sys,itertools,time
from multiprocessing import Pool
from lazy_end import solve
def job(a):
    p,NF,K=a;t=time.time();r=solve(p,NF,[(x[0],int(x[1])) for x in K.split(',')],tl=40);return p,NF,K,{True:'SAT',False:'UNSAT',None:'TO'}[r[0]],round(time.time()-t,1)
if __name__=='__main__':
    J=[tuple([x.split(':')[0],int(x.split(':')[1]),x.split(':')[2]]) for x in sys.argv[1:]]
    with Pool(3) as P:
        for r in P.imap(job,J): print(*r,flush=True)
