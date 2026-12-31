import sys
from endT import solveT,need
from endcert import show
pat=sys.argv[1];T={x[:2]:int(x[3:]) for x in sys.argv[2].split(',')}
r,e,t=solveT(pat,int(sys.argv[3]) if len(sys.argv)>3 else need(T),T,50);print(r,round(t,1))
if r=='SAT':show(e)
