"""classes.py n outfile workers tlimit [classfile]: decide r<(F,K3)>n (SAT) or <=n (UNSAT) for each 7-cycle class; witnesses rechecked by brute force"""
import os,tempfile
import sys,itertools,subprocess,ast,time,os
from concurrent.futures import ThreadPoolExecutor
n=int(sys.argv[1]);out=sys.argv[2];W=int(sys.argv[3]);tl=sys.argv[4]
S=tempfile.gettempdir()
cl=[ast.literal_eval(l) for l in open(sys.argv[5] if len(sys.argv)>5 else 'c7classes.txt')]
done=set()
if os.path.exists(out): done={l.split('|')[0] for l in open(out) if 'UNKNOWN' not in l}
import genc
def run(F):
    if str(F) in done:return
    fn=f'{S}/c{abs(hash(str(F)))}_{n}.cnf';E=[(a-1,b-1) for a,b in F]
    c,cls,x=genc.build(7,E,n,genc.symmetric(7,E));open(fn,'w').write(genc.text(c,cls))
    t=time.time();r=subprocess.run([os.environ.get('KISSAT','kissat'),'-q','--time='+tl,fn],capture_output=True,text=True);os.unlink(fn)
    st={10:'SAT',20:'UNSAT'}.get(r.returncode,'UNKNOWN');w=''
    if st=='SAT':
        m={abs(int(t)):int(t)>0 for l in r.stdout.splitlines() if l[:1]=='v' for t in l.split()[1:]}
        w=''.join('01'[m[x[a,b]]] for a in range(n) for b in range(a+1,n)); assert genc.recheck(7,E,n,w)
    with open(out,'a') as f:f.write(f'{F}|{st}|{time.time()-t:.1f}|{w}\n')
with ThreadPoolExecutor(W) as ex:list(ex.map(run,cl))
