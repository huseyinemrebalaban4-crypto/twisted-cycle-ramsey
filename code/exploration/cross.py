import sys,time
from endcert import Enc,show
# pattern 1122, d4=h red to c1,c2,c3,d3
def go(NF,K,tl,extra=()):
    e=Enc('1122',NF,K);i=e.idx
    for x in ('c1','c2','c3','d3'): e.cl.append([e.r[i[x],i['d4']]])
    for a,b,s in extra: e.cl.append([s*e.r[i[a],i[b]]])
    t=time.time();r=e.solve(tl);print(NF,K,extra,r,len(e.covers),f'{time.time()-t:.1f}s',flush=True);return e,r
if __name__=='__main__':
    for K in (['d4'],['c2'],['c2','d4'],['c3','d3','d4'],['c3','d4'],['c4','d4'],['c2','c3','d3'],['c2','c3','d3','d4'],['c4','d4','c2'],['c3','d3','c4','d4']):
        go(12,K,12)
