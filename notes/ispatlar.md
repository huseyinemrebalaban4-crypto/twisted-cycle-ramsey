# İspatlar (T_k'ye karşı K3)

Notation. k >= 5, colouring of K_n with no blue triangle. N_b(v) = blue neighbourhood. Copy of T_k = x < s < ... < t < y where
s -> t is a red increasing path on exactly k-2 vertices and xt, xy, sy are red. (The edge xs is NOT needed.)
Fact 0. N_b(v) is a red clique, so in a T_k-free colouring |N_b(v)| <= k-1.

## 1. Alt sınır: r<(T_k,K3) >= 3k-2, k >= 7  [KANITLANDI]

l = k-2 >= 5, p = floor(l/2), u = floor((l-1)/2), q = l+p. So p+u = l-1, p <= l-3 (as ceil(l/2) >= 3), u >= 2, p >= 2.
Vertex count: l odd 2(l+p)+4 = 3l+3; l even 2(l+p)-1+4 = 3l+3. Both equal 3k-3.

**No blue triangle.** L0L1 and R0R1 are red, so a triangle has at most one L and at most one R.
- L_s, R_t, (j,c): forces c = s = t, l-1+s <= j <= p+1+s, so l <= p+2. False.
- L_s, (i,s), (j,s), i<j: i >= l-1+s, j >= i+l >= 2l-1+s > q (as l-1 > p). False.
- R_t, (i,t), (j,t), i<j: i >= 1, j >= l+1 but j <= p+1+t <= p+2 <= l-1. False.
- Three blocks, all of one level: total difference >= 2l > q-1. False.
- Two of level c in blocks i<j (j-i >= l), third in block m of the other level.
  c=0: -u <= m-i <= p and -u <= m-j <= p. c=1: -p <= m-i <= u and -p <= m-j <= u. Either way j-i <= p+u = l-1. False.

**No red T_k.** Among blocks, a red increasing step costs (block difference): same level >= 1 (and <= l-1); level 0->1 >= p+1; level 1->0 >= u+1.
(*) A red block path on m vertices with no level change has displacement >= m-1; with exactly one change >= m-1+p (0->1) or m-1+u (1->0);
with two or more >= m-1+p+u. For m = l the last is 2l-2 > q-1, impossible. Let x < s ... t < y be a copy.

Case A: s in L. Then s = L1, x = L0, and xy, xt, sy red force y, t to be blocks (y not in R).
L1y red and L0y red: y = (j,1) => j <= l-1; y = (j,0) => j <= l-2. L0t red: t = (j',0) => j' <= l-2. As t < y, t has block <= l-1.
The l-1 path vertices after L1 are blocks. With a level change block(t) >= 1+(l-2)+u >= l+1: no.
Without one block(t) >= l-1, so t = (l-1,1), y > t has block >= l: no.

Case B: t in R. Then t = R0, y = R1, x and s are blocks (xy red). x R0, x R1 red: x = (i,0) => i >= p+2; x = (i,1) => i >= p+3.
s R1 red: s = (i,1) => i >= p+3; s = (i,0) > x => i >= p+3. The l-1 path vertices before R0 are blocks, so the last has block >= p+3+l-2 > q: no.

Case C: s, t blocks (then all path vertices are blocks); not both x in L and y in R.
- One change 0->1: displacement >= l-1+p = q-1, so s = (1,0), t = (q,1); x < s gives x in L, y > t gives y in R. No.
- One change 1->0: displacement >= l-1+u. l odd (u=p): s = (1,1), t = (q,0). l even (u=p-1, (q,0) absent): s = (1,1), t = (q-1,0).
  If x is a block, x = (1,0), same level as t, difference >= q-2 = l+p-2 >= l, so xt is blue. No.
  So x in L, y is a block; y > t and has level 1 (l even: (q,0) is absent), difference to s >= q-2 >= l, so sy is blue. No.
- No change, common level c, block(t)-block(s) >= l-1, so block(t) >= l and block(s) <= q-l+1 = p+1. Let c' = 1-c.
  x block: level c would give block(t)-block(x) >= l, xt blue; so x has level c'. Similarly a block y has level c'.
  x, y blocks: both level c'; block(y)-block(x) >= l (c=0: block(x) <= block(s)-1; c=1: block(y) >= block(t)+1), so xy blue. No.
  x = L_a, y block: xt red and block(t) >= l force a = c'; then block(y) >= l >= l-1+a, so xy blue. No.
  x block, y = R_b: sy red and block(s) <= p+1 force b = c'; then block(x) <= p+1, so xy blue. No.  QED

(k=5,6 fail exactly in the first triangle check: l <= p+2.)

## 2. Üst sınır: r<(T_k,K3) <= 4k-7, k >= 5  [KANITLANDI]

a = first vertex, S = N_red(a). Claim |S| <= 3k-8. Let s = min S, y = max red neighbour of s in S (if none, |S| <= 1+(k-2)).
If a t in S with s < t < y ended a red path from s inside S on >= k-2 vertices, its first k-2 vertices end at some t' in S, t' <= t < y,
and a, s, ..., t', y is a red T_k. So vertices of S in [s,y) reachable from s have height <= k-3; height 1 is s only, and each height class
is a blue clique, so <= 2: at most 1+2(k-4) vertices. All other vertices of S except y are blue to s (unreachable, or after y);
together with a they form a red clique, so there are <= k-2 of them. Total 1+2(k-4)+1+(k-2) = 3k-8.
Hence n <= 1+(k-1)+(3k-8) = 4k-8.  QED

## 3. Keskin üst sınır: r<(T_k,K3) <= 3k-2, k >= 7

Ayrı dosyada, her lemma ayrı: `ust_sinir.md`.
- Bölüm 1: r<(T_k,K3) <= 3k + sqrt(4k-3), k >= 37 (elle ispat; Bölüm 2 daha güçlü).
- Bölüm 2: r<(T_k,K3) = 3k-2, her k >= 7. k >= 23 elle; 10 <= k <= 22'de bir yerel ifade, k = 7, 8, 9'da üst sınırın tamamı DRAT sertifikalı SAT ile.
