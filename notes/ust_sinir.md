# Üst sınır ispatları: r<(T_k,K3)

Bu dosya `ispatlar.md` §3'ün yerine geçer. Her lemma ayrı yazıldı.

## 0. Notation

- V = {1,...,n}, every pair red or blue, no blue triangle. For a < b, "a -> b" means that ab is red.
- "Red path" = red increasing path. Its size is its number of vertices.
- N_b(v) = blue neighbourhood of v.
- **Form of T_k.** T_k has edges {i,i+1} (2 <= i <= k-2), {1,k-1}, {1,k}, {2,k}. So a red T_k is exactly:
  x < s < t < y with xt, xy, sy red, and a red path from s to t of size k-2. (Vertex 1 = x, 2 = s, k-1 = t, k = y. The colour of xs does not matter.)

# Bölüm 1. r<(T_k,K3) <= 3k + sqrt(4k-3) for k >= 37  [KANITLANDI]

**Lemma 1 (blue neighbourhoods).** N_b(v) is a red clique. If there is no red T_k, every red clique has <= k-1 vertices; in particular |N_b(v)| <= k-1.

Proof. Two vertices of N_b(v) joined in blue would form a blue triangle with v. k vertices of a red clique contain every ordered graph on k vertices. QED

**Lemma 2 (segments of 7).** Let p_1 < ... < p_7 be a red path. One of these holds:
- (I) some p_a p_(a+2) is red;
- (IIa) no such edge is red, and some p_a p_(a+3) is red;
- (IIb) all p_a p_(a+2) and all p_a p_(a+3) are blue.

Keeping p_1 and p_7, one can delete exactly 1 vertex in case (I), exactly 2 and also exactly 3 in case (IIa), and exactly 3, 4 and 5 in case (IIb).

Proof. (I): skip p_(a+1). In both cases (II), p_1 p_3 and p_3 p_5 are blue, so p_1 p_5 is red: skip p_2,p_3,p_4 (3 vertices).
(IIa): skip p_(a+1), p_(a+2) (2 vertices).
(IIb): p_1 p_4 and p_4 p_6 are blue, so p_1 p_6 is red (skip 4). p_1 p_4 and p_4 p_7 are blue, so p_1 p_7 is red (skip 5). QED

**Lemma 3 (removal).** Let p_1 < ... < p_37 be a red path. For each j in {3,4,5} one can delete exactly j inner vertices so that the rest is a red path from p_1 to p_37.

Proof. Cut the path into 6 segments of 7 vertices, consecutive segments sharing one endpoint (6*6+1 = 37). Deletions in different segments are independent.
- At least 5 segments of case (I): delete one vertex in j of them.
- Otherwise at least 2 segments are of case (II). j = 3: use one of them.
  j = 4: if one is (IIb), delete 4 there; if not, two are (IIa): 2+2.
  j = 5: if one is (IIb), delete 5 there; if not, two are (IIa): 2+3. QED

**Lemma 4 (long path).** Let k >= 37 and x < s < t < y with xt, xy, sy red. If there is a red path from s to t of size >= k+1, there is a red T_k.

Proof. Let the path be p_1 = s, ..., p_M = t, M >= k+1, and let m >= k+1 be minimal with x p_m red (m exists, since x p_M is red).
- m = k+1 or k+2: take Q = p_1,...,p_m, of size k+1 or k+2.
- m >= k+3: p_(k+1),...,p_(m-1) are blue to x, so they form a red clique, and p_(k+1) p_(m-1) is red. Take Q = p_1,...,p_(k+1),p_(m-1),p_m, of size k+3.

Q is a red path from s to p_m with p_m <= t < y, x p_m red, and it begins with p_1,...,p_37. By Lemma 3 delete exactly 3, 4 or 5 inner vertices of p_1,...,p_37.
The result is a red path from s to p_m of size k-2. With x and y it is a red T_k. QED

**Definition.** For a vertex c and v > c let h_c(v) be the size of a longest red path from c to v (0 if there is none). Put h_c(c) = 1 and h_c(v) = 0 for v < c.

**Lemma 5 (height classes).** For j >= 1 the class {v : h_c(v) = j} has at most 2 vertices; for j = 1 it is {c}.

