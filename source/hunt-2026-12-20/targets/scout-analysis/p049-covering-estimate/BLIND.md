# P049 (covering estimate with the weak (1,1) constant): blind reconstruction

Reconstructed by an independent AI worker on a separate machine from the statement alone (it did not open the repository and searched no literature for the question), received 22 December 2026, 08:51 UTC. Verdict: **RECONSTRUCTED** (with C_0 = 5, C_1 = 131). Text as received.

# BLIND.md : independent reconstruction

Statement saved at: Tue Dec 22 08:21:12 AM UTC 2026

## Statement, word for word as received

> You reconstruct a mathematical result independently. You see only the statement, not the proof. Protocol: (1) first save the statement word for word, with the time (`date -u`), at the top of a file BLIND.md in a new folder ~/blind; (2) prove it yourself, in full, from standard results, or refute it; cite only results that you have read at the cited place; (3) if you cannot finish, say exactly how far you got and where you are stuck. The repository on this machine is not needed: do not search it, do not commit, do not push, open no pull request, post nothing anywhere.
>
> Notation. B is an open bounded symmetric convex set in R^n (n >= 1), |.| the norm with unit ball B, B(y,r) = {x : |x-y| < r}; "ball" means a set B(y,r), r > 0. m is Lebesgue measure. For a ball b = B(y,r) let b* = B(y, n r) (same centre, n-fold radius). M_B f(x) = sup over r > 0 of m(B(x,r))^{-1} times the integral of |f| over B(x,r) is the centred maximal operator, and W(B) is the least constant with m{M_B f > t} <= (W/t) ||f||_1 for all f in L^1(R^n), t > 0. (Stein and Stromberg, Ark. Mat. 21 (1983), proved W(B) <= C n log n with a covering lemma of the type below, with C n log n on the right side of (B).)
>
> STATEMENT TO DECIDE (it may be true or false; find out which). There are absolute constants C_0, C_1 such that for every n >= 1, every B as above and every finite collection of balls {B_a} there is a subcollection B_1, ..., B_N, in a suitable order, with
> (A) m(union of all B_a) <= C_0 m(B_1 u ... u B_N), and
> (B) sum over j <= N of (m(I_j)/m(B_j*)) 1_{B_j*}(x) <= C_1 W(B) for every x in R^n, where I_j = B_j \ (B_1 u ... u B_{j-1}).
> (Here C_0 and C_1 do not depend on n, on B or on the collection.)
>
> If the statement is false, give a counterexample; if it is true only with weaker constants, prove the best version that you can. A natural first case: all radii in one band [R, nR).
>
> Final report: the complete text of BLIND.md (send it in your message in full, several messages if needed) with a verdict line: RECONSTRUCTED | PARTLY RECONSTRUCTED (which part) | FAILED (where) | STATEMENT FALSE (counterexample). Reread your proof as a hostile referee before you report. Time limit: 18:00 UTC on 22 December 2026.

---

## VERDICT: RECONSTRUCTED

The statement is TRUE, with C_0 = 5 and C_1 = 131. A complete proof follows. It uses only the definition of W(B) and elementary facts that are proved on the spot. No result from the literature is used, and the paper of Stein and Stromberg was not consulted. The natural first case (all radii in one band [R, nR)) is Lemma 2 with V empty; there C_0 = 4 and C_1 = 62 are enough.

## Proof

