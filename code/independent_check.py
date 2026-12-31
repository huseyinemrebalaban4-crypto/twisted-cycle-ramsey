#!/usr/bin/env python3
"""
Independent check of the computer-assisted parts of
"The ordered Ramsey number of a twisted cycle versus a triangle".

Second encoding, written separately from the paper's Section 7.1 encoding.
It uses only path variables P[s,t,L] ("there is a red increasing path from s
to t with exactly L vertices"), forced upward, and excludes every copy
x < s < t < y with xt, xy, sy red and P[s,t,l] true (l = k-2). The variables
P are only forced to be true when a path exists, so the formula is
satisfiable exactly when a good colouring exists (same argument as in
Section 7.1 of the paper).

Usage (needs: pip install python-sat):
  python3 independent_check.py values            # r(T_k,K3) for k = 5, 6, 7 (n = r-1 SAT, n = r UNSAT)
  python3 independent_check.py sk 7 26           # local statements S^1_k, S^2_k for 7 <= k <= 26
  python3 independent_check.py full 9 25         # is there a good colouring for k = 9 on 25 vertices?

Expected output of the paper's claims:
  values : T_5 11 SAT 12 UNSAT, T_6 14 SAT 15 UNSAT, T_7 18 SAT 19 UNSAT
  sk     : k = 7, 8 both SAT; k = 9 S^1 UNSAT, S^2 SAT; 10 <= k <= 26 both UNSAT
  full 9 24 -> SAT, full 9 25 -> UNSAT (about 12 minutes with CaDiCaL 1.5.3)
No certificates are produced; the DRAT-checked computations are in the main package.
"""
import itertools, sys, time
from pysat.solvers import Cadical153


def build(n, l, S=None):
    """CNF on vertices 0..n-1: no blue triangle, no red T_k with k = l+2.
    S in {None, 'S1', 'S2'} adds the hypotheses of the local statement
    (path u_1..u_{l-1} = vertices 0..l-2, then l+4 further vertices)."""
    cnt = [0]
    def nv():
        cnt[0] += 1
        return cnt[0]
    e = {(i, j): nv() for i in range(n) for j in range(i + 1, n)}   # true = red
    cls = [[e[(a, b)], e[(a, c)], e[(b, c)]] for a, b, c in itertools.combinations(range(n), 3)]
    P = {}
    for s in range(n):
        for t in range(s + 1, n):
            P[(s, t, 2)] = nv()
            cls.append([-e[(s, t)], P[(s, t, 2)]])
    for L in range(3, l + 1):
        for s in range(n):
            for t in range(s + L - 1, n):
                P[(s, t, L)] = nv()
                for w in range(s + L - 2, t):
                    cls.append([-P[(s, w, L - 1)], -e[(w, t)], P[(s, t, L)]])
    for x in range(n):
        for s in range(x + 1, n):
            for t in range(s + l - 1, n):
                for y in range(t + 1, n):
                    cls.append([-e[(x, t)], -e[(x, y)], -e[(s, y)], -P[(s, t, l)]])
    if S:
        for a in range(l - 2):
            cls.append([e[(a, a + 1)]])                       # red path u_1..u_{l-1}
        if S == 'S1':
            for a in range(l - 3):
                cls.append([-e[(a, a + 2)]])                  # all u_a u_{a+2} blue
        else:
            for a in range(l - 4):
                cls.append([-e[(a, a + 3)]])                  # all u_a u_{a+3} blue
            for a in range(l - 3):
                for b in range(a + 2, l - 3):
                    cls.append([-e[(a, a + 2)], -e[(b, b + 2)]])  # no two separated red short chords
    return cls


def solve(cls):
    s = Cadical153(bootstrap_with=cls)
    t = time.time()
    ok = s.solve()
    s.delete()
    return ok, time.time() - t


def main():
    if len(sys.argv) < 2:
        print(__doc__); return
    cmd = sys.argv[1]
    if cmd == 'values':
        for k, r in ((5, 12), (6, 15), (7, 19)):
            l = k - 2
            a, _ = solve(build(r - 1, l))
            b, tb = solve(build(r, l))
            print(f"T_{k}: n={r-1} {'SAT' if a else 'UNSAT'}, n={r} {'SAT' if b else 'UNSAT'} ({tb:.1f}s)", flush=True)
    elif cmd == 'sk':
        k0, k1 = int(sys.argv[2]), int(sys.argv[3])
        for k in range(k0, k1 + 1):
            l = k - 2
            out = []
            for c in ('S1', 'S2'):
                ok, dt = solve(build(2 * l + 3, l, c))
                out.append(f"{c}: {'SAT' if ok else 'UNSAT'} ({dt:.1f}s)")
            print(f"k={k:2d}, {2*l+3} vertices: " + " | ".join(out), flush=True)
    elif cmd == 'full':
        k, n = int(sys.argv[2]), int(sys.argv[3])
        ok, dt = solve(build(n, k - 2))
        print(f"k={k}, n={n}: {'SAT (good colouring exists)' if ok else 'UNSAT (no good colouring)'} ({dt:.0f}s)")
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
