import sys,itertools,time
from multiprocessing import Pool
from lazy_end import solve
def job(a):
    p,NF,K=a;t=time.time();r=solve(p,NF,K,tl=60);return p,{True:'SAT',False:'UNSAT',None:'TO'}[r[0]],round(time.time()-t,1)
if __name__=='__main__':
    m=int(sys.argv[1]);NF=int(sys.argv[2]);top=int(sys.argv[3])
    K=[(x,i) for i in range(1,top+1) for x in 'cd']
    with Pool(4) as P:
        d={}
        for r in P.imap_unordered(job,[(''.join(p),NF,K) for p in itertools.product('12',repeat=m)]):d.setdefault(r[1],[]).append(r[0])
    for k,v in d.items():print('m',m,'NF',NF,'K levels<=',top,k,sorted(v),flush=True)
