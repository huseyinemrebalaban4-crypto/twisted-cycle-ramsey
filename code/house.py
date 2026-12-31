"""diagonal ordered Ramsey: python3 house.py n secs seed [edges] -> kissat --sat; witness rechecked in both colours"""
import os,tempfile
import sys,itertools,subprocess,genc
n,tl,seed=int(sys.argv[1]),sys.argv[2],sys.argv[3]
es=sys.argv[4] if len(sys.argv)>4 else '12,13,23,25,34,45'
E=[(int(e[0])-1,int(e[1])-1) for e in es.split(',')]
c,cl,x=genc.build(5,E,n);nt=n*(n-1)*(n-2)//6;cl=cl[nt:];N=n*(n-1)//2
flip=lambda l:(-l if abs(l)<=N else (l+(c-N) if l>0 else l-(c-N)))
cl=cl+[[flip(l) for l in q] for q in cl];tot=c+(c-N)
fn=f'{tempfile.gettempdir()}/h{n}_{seed}.cnf';open(fn,'w').write(genc.text(tot,cl))
r=subprocess.run([os.environ.get('KISSAT','kissat'),'-q','--sat','--time='+tl,'--seed='+seed,fn],capture_output=True,text=True)
print(es,n,'seed',seed,{10:'SAT',20:'UNSAT'}.get(r.returncode,'UNKNOWN'))
if r.returncode==10:
    m={abs(int(t)):int(t)>0 for l in r.stdout.splitlines() if l[:1]=='v' for t in l.split()[1:]}
    M=[[0]*n for _ in range(n)]
    for a in range(n):
        for b in range(a+1,n): M[a][b]=M[b][a]=int(m[x[a,b]])
    ok=not any(len({M[s[a]][s[b]] for a,b in E})==1 for s in itertools.combinations(range(n),5))
    w=''.join(str(M[a][b]) for a in range(n) for b in range(a+1,n));print('recheck',ok,w)
