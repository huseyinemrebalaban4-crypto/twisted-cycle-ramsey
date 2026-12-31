"""python3 enc.py k n out.cnf [sym] [max] [direct]
var x(a,b) true = red. Vertices 0..n-1."""
import sys, itertools
def build(k,n,sym=False,maxi=False,direct=False):
    cnt=[0];cl=[]
    def nv(): cnt[0]+=1;return cnt[0]
    x={}
    for a in range(n):
        for b in range(a+1,n): x[a,b]=x[b,a]=nv()
    for a,b,c in itertools.combinations(range(n),3): cl.append([x[a,b],x[b,c],x[a,c]])
    if direct:
        for c in itertools.combinations(range(n),k):
            cl.append([-x[c[i],c[i+1]] for i in range(1,k-2)]+[-x[c[0],c[-2]],-x[c[0],c[-1]],-x[c[1],c[-1]]])
    else:
        # c[s,v,w]: exists a<s with red av, aw : a-> (s) prefix-monotone aux, s<v<w
        pre={}
        for v in range(n):
            for w in range(v+1,n):
                p=None
                for s in range(1,v):
                    q=nv(); cl.append([-x[s-1,v],-x[s-1,w],q])
                    if p: cl.append([-p,q])
                    p=q; pre[s,v,w]=q
        for s in range(1,n):
            # P[j][v]: red increasing path s..v with exactly j vertices
            P={}
            for v in range(s+1,n): P[2,v]=x[s,v]
            for j in range(3,k-1):
                for v in range(s+j-1,n):
                    P[j,v]=nv()
                    for u in range(s+j-2,v): cl.append([-P[j-1,u],-x[u,v],P[j,v]])
            for v in range(s+k-3,n):
                for w in range(v+1,n): cl.append([-P[k-2,v],-x[s,w],-pre[s,v,w]])
    if maxi:
        for a in range(n):
            for b in range(a+1,n):
                ts=[]
                for c in range(n):
                    if c in(a,b):continue
                    t=nv();ts.append(t);cl.append([-t,-x[a,c]]);cl.append([-t,-x[b,c]])
                cl.append([-x[a,b]]+ts)
    if sym:
        # lex: (x[0,1],x[0,2],..,x[0,n-2]) <= (x[n-1,n-2],...,x[n-1,1]) ; e=equal so far
        e=None
        for i in range(1,n-1):
            A=x[0,i];B=x[n-1,n-1-i];pr=[-e] if e else []
            cl.append(pr+[-A,B])
            if i<n-2:
                f=nv(); cl.append(pr+[A,B,f]); cl.append(pr+[-A,-B,f]); e=f
    return cnt[0],cl,x
def write(fn,nvv,cl):
    with open(fn,'w') as f:
        f.write(f'p cnf {nvv} {len(cl)}\n'); f.write('\n'.join(' '.join(map(str,c))+' 0' for c in cl)+'\n')
if __name__=='__main__':
    k,n,fn=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    v,c,_=build(k,n,'sym' in sys.argv,'max' in sys.argv,'direct' in sys.argv); write(fn,v,c); print(fn,v,len(c))
