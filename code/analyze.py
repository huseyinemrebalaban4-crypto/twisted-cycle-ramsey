import sys,itertools,collections,genc,lb
k,n,fn=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
def mat(w):
    it=iter(w);B=[0]*n
    for a in range(n):
        for b in range(a+1,n):
            if next(it)=='0':B[a]|=1<<b;B[b]|=1<<a
    return B
rv=lambda B:tuple(sum(1<<(n-1-j) for j in range(n) if B[n-1-i]>>j&1) for i in range(n))
W=[l.strip() for l in open(fn)]
assert all(genc.recheck(k,genc.T(k),n,w) for w in W[:300])
G={tuple(mat(w)) for w in W};cls={min(g,rv(g)) for g in G}
pc=lambda x:bin(x).count('1')
print('listed',len(W),'reversal classes',len(cls),'symmetric',sum(rv(g)==g for g in cls))
print('blue edges',sorted(collections.Counter(sum(map(pc,g))//2 for g in cls).items()))
print('deg blue v1..vn: min',[min(min(pc(g[i]),pc(g[n-1-i])) for g in cls) for i in range(n)]);print('  max',[max(max(pc(g[i]),pc(g[n-1-i])) for g in cls) for i in range(n)])
full=cls|{rv(g) for g in cls}
cr=[(a+1,b+1) for a in range(n) for b in range(a+1,n) if all(not g[a]>>b&1 for g in full)]
cb=[(a+1,b+1) for a in range(n) for b in range(a+1,n) if all(g[a]>>b&1 for g in full)]
print('always red',cr);print('always blue',cb)
if k>=7:
    V,B=lb.construct(k);c=[sum(1<<j for j in range(n) if B[i][j]) for i in range(n)]
    sup=[g for g in full if all(c[i]&~g[i]==0 for i in range(n))]
    print('construction blue edges',sum(map(pc,c))//2,'maximal extensions in list',len(sup),'equal',tuple(c) in full, 'symmetric',rv(c)==tuple(c))
print('chain/anti: (deg v1 blue,|S|,b,|N_blue(b) in S|,|W|):')
ct=collections.Counter()
for g in full:
    S=[j for j in range(1,n) if not g[0]>>j&1];b=S[-1];w=[j for j in S[:-1] if not g[b]>>j&1]
    ct[pc(g[0]),len(S),b+1,len(S)-1-len(w),len(w)]+=1
print(sorted(ct.items()))