Proof. If u < v are in one class and uv is red, then h_c(v) >= h_c(u)+1, a contradiction. So the class is a blue clique. QED

From now on: no blue triangle, no red T_k, k >= 37. Let x_i be the i-th vertex, h_i = h_(x_i), D = n - 3(k-1), and split the n-i vertices after x_i:
- L_i = {v > x_i : 1 <= h_i(v) <= k}, U_i = {v > x_i : h_i(v) = 0}, H_i = {v : h_i(v) >= k+1}, A_i = {v in H_i : x_i v red}.

**Lemma 6 (large A_i).** |A_i| >= D - i.

Proof. |L_i| <= 2(k-1) by Lemma 5 (heights 2,...,k). Every vertex of U_i is blue to x_i, since a red edge gives h_i >= 2. So (U_i u H_i) \ A_i is contained in N_b(x_i)
and has <= k-1 vertices (Lemma 1). Hence |A_i| >= n - i - 2(k-1) - (k-1) = D - i. QED

**Lemma 7 (almost disjoint).** If i < j, at most one vertex of H_j is red to both x_i and x_j. In particular at most one vertex of A_j is red to x_i.

Proof. Let t < y be two such vertices. Then x = x_i < s = x_j < t < y, the pairs xt, xy, sy are red, and h_j(t) >= k+1. Lemma 4 gives a red T_k. QED

**Lemma 8 (counting).** For every m with 2 <= m <= n: (m-1)(D-1-m) <= k-1.

Proof. Let 2 <= i <= m. In A_i at most 1 vertex is red to x_1, and for each j with 2 <= j < i at most 1 vertex lies in A_j (it would be red to x_j) (Lemma 7).
So A_i contains at least (D-i) - 1 - (i-2) = D-2i+1 vertices that are blue to x_1 and lie in none of A_2,...,A_(i-1).
Summing, |N_b(x_1)| >= sum_(i=2..m) (D-2i+1) = (m-1)(D-1-m). Use Lemma 1. QED

**Theorem 1.** For k >= 37: r<(T_k,K3) <= 3k + sqrt(4k-3).

Proof. If D <= 4, then n <= 3k+1 <= 3k-1+sqrt(4k-3). If D >= 5, put m = floor(D/2) in Lemma 8. The factors m-1 and D-1-m have sum D-2 and differ by D-2m, which is 0 or 1,
so their product is floor((D-2)^2/4) <= k-1. Hence (D-2)^2 <= 4(k-1)+1 and n = 3(k-1)+D <= 3k-1+sqrt(4k-3).
So a colouring without red T_k and blue K3 has at most 3k-1+sqrt(4k-3) vertices. QED

Remark (computer-assisted). A SAT run (`lemma_check.py`, no certificate kept) shows that 13 vertices are enough in Lemma 3. With that, Lemma 4 and Theorem 1 hold for k >= 13.

# Bölüm 2. r<(T_k,K3) = 3k-2 for every k >= 7

Status: k >= 23 upper bound proved by hand below. 10 <= k <= 22: the same proof, but one local statement (S_k) is checked by SAT with a verified DRAT certificate.
k = 7, 8, 9: the whole upper bound is a SAT computation (for k = 9, Lemma 20 is a second route that also needs SAT; the paper does not use it). All DRAT certificates are verified, and none of them uses symmetry breaking. Lower bound: proved for all k >= 7 (`ispatlar.md` §1).

If a larger good colouring existed, its restriction to the first 3k-2 vertices would also be good, so it is enough to exclude n = 3k-2.
Throughout l = k-2, and K_n is coloured with **no blue triangle, no red T_k and n = 3l+4 = 3k-2**. We derive a contradiction. For a vertex s:
- Low_s = {v : 1 <= h_s(v) <= l-1}, H_s = {v : h_s(v) >= l}, A_s = {v in H_s : sv red}, I(s) = {v < s : vs red}.
- By Lemma 5, |Low_s| <= 1 + 2(l-2) = 2l-3. By Lemma 1, a red clique has <= l+1 vertices.

**Property (E).** There are no x < s < t < y with xt, xy, sy red and h_s(t) >= l.

(The difficulty: h_s(t) >= l gives a path of size AT LEAST l, while T_k needs size EXACTLY l. (E) is proved in 2.2.)

