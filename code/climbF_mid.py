"""exact r<(F,K3) for each 7-cycle class: climb n until UNSAT (Kissat). Witness at r-1 rechecked by brute force."""
import os,tempfile
import sys,subprocess,ast,time,os,genc
from concurrent.futures import ThreadPoolExecutor
W=int(sys.argv[1]);S=tempfile.gettempdir();out='logs/c7_exact.txt'
cl=[l.strip() for l in open('c7classes.txt')];done={l.split('|')[0] for l in open(out)} if os.path.exists(out) else set()
def run(a):
    i,F=a
    if any(l.split('|')[0]==F for l in open(out)):return
    E=[(a-1,b-1) for a,b in ast.literal_eval(F)];w='';sy=genc.symmetric(7,E)
    for n in range(13,30):
        c,cls,x=genc.build(7,E,n,sy);fn=f'{S}/m{i}.cnf';open(fn,'w').write(genc.text(c,cls));t=time.time()
        r=subprocess.run([os.environ.get('KISSAT','kissat'),'-q','--time=3000',fn],capture_output=True,text=True)
        if r.returncode!=10:break
        m={abs(int(t)):int(t)>0 for l in r.stdout.splitlines() if l[:1]=='v' for t in l.split()[1:]}
        w=''.join('01'[m[x[a,b]]] for a in range(n) for b in range(a+1,n));assert genc.recheck(7,E,n,w)
    os.unlink(fn);v=n if r.returncode==20 else f'>={n} (timeout)'
    open(out,'a').write(f'{F}|{v}|sym={int(sy)}|{time.time()-t:.1f}s|{w}\n')
with ThreadPoolExecutor(W) as ex:list(ex.map(run,(lambda q:q[len(q)//2:]+q[:len(q)//2])([t for t in enumerate(cl) if t[1] not in done])))
print('DONE')
