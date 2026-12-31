import sys, itertools, functools
def construct(k):
    l=k-2;p=l//2;u=(l-1)//2;q=l+p
    V=[('L',0),('L',1)]+[(i,s) for i in range(1,q+1) for s in (0,1)]+[('R',0),('R',1)]
    if l%2==0: V.remove((q,0))
    def blue(x,y):
        if x[0]=='L':
            if y[0]=='L':return False
            if y[0]=='R':return True
            return x[1]==y[1] and y[0]>=l-1+x[1]
        if y[0]=='R':
            if x[0]=='R':return False
            return x[1]==y[1] and x[0]<=p+1+y[1]
        i,s=x;j,t=y
        if s==t:return j-i>=l
        if s==0:return j-i<=p
        return i<j and j-i<=u
    n=len(V)
    B=[[False]*n for _ in range(n)]
    for a in range(n):
        for b in range(a+1,n): B[a][b]=B[b][a]=blue(V[a],V[b])
    return V,B
def bluetri(B):
    n=len(B);N=[sum(1<<j for j in range(n) if B[i][j]) for i in range(n)]
    return any(B[i][j] and N[i]&N[j] for i in range(n) for j in range(i))
def hasT(B,k):
    """poly check: for each a2, sets of ends of red increasing paths with k-2 vertices"""
    n=len(B);R=[sum(1<<j for j in range(i+1,n) if not B[i][j]) for i in range(n)]
    for s in range(1,n):
        E=1<<s
        for _ in range(k-3):
            F=0
            for v in range(n):
                if E>>v&1:F|=R[v]
            E=F
        for v in range(n):
            if E>>v&1:
                hi=R[s]>>(v+1)<<(v+1)
                if hi and any(R[a]>>v&1 and R[a]&hi for a in range(s)):return True
    return False
def hasT_brute(B,k):
    n=len(B);r=lambda a,b:not B[a][b]
    for c in itertools.combinations(range(n),k):
        if r(c[0],c[-1]) and r(c[0],c[-2]) and r(c[1],c[-1]) and all(r(c[i],c[i+1]) for i in range(1,k-2)):return True
    return False
if __name__=='__main__':
    bad=[]
    for k in range(5,41):
        V,B=construct(k)
        res=(len(V)==3*k-3,bluetri(B),hasT(B,k))
        if res!=(True,False,False):bad.append((k,res))
    print('polynomial check k=5..40; failures:',bad)
    for k in (7,8): 
        V,B=construct(k);print(k,len(V),'brute T:',hasT_brute(B,k),'tri:',any(B[a][b] and B[b][c] and B[a][c] for a,b,c in itertools.combinations(range(len(B)),3)))