## 2.1. (E) implies the theorem

**Lemma 9 (basic count).** For every vertex s: n <= 3l-2 + |I(s)| + |A_s|.

Proof. Every vertex outside Low_s, I(s), A_s is blue to s: if v < s, because v is not in I(s); if v > s and h_s(v) = 0, because a red edge gives h_s(v) >= 2;
if v is in H_s \ A_s, by definition. So there are <= l+1 such vertices, and n <= (2l-3) + |I(s)| + |A_s| + (l+1). QED

**Lemma 10 (blue pair before s).** Assume (E). If a, b < s and ab is blue, then |A_s| <= 2 and |I(s)| >= 4.

Proof. Every v in A_s is red to a or to b. If t < y in A_s were both red to a, then x = a < s < t < y with xt, xy, sy red and h_s(t) >= l, against (E). The same holds for b.
So |A_s| <= 2, and Lemma 9 gives 3l+4 <= 3l + |I(s)|. QED

**Lemma 11 (first three vertices).** Assume (E). The first three vertices x_1, x_2, x_3 form a red triangle.

Proof. If two of them were joined in blue, Lemma 10 for s = x_4 would give |I(x_4)| >= 4, but only 3 vertices precede x_4. QED

**Lemma 12 (unreachable vertices).** Assume (E). Z = {v > x_3 : h_(x_3)(v) = 0} has at most one vertex.

Proof. Let z_1 < z_2 be the two smallest vertices of Z. If u < z_2 and u z_2 is red, then u != x_3 and u is not reachable from x_3 (otherwise z_2 would be reachable), so u is x_1, x_2 or z_1.
Hence |I(z_2)| <= 3. But x_3 z_1 is blue and x_3 < z_1 < z_2, so Lemma 10 gives |I(z_2)| >= 4, a contradiction. QED

**Lemma 13 (two exceptions).** Assume (E). Let H = H_(x_3) and let F be the set of vertices of H that are red to at least two of x_1, x_2, x_3. Then |F| <= 2, and H \ F is a red clique.

Proof. Let m_1 (m_2) be the smallest vertex of H that is red to x_1 (to x_2), if there is one. Suppose y in H is red to x_1 and to x_j, j in {2,3}, and y != m_1. Then m_1 < y, and
x = x_1 < s = x_j < t = m_1 < y with xt, xy, sy red and h_s(t) >= l (for j = 2 note h_(x_2)(t) >= h_(x_3)(t)+1, since x_2 x_3 is red), against (E). So y = m_1.
In the same way a vertex of H that is red to x_2 and x_3 is m_2. So F is contained in {m_1, m_2}.
Each vertex of H \ F is blue to at least two of x_1, x_2, x_3. So any two of them have a common blue neighbour, and are joined in red. QED

**Theorem 2 (conditional form).** If (E) holds, there is no such colouring; that is, r<(T_k,K3) <= 3k-2.

Proof. V is the union of Low_(x_3), {x_1,x_2}, Z, F and H \ F. So n <= (2l-3) + 2 + 1 + 2 + (l+1) = 3l+3 < n. QED

## 2.2. Proof of (E)

Suppose (E) fails: x < s < t < y, xt, xy, sy red, h_s(t) >= l. Fix x, s, y and choose t minimal. Let M = h_s(t) and let p_1 = s, ..., p_M = t be a longest red path.
Then h_s(p_i) = i. By minimality of t, x p_i is blue for l <= i < M, so p_l,...,p_(M-1) is a red clique.
(*) There is no red path from s to t of size exactly l: with x and y it would be a red T_k. In particular M >= l+1.

Define a red path q_1,...,q_N from s to t:
- Case 1, M = l+1: N = l+1 and q = p.
- Case 2, M >= l+2: N = l+2, q_i = p_i for i <= l, q_(l+1) = p_(M-1), q_(l+2) = t.

**Lemma 14 (blue chords).** Case 1: every q_a q_(a+2) is blue. Case 2: every q_a q_(a+3) is blue, and q_a q_(a+2), q_b q_(b+2) are never both red when b >= a+2.

Proof. Otherwise one can delete 1 (Case 1) or 2 (Case 2) inner vertices of q and get a red path of size l from s to t, against (*). QED

