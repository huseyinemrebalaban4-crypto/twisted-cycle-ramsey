import sys,itertools,time
from multiprocessing import Pool
from endlemma import solve
def job(a):
    p,NF,K=a;t=time.time();r=solve(p,NF,[(x[0],int(x[1])) for x in K.split(',')]);return p,NF,K,r,round(time.time()-t,1)
if __name__=='__main__':
    m=int(sys.argv[1]);NFs=[int(x) for x in sys.argv[2].split(',')];K=sys.argv[3]
    J=[(''.join(p),NF,K) for NF in NFs for p in itertools.product('12',repeat=m)]
    with Pool(3) as P:
        res={}
        for p,NF,KK,r,t in P.imap_unordered(job,J): res[NF,p]=(r,t)
    for NF in NFs: print('NF',NF,'SAT patterns:',[p for (N,p),v in sorted(res.items()) if N==NF and v[0]],'max time',max(v[1] for (N,p),v in res.items() if N==NF))
