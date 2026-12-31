"""independent recount of all F witnesses (numpy, all 7-subsets) + summary"""
import ast,itertools,numpy as np,collections
seen={}
for l in open('logs/c7_exact.txt'):
    F,r,s,t,w=l.rstrip('\n').split('|')
    assert F not in seen or seen[F][0]==r; seen[F]=(r,s,t,w)
allc=[l.strip() for l in open('c7classes.txt')];print('classes',len(allc),'done',len(seen),'missing',len(set(allc)-set(seen)))
C={n:np.array(list(itertools.combinations(range(n),7))) for n in range(13,20)};bad=0
for F,(r,s,t,w) in seen.items():
    n=int(r)-1;R=np.zeros((n,n),bool);iu=np.triu_indices(n,1);R[iu]=[c=='1' for c in w];assert len(w)==n*(n-1)//2
    ok=np.ones(len(C[n]),bool)
    for a,b in ast.literal_eval(F): ok&=R[C[n][:,a-1],C[n][:,b-1]]
    B=~R&np.triu(np.ones((n,n),bool),1);B=B|B.T
    bad+=ok.any() or np.trace(np.linalg.matrix_power(B.astype(int),3))!=0
print('bad witnesses',bad);print(sorted(collections.Counter((v[0],v[1]) for v in seen.values()).items()))
for F,v in seen.items():
    if int(v[0])>=18:print(F,v[:3])