**Lemma 15 (nothing in between, Case 1).** For 3 <= a <= l-2 there is no vertex v with q_a < v < q_(a+1).

Proof. Suppose there is one.
- v red to q_a and q_(a+1): then h_s(q_(a+1)) >= a+2, a contradiction.
- v blue to q_a: then v is red to q_(a-2) and q_(a+2). If v is red to q_(a-1), use q_(a-1), v, q_(a+2) (two vertices out, one in): size l. So v is blue to q_(a-1), hence red to q_(a+1),
  and q_(a-2), v, q_(a+1) gives size l.
- v red to q_a, blue to q_(a+1): then v is red to q_(a+3), and q_a, v, q_(a+3) gives size l.

The last three contradict (*). QED

**Lemma 16 (nothing in between, Case 2).** For 4 <= a <= l-2 there is no vertex v with q_a < v < q_(a+1).

Proof. Suppose there is one. A detour that takes three consecutive vertices of q out and puts v in has size l, against (*).
- v red to q_a and q_(a+1): as before, since a+1 <= l.
- v blue to q_a: then v is red to q_(a-3) and q_(a+3) (Lemma 14).
  v red to q_(a+1): detour q_(a-3), v, q_(a+1). So v q_(a+1) is blue.
  v red to q_(a-1): detour q_(a-1), v, q_(a+3). So v q_(a-1) is blue, hence v q_(a+2) is red.
  v red to q_(a-2): detour q_(a-2), v, q_(a+2). So v q_(a-2) is blue. But q_(a-2) q_(a+1) is blue too: blue triangle v, q_(a-2), q_(a+1).
- v red to q_a, blue to q_(a+1): then v is red to q_(a+4), detour q_a, v, q_(a+4). QED

**The local statement (S_k).** Let u_1 < ... < u_(l-1) be a red path and W a set of l+4 vertices, all greater than u_(l-1). Suppose there is no blue triangle, and
(C1) every u_a u_(a+2) is blue, or (C2) every u_a u_(a+3) is blue and u_a u_(a+2), u_b u_(b+2) are never both red when b >= a+2. Then there is a red T_k.

**Lemma 17 (reduction).** If (S_k) is true and k >= 8, then (E) holds.

Proof. Case 1: by Lemma 15 the vertices of V from q_3 to q_(l-1) are exactly q_3,...,q_(l-1). Let Left = {v < q_3}, Right = {v > q_(l-1)}. Then |Left| + |Right| = 3l+4-(l-3) = 2l+7, so one of them has >= l+4 vertices.
Case 2: by Lemma 16 the same is true from q_4 to q_(l-1). Let Left = {v < q_4}, Right = {v > q_(l-1)}. Then |Left| + |Right| = 2l+8, so one of them has >= l+4 vertices.
- |Right| >= l+4: apply (S_k) to q_1,...,q_(l-1) and l+4 vertices of Right.
- |Left| >= l+4: the map i -> n+1-i sends T_k to T_k. Apply (S_k) in the reversed order to q_3,...,q_(l+1) (Case 1) or q_4,...,q_(l+2) (Case 2); these are l-1 path vertices, and (C1), (C2) are symmetric.

Both give a red T_k, a contradiction. QED

**Lemma 18.** (S_k) is true for every k >= 23.