```text
IDEA. Every single term m(I_j)/m(B_j*) of (B) is at most n^{-n}, while for a cluster of balls
with radii in one band only n^{O(n)} points x are essentially different. So choose the balls
greedily and control the integral of exp(n^n F), where F is the running sum in (B). The weak
type inequality, applied to the function exp(n^n F) itself, says: at least half of the set that
is still uncovered consists of points x such that every ball of the family that contains x is
cheap to add. When logarithms are taken at the end, the number of points costs only
n^{-n} O(n log n) = O(1). The bands are then glued together by discarding the balls whose centre
already carries a large sum that comes from much larger balls.


0. CONVENTIONS AND ELEMENTARY FACTS

W := W(B), β := n+1, η := n^n, log is the natural logarithm, ||.||_1 is the norm of L^1(R^n).
For a finite family of balls B_a, a ∈ A, let U(A) be the union of the B_a, a ∈ A.
The centre and the radius of a ball B_a or B_j are always called y_a, r_a or y_j, r_j.

(0.1) m(B(y,r)) = r^n m(B), so m(b*) = η m(b) for every ball b.
      (1 + c/n)^n ≤ e^c for c ≥ 0.
      e^u ≤ 1 + 2u for 0 ≤ u ≤ 1 (by convexity e^u ≤ 1 + (e-1)u there).

(0.2) W ≥ 1. Let f = 1_B. B is open, so M_B f ≥ 1 on B, hence
      m(B) ≤ m{M_B f > t} ≤ (W/t) m(B) for all 0 < t < 1.
      If W = ∞, then (B) says nothing and the whole family will do. So let W < ∞.

(0.3) There is a basis e_1, ..., e_n of R^n such that
          max_i |x_i| ≤ |x| ≤ Σ_i |x_i|   for all x = Σ_i x_i e_i.
      Proof. The set {|x| ≤ 1} is compact, since B is bounded and contains a neighbourhood
      of 0. Choose e_1, ..., e_n in it with |det(e_1, ..., e_n)| maximal; the maximum is
      positive. By Cramer's rule x_i is the determinant with e_i replaced by x, divided by
      det(e_1, ..., e_n). So |x_i| ≤ 1 if |x| ≤ 1, and |x_i| ≤ |x| in general by homogeneity.
      Also |x| ≤ Σ |x_i| |e_i| ≤ Σ |x_i|.


1. ONE CLUSTER (THE MAIN STEP)

LEMMA 1. Let R > 0, Λ ≥ 0, and let B_a = B(y_a, r_a), a ∈ A, be finitely many balls (A not
empty) with R ≤ r_a < βR and |y_a - y_b| ≤ ΛR for all a, b ∈ A. Let V ⊂ R^n be measurable and
E = U(A) \ V. Then there are distinct balls B_1, ..., B_N among the B_a (N = 0 if m(E) = 0) such
that, with I'_j = B_j \ (V ∪ B_1 ∪ ... ∪ B_{j-1}),

(1.1)  m(E) ≤ 2 m((B_1 ∪ ... ∪ B_N) \ V),

(1.2)  Σ_{j≤N} (m(I'_j)/m(B_j*)) 1_{B_j*}(x) ≤ 8e²W + n^{1-n} log(Λ + (n+1)β)  for every x ∈ R^n.

Proof. Let Ω = {z : |z - y_a| < (n+1)βR for some a ∈ A}. This set lies in one ball of radius
(Λ + (n+1)β)R, so

(1.3)  m(Ω) ≤ (Λ + (n+1)β)^n m(B(0,R)).

For a ∈ A let p_a = m(B_a*)^{-1} 1_{B(y_a, n r_a + R)}. This is 1_{B_a*}/m(B_a*) with the radius
in the indicator function enlarged by R.

Selection. If m(E) = 0, take N = 0. Let m(E) > 0. Suppose that B_1, ..., B_j have been chosen
(j ≥ 0; p_i now denotes the function p_a that belongs to B_i), and put

       E_j = E \ (B_1 ∪ ... ∪ B_j),   F_j = Σ_{i≤j} m(I'_i) p_i,   w_j = 1_Ω exp(η F_j).

If m(E_j) ≤ m(E)/2, stop and put N = j. Otherwise let t = 2W ||w_j||_1 / m(E_j). Here
0 < t < ∞, because w_j is bounded, positive on Ω, and zero off the bounded set Ω. By the
definition of W, m{M_B w_j > t} ≤ m(E_j)/2 < m(E_j). So there is a point x ∈ E_j with
M_B w_j(x) ≤ t. Take any a ∈ A with x ∈ B_a and put B_{j+1} = B_a. This ball is new, because x
lies in none of B_1, ..., B_j. As A is finite, the procedure stops.

Proof of (1.1). At the end m(E_N) ≤ m(E)/2, and E \ E_N = (B_1 ∪ ... ∪ B_N) \ V.

Growth of ||w_j||_1. Consider a step from j to j+1, with x, a, t as above. If
|z - y_a| < n r_a + R, then |z - x| < n r_a + R + r_a ≤ (n+2) r_a. Hence

       ∫ p_a w_j ≤ m(B_a*)^{-1} ∫_{B(x,(n+2)r_a)} w_j ≤ ((n+2)/n)^n M_B w_j(x)
                 ≤ e² t = 2e²W ||w_j||_1 / m(E_j) ≤ 4e²W ||w_j||_1 / m(E);

the last inequality holds because the procedure had not stopped at j. Moreover
η m(I'_{j+1}) p_a ≤ η m(B_a)/m(B_a*) = 1. So by (0.1)

       w_{j+1} = w_j exp(η m(I'_{j+1}) p_a) ≤ w_j (1 + 2η m(I'_{j+1}) p_a),

and after integration

       ||w_{j+1}||_1 ≤ ||w_j||_1 (1 + 8e²ηW m(I'_{j+1})/m(E))
                     ≤ ||w_j||_1 exp(8e²ηW m(I'_{j+1})/m(E)).

I'_1, ..., I'_N are disjoint subsets of E, so Σ_j m(I'_j) ≤ m(E). Since w_0 = 1_Ω, we get

(1.4)  ||w_N||_1 ≤ m(Ω) exp(8e²ηW).

Proof of (1.2). Let x_0 ∈ R^n, let λ be the left side of (1.2) at x_0, and suppose λ > 0. If
x_0 ∈ B_j* and |z - x_0| < R, then |z - y_j| < n r_j + R, so p_j(z) = 1/m(B_j*). Hence F_N ≥ λ
on B(x_0,R). Also B(x_0,R) ⊂ Ω, because x_0 ∈ B_j* for at least one j and
n r_j + R < (n+1)βR. With (1.4) and (1.3),

       m(B(0,R)) e^{ηλ} ≤ ∫_{B(x_0,R)} w_N ≤ ||w_N||_1
                        ≤ (Λ + (n+1)β)^n m(B(0,R)) exp(8e²ηW).

Take logarithms and divide by η = n^n. This is (1.2). QED


2. ONE BAND OF RADII

LEMMA 2. Let R > 0, let B_a = B(y_a, r_a), a ∈ A, be finitely many balls (A not empty) with
R ≤ r_a < βR, let V ⊂ R^n be measurable and E = U(A) \ V. Then there are distinct B_1, ..., B_N
among the B_a such that, with I'_j as in Lemma 1,

(2.1)  m(E) ≤ 4 m((B_1 ∪ ... ∪ B_N) \ V),

(2.2)  Σ_{j≤N} (m(I'_j)/m(B_j*)) 1_{B_j*}(x) ≤ K := 8e²W + 5/2  for every x ∈ R^n.

Proof. Use the coordinates of (0.3), and let y_{a,i} be the coordinates of y_a. Put s = nβR and
L = 4ns. For τ ∈ [0,L)^n let A_τ be the set of all a ∈ A for which there is k = k(a) ∈ Z^n with

       L k_i + s ≤ y_{a,i} - τ_i < L k_i + L - s   for i = 1, ..., n.

(k(a) is unique.) For fixed a and i, the τ_i ∈ [0,L) for which no such k_i exists form a set of
measure 2s. So for fixed a the set of τ ∈ [0,L)^n with a ∉ A_τ has measure at most
n · 2s · L^{n-1} = L^n/2.

Choice of τ. Number the elements of A. For x ∈ E let a(x) be the first a with x ∈ B_a, and let
E^a = {x ∈ E : a(x) = a}. These sets form a partition of E. The set E_τ := U(A_τ) \ V contains
E^a for every a ∈ A_τ. So the mean value of m(E_τ) over τ ∈ [0,L)^n is at least
Σ_a m(E^a)/2 = m(E)/2. Fix τ with m(E_τ) ≥ m(E)/2.

Clusters. Put a, b ∈ A_τ into the same cluster if k(a) = k(b).
(i)  If a, b are in the same cluster, then |y_{a,i} - y_{b,i}| < L for all i, so
     |y_a - y_b| ≤ nL = 4n³βR.
(ii) If a, b are in different clusters, then for some i, say, k_i(a) ≥ k_i(b) + 1. So
     y_{a,i} - y_{b,i} > L + s - (L - s) = 2s and |y_a - y_b| > 2s = 2nβR > n r_a + n r_b.
     Hence B_a* and B_b* are disjoint, and so are B_a ⊂ B_a* and B_b ⊂ B_b*.

Apply Lemma 1 with Λ = 4n³β and the given V to each cluster, and list the chosen balls one
cluster after the other. By (ii) the sets I'_j formed in the whole list are the same as those
formed inside the clusters. The sets U(cluster) \ V are disjoint and have union E_τ. So (1.1),
summed over the clusters, gives m(E) ≤ 2 m(E_τ) ≤ 4 m((B_1 ∪ ... ∪ B_N) \ V), which is (2.1).
By (ii), for a given x all j with x ∈ B_j* belong to one cluster. So by (1.2) the left side of
(2.2) is at most 8e²W + c_n with

       c_n = n^{1-n} log(4n³β + (n+1)β) = n^{1-n} log((n+1)(4n³+n+1)).

Here c_1 = log 12 < 5/2 and c_2 = (1/2) log 105 < 5/2. For n ≥ 3 we have
(n+1)(4n³+n+1) ≤ 2n · 6n³ = 12n⁴, n^{1-n} ≤ n^{-2} and log n ≤ n/e, so
c_n ≤ (log 12)/9 + 4/(3e) < 1. QED


3. ALL RADII: PROOF OF THE STATEMENT

THEOREM. For every n ≥ 1, every B and every finite non-empty family of balls B_a = B(y_a, r_a),
a ∈ A, there is an ordered subfamily with (A) for C_0 = 5 and (B) for C_1 = 131.

Proof. For k ∈ Z let A_k = {a ∈ A : β^k ≤ r_a < β^{k+1}}; recall that β = n+1 ≥ 2. Only finitely
many A_k are non-empty. Go through the k in decreasing order, from the largest to the least k
with A_k non-empty, and for each k form an ordered list S_k (possibly empty) of distinct elements
of A_k, as described below. The final list S consists of all these lists, those with larger k
first; the subfamily is (B_j), j ∈ S, in the order of S. For j ∈ S, I_j is B_j minus the union of
all B_i with i before j in S. So m(I_j) is known as soon as j has been selected.

Step k. The lists S_l with l > k are known. Let V_k be the union of the sets U(S_l), l > k, and

       h_k(y) = Σ_{l≥k+2} Σ_{j∈S_l} (m(I_j)/m(B_j*)) 1_{B(y_j,(n+1)r_j)}(y).

Let D_k = {a ∈ A_k : h_k(y_a) > e²} (the discarded balls) and G_k = A_k \ D_k. If G_k is empty,
let S_k be empty. Otherwise let S_k ⊂ G_k be the list that Lemma 2 gives for the balls B_a,
a ∈ G_k, with R = β^k and V = V_k. Then the sets I'_j of Lemma 2 are the sets I_j. So with
E_k = U(G_k) \ V_k,

(3.1)  m(E_k) ≤ 4 m(U(S_k) \ V_k),

(3.2)  f_k(x) := Σ_{j∈S_k} (m(I_j)/m(B_j*)) 1_{B_j*}(x) ≤ K = 8e²W + 5/2  for every x.

Proof of (B). The left side of (B) is f = Σ_k f_k. Let f(x) > 0, let k be the least index such
that x ∈ B_i* for some i ∈ S_k, and fix such an i. Then

       f(x) = f_k(x) + f_{k+1}(x) + Σ_{l≥k+2} f_l(x).

If l ≥ k+2, j ∈ S_l and x ∈ B_j*, then n r_i < nβ^{k+1} ≤ β^{k+2} ≤ r_j, so
|y_i - y_j| < n r_i + n r_j ≤ (n+1) r_j. Hence Σ_{l≥k+2} f_l(x) ≤ h_k(y_i) ≤ e², because
i ∈ S_k ⊂ G_k. With (3.2) and W ≥ 1,

       f(x) ≤ 2K + e² = 16e²W + 5 + e² ≤ (17e² + 5) W < 131 W.

Proof of (A). The sets I_j, j ∈ S, are disjoint with union U(S), and so are the sets
U(S_k) \ V_k. So m(U(S)) = Σ_{j∈S} m(I_j) = Σ_k m(U(S_k) \ V_k).

Discarded balls. Let x ∈ B_a with a ∈ D_k. If j ∈ S_l, l ≥ k+2 and |y_a - y_j| < (n+1) r_j, then
|x - y_j| < (n+1) r_j + r_a ≤ (n+2) r_j, because r_a < β^{k+1} ≤ r_j. Hence

       e² < h_k(y_a) ≤ g(x) := Σ_{j∈S} (m(I_j)/m(B_j*)) 1_{B(y_j,(n+2)r_j)}(x).

So the union of all discarded balls has measure at most
e^{-2} ∫ g = e^{-2} (1 + 2/n)^n Σ_{j∈S} m(I_j) ≤ m(U(S)).

Other balls. Let x ∈ B_a for some a in some G_k, and take the largest such k. Then x ∉ V_k,
because V_k is a union of balls B_b with b ∈ S_l ⊂ G_l, l > k. So x ∈ E_k. By (3.1) the union of
all balls that are not discarded has measure at most
Σ_k m(E_k) ≤ 4 Σ_k m(U(S_k) \ V_k) = 4 m(U(S)).

Together m(U(A)) ≤ 5 m(U(S)). QED


4. REMARKS (NOT NEEDED FOR THE PROOF)

(a) W(B) is the right order in (B). If, for a given B, the covering statement holds with
constants C_0 in (A) and K in place of C_1 W(B) in (B), then W(B) ≤ C_0 K. Proof. Let f ≥ 0 be in
L^1, t > 0, and Q a compact subset of the open set {M_B f > t}. For x ∈ Q choose ρ(x) > 0 with
∫_{B(x,ρ(x))} f > t m(B(x,ρ(x))). Finitely many of the balls B(x, ρ(x)/n) cover Q; apply the
covering statement to them. For these balls B_j* = B(x_j, ρ(x_j)), so

       m(Q) ≤ C_0 Σ_j m(I_j) ≤ C_0 Σ_j (m(I_j)/(t m(B_j*))) ∫_{B_j*} f
            = (C_0/t) ∫ f Σ_j (m(I_j)/m(B_j*)) 1_{B_j*} ≤ (C_0 K/t) ||f||_1.

So by the Theorem the best K (with C_0 = 5) lies between W(B)/5 and 131 W(B).

(b) C_0 can be brought close to 1. Let 0 < ε ≤ 1/2. Stop in Lemma 1 when m(E_j) ≤ ε m(E), keep
m(E_j) in the growth estimate and use m(I'_{j+1}) = m(E_j) - m(E_{j+1}), so that
Σ_j m(I'_{j+1})/m(E_j) ≤ 1 + log(1/ε); take L = 2ns/ε in Lemma 2 and the threshold e²/ε in
Section 3. This gives C_0 = (1-ε)^{-2} + ε and C_1 = O(1/ε).


5. SECOND READING AS A HOSTILE REFEREE

- Weak type inequality. It is used once, in Lemma 1, for w_j, which is bounded with bounded
  support, hence in L^1. The size of w_j (exponents up to order n^n W) does not matter, since the
  inequality is homogeneous. The radius used is (n+2) r_a, and M_B is a supremum over all radii.
- Existence of x. m(E_j) > m(E)/2 > 0 as long as the procedure runs, and the bad set has measure
  at most m(E_j)/2. The ball B_a is any ball of the family that contains x; no further property
  is needed. m(I'_{j+1}) may be small or 0: gain and cost are both proportional to it.
- Size of one step. η m(I'_{j+1}) p_a ≤ 1 holds because m(I'_{j+1}) ≤ m(B_a) = n^{-n} m(B_a*).
  The n-fold dilation is used here and in (1 + 2/n)^n ≤ e².
- Every x, not almost every x. (1.2) is derived at an arbitrary point x_0: the enlarged functions
  p_j make F_N ≥ λ on a whole ball B(x_0,R).
- Dependence on the family. The number of balls, the spread of the centres and the ratio of the
  radii do not enter the constants. The spread is removed by the clusters (Λ = 4n³β), the ratio
  by the discarding.
- Order. In S the bands come in decreasing order, inside a band the clusters one after the other,
  inside a cluster the order of selection. In each lemma V is the union of what was selected in
  the higher bands, so I'_j = I_j. Balls of other clusters of the same band are disjoint from B_j
  and do not change I_j.
- No circularity in Section 3. h_k uses only lists S_l with l ≥ k+2, complete before step k.
- n = 1. Here b* = b, η = 1, β = 2, and all steps hold as written (c_1 = log 12).
- Numerical test against slips (not part of the proof). I ran the selection for random families
  of intervals (n = 1) and squares (n = 2) with exact pixel measures, also with a small threshold
  in place of e² so that many balls are discarded. All inequalities that were tested held. With
  the threshold e², m(union of all B_a)/m(B_1 ∪ ... ∪ B_N) was at most 1.5 and the supremum of
  the sum in (B) at most 2.0.
```

## Log

- 08:21:12 UTC: statement saved word for word (top of this file, unchanged since).
- 08:21 to 08:33 UTC: proof found. 08:33 to 08:38 UTC: numerical test against slips.
- 08:38 to 08:42 UTC: proof written out and read again line by line as a hostile referee; notation cleaned up, no gap found.
- The repository on the machine was not opened or searched. Nothing was committed, pushed or posted, and no pull request was opened.