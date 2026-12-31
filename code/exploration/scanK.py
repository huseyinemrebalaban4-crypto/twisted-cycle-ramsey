"""scanK.py pat size tl : all base sets K of given size, T=6, NF=complete bound"""
import sys,itertools
from multiprocessing import Pool
from endT import job
if __name__=='__main__':
    pat,sz,tl=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);np=int(sys.argv[4]) if len(sys.argv)>4 else 3
    V=[f'{x}{i+1}' for i,ch in enumerate(pat) for x in ('cd' if ch=='2' else 'c')]
    J=[(pat,{v:6 for v in K},tl,0) for K in itertools.combinations(V,sz)]
    out={}
    with Pool(np) as P:
        for p,T,NF,r,c,t in P.imap_unordered(job,J):out.setdefault(r,[]).append(','.join(T)+f'({NF},{t}s)')
    for r in out:print(pat,sz,r,len(out[r]),' '.join(sorted(out[r])) if r!='SAT' else '',flush=True)