Proof. Here l >= 21. Let d = 2 in case (C1) and d = 3 in case (C2), so that every u_a u_(a+d) is blue. Every v in W is red to u_1 or u_(1+d), and to u_2 or u_(2+d): 4 possible types.
Let h_W(v) be the size of a longest red path inside W ending at v; each value is taken at most twice. Let W' = {v in W : h_W(v) >= 11}. Then |W'| >= l+4-20 >= 5, so W' has two vertices t < y of the same type:
both are red to x and s, where (x,s) is one of (u_1,u_2), (u_1,u_(2+d)), (u_2,u_(1+d)), (u_(1+d),u_(2+d)). Note the order in the third pair: type {u_(1+d),u_2} gives x = u_2, s = u_(1+d).
Write s = u_b; then b <= 2+d <= 5.
Path from s to t: take a red path w_1,...,w_h = t in W with h >= 11. w_1 is red to u_(l-1) or to u_(l-1-d). So there is a red path r_1 = s, ..., r_M = t that begins with u_b,...,u_(l-1-d) and has
M >= (l-1-d) - b + 1 + 11 >= l+3 (for d = 3: l-4-5+1+11 = l+3; for d = 2: l-3-4+1+11 = l+5).
As in Lemma 4, let m >= l+3 be minimal with x r_m red. If m <= l+4, keep r_1,...,r_m. If m >= l+5, the vertices r_(l+3),...,r_(m-1) are blue to x, hence a red clique, and we keep r_1,...,r_(l+3),r_(m-1),r_m.
This is a red path from s to r_m <= t < y with x r_m red, of size l+3, l+4 or l+5. It remains to delete exactly 3, 4 or 5 inner vertices among u_b,...,u_(l-1-d).
There are at least l-8 >= 13 vertices there: two segments of 7 with a common endpoint.
- (C1): no u_a u_(a+2) is red, so both segments are of case (IIa) or (IIb) of Lemma 2. Delete 3 in one; 4 in a (IIb) segment or 2+2; 5 in a (IIb) segment or 2+3.
- (C2): the two segments cannot both contain a red u_a u_(a+2). So one contains none; all its u_a u_(a+3) are blue too, so it is of case (IIb): delete 3, 4 or 5 in it.

The result is a red path of size l from s to r_m; with x and y it is a red T_k. QED

**Lemma 19 (computer).** (S_k) is true for 10 <= k <= 22.

Proof. One CNF for each k and each of (C1), (C2), on 2l+3 = 2k-1 vertices (`sk2.py`). CaDiCaL: UNSAT in all 26 cases; every DRAT proof is VERIFIED by drat-trim (`logs/sk_cert.txt`). No symmetry breaking is used.
The runs were continued to k = 26 (34 cases in total), so they overlap with Lemma 18 for k = 23,...,26. QED

(S_9) is true in case (C1) (UNSAT, VERIFIED) and false in case (C2); (S_7), (S_8) are false in both cases.

**Lemma 20 (computer; no longer needed, kept as a second route).** (E) holds for k = 9.

Proof. l = 7, n = 25. Case 1 is impossible by (S_9), (C1), and the proof of Lemma 17. In Case 2 the vertices q_4, q_5, q_6 are consecutive, |Left| + |Right| = 22, and both sides have >= 4 vertices
(x, q_1, q_2, q_3 on the left; q_7, q_8, q_9, y on the right). For each |Left| = 4,...,18 one CNF on all 25 vertices says: good colouring with such a path q_1,...,q_9 satisfying Lemma 14 (`s9.py`).
CaDiCaL: UNSAT in all 15 cases (3.7 to 68.3 s); every DRAT proof is VERIFIED (`logs/s9_cert.txt`). QED

**Theorem 3.** r<(T_k,K3) = 3k-2 for every k >= 7.

Proof. Lower bound: `ispatlar.md` §1. Upper bound: for k >= 10, Lemmas 17, 18, 19 give (E), and Theorem 2 applies. For k = 7, 8, 9 no colouring of K_(3k-2) exists by SAT with verified DRAT certificates. QED

## 2.3. Bağımsız kontroller (ispatın parçası değil)

- `sk_direct.py`: (S_k) with a second encoding (one clause per k-subset, no auxiliary variables, Glucose): k = 10, 11 UNSAT in both cases; k = 9: (C1) UNSAT, (C2) SAT. Same answers as the first encoding.
- `claims.py`: Lemmas 15 and 16 by SAT for l = 6,...,12 and every a. UNSAT exactly in the stated ranges, SAT just outside them.
- `main_E.py`: (E) imposed as an axiom, no other hypothesis on red T_k. k = 7: n = 18 SAT, n = 19 UNSAT. k = 8: n = 21 SAT, n = 22 UNSAT (98 s).
- `check_main.py`: (E) and the counts of Lemmas 10-13 on real colourings with 3k-3 vertices (constructions up to k = 60; all 105 for k = 7; all 1380 listed for k = 8; 4000 of the 14555 for k = 9): no violation.
  There n = 3l+3, so Lemma 10 only gives |I(s)| >= 3, Z may be larger, and the sharp bound is attained.
