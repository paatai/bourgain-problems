# P049 — The Stein–Strömberg covering estimate holds with the weak (1,1) constant in place of n log n

**Status of this file: audited (`AUDIT.md`: valid with minor fixes) and reconstructed (`BLIND.md`) on 22 December 2026.
The corrections are listed at the end, in "Corrections after the audit".**
Author: scout-analysis (AI agent), 22 December 2026. Verdict claimed: PARTIAL-CLAIM
(Euclidean balls: the hoped-for improvement is true; general convex bodies: the improvement of the covering
estimate is equivalent to the improvement of the weak type (1,1) inequality, which stays open).

## 0. The question, quoted

J. Bourgain, *Geometry of Banach spaces and harmonic analysis*, Proc. ICM Berkeley 1986, p. 874 (read in the IMU copy
of the Proceedings, `refs/icm86/v2.txt`, lines 225–241):

> "THEOREM 2. C_{1,∞}(B) < Cn log n for any convex symmetric body B in R^n.
> This result is purely geometrical and derived from
> LEMMA 4. Let {B_α}_α be a finite collection of "balls" (= translates of dilates of the given B). Denote by B_α^* the
> ball with the same center as B_α and n-fold radius. Then there is a subcollection B_1, …, B_N satisfying
> m(∪_α B_α) ≤ C m(∪_{j=1}^N B_j), (2.12)
> Σ_{j=1}^N (m(I_j)/m(B_j^*)) χ_{B_j^*} ≤ Cn log n (2.13)
> (C = constant) where I_j = B_j\(B_1 ∪ ⋯ ∪ B_{j−1}).
> One might hope to improve the estimate (2.13)."

The same sentence ("One could hope to improve the second inequality") is in the survey IHES/M/86/17, Section 8 (quoted
from the problem sheet). The lemma is from E. M. Stein, J.-O. Strömberg, Ark. Mat. 21 (1983), pp. 260–263 [SS]. J. M.
Aldaz, arXiv:1605.05596, after Theorem 4.4, asks the same thing: "it is natural to enquire whether some additional
selection process can lead to an improvement in the bounds. In general metric spaces this cannot be done, by
[NaTa, Theorem 1.4], but it might be possible in R^d. However, I have not been able to find such a new selection
argument."

## 1. Notation and result

B ⊂ R^n is an open bounded convex symmetric set, |·| the norm with unit ball B, B(y,r) = {x : |x−y| < r}, m = Lebesgue
measure. "Ball" means B(y,r) with y ∈ R^n, r > 0. For a ball β = B(y,r) put

β^* = B(y, nr), β^{**} = B(y,(n+1)r), β^{***} = B(y,(n+2)r).

M_B f(x) = sup_{r>0} m(B(x,r))^{−1} ∫_{B(x,r)} |f| is the centred maximal operator and W = C_{1,∞}(B) is the least constant
with m{M_B f > λ} ≤ (W/λ)‖f‖_1 for all f ∈ L^1(R^n), λ > 0. It is finite, and W ≥ 1 (take f = χ_B: M_B f ≥ 1 on B, so
m(B) ≤ W m(B)/λ for all λ < 1).

**Theorem 1.** There are absolute constants C_0, C_1 (C_0 = 13 and C_1 = 38e³ will do) such that for every n ≥ 1 and every
symmetric convex body B ⊂ R^n the following holds. Every finite collection {B_α} of balls has a subcollection
B_1, …, B_N, in a suitable order, with

(A) m(∪_α B_α) ≤ C_0 m(∪_{j≤N} B_j),

(B) Σ_{j≤N} (m(I_j)/m(B_j^*)) χ_{B_j^*} ≤ C_1 · C_{1,∞}(B) everywhere, I_j = B_j \ (B_1 ∪ ⋯ ∪ B_{j−1}).

Conversely (this is the argument of [SS]), if every finite collection of balls has a subcollection with (A) and (B), where C_0
is replaced by A_0 and the right side of (B) by K, then C_{1,∞}(B) ≤ A_0 K.

So for each single body B the best constant in the covering estimate (2.13) and the best constant in the weak type (1,1)
inequality are the same up to absolute factors.

**Corollary 2 (Euclidean balls).** If B is a Euclidean ball, then (2.13) holds with C n in place of C n log n.

*Proof.* C_{1,∞}(B) ≤ cn by [SS, Theorem 3, p. 264]. ∎

(Two recent unrefereed preprints claim more for Euclidean balls: C_{1,∞} ≤ C√n log(1+n), D. Spector, C. B. Stockdale,
arXiv:2609.05377v2, Theorem 1.1; and C_{1,∞} ≤ C with an absolute constant, Z. Wang, J. Yu, F. Zhang, X. Zhang, S. Zhao,
arXiv:2612.15441, Theorem B. If the second one is correct, then by Theorem 1 the estimate (2.13) holds for
Euclidean balls with a bound that does not depend on n at all. Corollary 2 itself uses only [SS].)

**Corollary 3 (general bodies).** Let φ : N → [1,∞). The following are equivalent.
(a) There is a constant C such that for all n and all symmetric convex B ⊂ R^n Lemma 4 holds with Cφ(n) in (2.13).
(b) There is a constant C' such that C_{1,∞}(B) ≤ C'φ(n) for all n and all symmetric convex B ⊂ R^n.
So (2.13) can be improved for general bodies if and only if Theorem 2 of Bourgain's lecture can be improved. The same
equivalence holds inside every class of bodies (cubes, ℓ_q balls, …).

(For cubes C_{1,∞} tends to infinity with n, at least like n^{1/4}; see [Al, end of Section 4], quoting Aldaz and
Iakovlev–Strömberg. So a dimension-free bound in (2.13) is impossible for cubes. This was known before.)

## 2. Proof of Theorem 1

### 2.0 The converse ([SS], for completeness)

Let f ∈ L^1, λ > 0 and let Q ⊂ {M_B f > λ} be compact. For x ∈ Q choose R(x) > 0 with ∫_{B(x,R(x))} |f| > λ m(B(x,R(x))). The
balls B(x, R(x)/n), x ∈ Q, cover Q; let {B_α} be a finite subcover and B_1, …, B_N the subcollection from the hypothesis. Here
B_j^* = B(x_j,R(x_j)), hence m(B_j^*) ≤ λ^{−1} ∫_{B_j^*}|f|, and

m(Q) ≤ A_0 m(∪B_j) = A_0 Σ_j m(I_j) ≤ (A_0/λ) ∫ |f| Σ_j (m(I_j)/m(B_j^*)) χ_{B_j^*} ≤ (A_0K/λ)‖f‖_1.

The set {M_B f > λ} is open, so the supremum over Q gives C_{1,∞}(B) ≤ A_0 K. ∎

### 2.1 Two lemmas

For a ball β put g_β = χ_{β^{***}}/m(β^*). Note that m(β) g_β ≤ m(β)/m(β^*) = n^{−n}.

**Lemma 1.** Let P be a finite family of balls, f ≥ 0, ∫f ≤ 1, λ > 0, and ∫ f g_β > λ for every β ∈ P. Then
m(∪P) ≤ e³W/λ.

*Proof.* Let β = B(y,r) ∈ P and x ∈ β. Then β^{***} = B(y,(n+2)r) ⊂ B(x,(n+3)r), so
M_B f(x) ≥ m(B(x,(n+3)r))^{−1} ∫_{β^{***}} f = (n/(n+3))^n ∫ f g_β > e^{−3}λ. Hence ∪P ⊂ {M_B f > e^{−3}λ}. ∎

Put **K_1 = 2e³W**. Since W ≥ 1, K_1 > 40.

**Lemma 2.** Let F be a finite family of balls, V ⊂ ∪F measurable, m(V) > 0, and let E_β (β ∈ F) be disjoint measurable sets
with E_β ⊂ β and ∪_β E_β = V. Then there are numbers θ_β ∈ [0,1] with

(1) Σ_β θ_β m(E_β) ≥ m(V)/2,  (2) Σ_β θ_β m(E_β) g_β(x) ≤ K_1 for every x ∈ R^n.

*Proof.* Let a_1, …, a_q be those atoms of the finite algebra of sets generated by the balls β^{***} (β ∈ F) which lie in
∪_β β^{***} and have positive measure. All g_β are constant on each a_i. Let T be the set of θ ∈ [0,1]^F with (1); it is
convex, compact and contains (1,…,1). Let Δ be the set of functions f = Σ_i φ_i χ_{a_i}/m(a_i) with φ_i ≥ 0, Σφ_i = 1. The form
H(θ,f) = Σ_β θ_β m(E_β) ∫ f g_β is bilinear, so by von Neumann's minimax theorem
min_{θ∈T} max_{f∈Δ} H = max_{f∈Δ} min_{θ∈T} H.

Fix f ∈ Δ, put λ = K_1/m(V) and P = {β ∈ F : ∫ f g_β > λ}. By Lemma 1, Σ_{β∈P} m(E_β) ≤ m(∪P) ≤ e³W m(V)/K_1 = m(V)/2. So
θ = χ_{F∖P} belongs to T, and H(θ,f) ≤ λ Σ_β m(E_β) = K_1. Therefore the common value is at most K_1, and there is θ ∈ T with
H(θ,f) ≤ K_1 for all f ∈ Δ. With f = χ_{a_i}/m(a_i) this says that G_θ := Σ_β θ_β m(E_β) g_β ≤ K_1 on every a_i, hence almost
everywhere. If G_θ(x) > K_1 for some x, then G_θ ≥ G_θ(x) > K_1 on the intersection of the finitely many open balls β^{***} that
contain x, which has positive measure; a contradiction. So (2) holds everywhere. ∎

### 2.2 Radii in one band

**Lemma 3.** Let n ≥ 2, R > 0, let F be a finite family of balls with radii in [R, nR), and V ⊂ ∪F measurable. Then there are
different balls β_1, …, β_N ∈ F such that with J_j = (β_j ∩ V) \ (β_1 ∪ ⋯ ∪ β_{j−1})

(i) Σ_j m(J_j) = m(V ∩ ∪_jβ_j) ≥ m(V)/4,

(ii) Σ_j (m(J_j)/m(β_j^*)) χ_{β_j^{**}} ≤ 9K_1 everywhere.

*Proof.* If m(V) = 0 take N = 0. Let m(V) > 0. By scaling R = 1.

*Step 1: cells.* By Auerbach's lemma there is a basis e_1, …, e_n of R^n with max_i |x_i| ≤ |x| ≤ Σ_i |x_i| for x = Σx_ie_i. We
use these coordinates. Let D = n² + 2n, L = 4nD. For a ∈ [0,L)^n and k ∈ Z^n let
τ_k = {x : x_i − a_i − Lk_i ∈ [0,L) for all i}. Call x good if x_i − a_i − Lk_i ∈ [D, L−D) for all i, where τ_k is the cell with
x ∈ τ_k. For fixed x and a uniformly distributed in [0,L)^n the probability that x is not good is at most n·2D/L = 1/2. By
Fubini we can fix a such that the good points of V have measure at least m(V)/2.

Let F_k = {β ∈ F : β^{**} ⊂ τ_k} and V_k = V ∩ ∪F_k ⊂ τ_k. Let x ∈ V be good, x ∈ τ_k, and let β = B(y,r) ∈ F contain x. For
z ∈ β^{**} we have |z_i − x_i| ≤ |z−y| + |y−x| < (n+2)r < n² + 2n = D, so z ∈ τ_k. Hence β ∈ F_k and x ∈ V_k. Therefore
Σ_k m(V_k) ≥ m(V)/2.

*Step 2: selection in one cell.* Fix k with m(V_k) > 0. Let Y be the set of all z ∈ τ_k for which every n(z_i − a_i) is an integer. Then |Y| = (nL)^n,
and for every x ∈ τ_k there is z ∈ Y with |x−z| ≤ Σ_i|x_i−z_i| < 1. Put η = n^n; then

(3) 0 ≤ η m(β) g_β ≤ 1 for every ball β.

Suppose β_1, …, β_{j−1} ∈ F_k are already selected (j ≥ 1). Put V' = V_k \ (β_1 ∪ ⋯ ∪ β_{j−1}). If m(V') ≤ m(V_k)/2, stop.
Otherwise let G = Σ_{i<j} m(J_i) g_{β_i}, Ψ = Σ_{z∈Y} exp(ηG(z)), and for β ∈ F_k let
Ψ_β = Σ_{z∈Y} exp(ηG(z) + ηm(β∩V')g_β(z)) (the value of the potential if β is selected next).

*Claim.* There is β ∈ F_k with m(β∩V') > 0 and Ψ_β ≤ Ψ exp(8ηK_1 m(β∩V')/m(V_k)).

Select such a ball as β_j. *Proof of the claim.* Let E_β (β ∈ F_k) be disjoint measurable sets with E_β ⊂ β, ∪E_β = V', and take
θ from Lemma 2 for F_k, V' and these sets. Put p_β = θ_β m(E_β)/m(β∩V') if m(E_β) > 0, and p_β = 0 otherwise. By (3) and
e^t − 1 ≤ 2t for 0 ≤ t ≤ 1, and then by (2),

Σ_β p_β(Ψ_β − Ψ) ≤ 2η Σ_{z∈Y} e^{ηG(z)} Σ_β p_β m(β∩V') g_β(z) = 2η Σ_{z∈Y} e^{ηG(z)} Σ_β θ_β m(E_β) g_β(z) ≤ 2ηK_1Ψ.

By (1), Σ_β p_β m(β∩V') = Σ_β θ_β m(E_β) ≥ m(V')/2 ≥ m(V_k)/4. So

Σ_β p_β(Ψ_β − Ψ) ≤ (8ηK_1Ψ/m(V_k)) Σ_β p_β m(β∩V'), and the last sum is positive.

Hence some β with p_β > 0 satisfies Ψ_β − Ψ ≤ (8ηK_1Ψ/m(V_k)) m(β∩V'). For it m(β∩V') ≥ m(E_β) > 0, and 1+t ≤ e^t gives the
claim. ∎(Claim)

A selected ball has m(β∩V') > 0 at its selection, so it was not selected before; the process stops after at most |F_k| steps, with
m(V_k ∩ ∪β_j) ≥ m(V_k)/2. Here J_j = β_j ∩ V' = (β_j∩V) \ (β_1∪⋯∪β_{j−1}), because β_j ∩ V ⊂ V_k. The J_j are disjoint
subsets of V_k, so at the end the potential is at most |Y| exp(8ηK_1 Σm(J_j)/m(V_k)) ≤ |Y| e^{8ηK_1}. Each term of the
potential is at most the whole sum, hence for the final G

G(z) ≤ 8K_1 + η^{−1} log|Y| for all z ∈ Y.

Here nL = 4n²(n²+2n) ≤ 8n⁴ (n ≥ 2), so η^{−1}log|Y| ≤ n^{1−n} log(8n⁴), which is < 3 for n = 2 and decreases with n. Since
K_1 > 40, G ≤ 9K_1 on Y.

Let x ∈ τ_k and z ∈ Y with |x−z| < 1. If x ∈ β_j^{**}, then |z−y_j| < (n+1)r_j + 1 ≤ (n+2)r_j (because r_j ≥ 1), so z ∈ β_j^{***}.
Hence Σ_j (m(J_j)/m(β_j^*)) χ_{β_j^{**}}(x) ≤ G(z) ≤ 9K_1. For x ∉ τ_k the left side is 0, because β_j^{**} ⊂ τ_k.

*Step 3.* Do Step 2 for each of the finitely many k with m(V_k) > 0, and write the selected sequences one after the other. Balls
from different cells are disjoint, so the sets J_j do not change. (i) follows from Σ_k m(V_k)/2 ≥ m(V)/4. For (ii), at each
point x only the balls of one cell contribute. ∎

### 2.3 All radii

*n = 1.* A finite family of bounded open intervals has a subfamily with the same union such that no point lies in more than two of
its members. Here B_j^* = B_j, so (A) and (B) hold with the constants 1 and 2 ≤ 2W.

*n ≥ 2.* Let F be the given finite collection. By scaling all radii are ≥ 1. Let
L_ℓ = {β ∈ F : n^ℓ ≤ r_β < n^{ℓ+1}}, ℓ = 0, 1, …, ℓ_0. We go through ℓ = ℓ_0, ℓ_0−1, …, 0 and select an ordered family S_ℓ ⊂ L_ℓ;
the balls of S_ℓ are placed after those of S_{>ℓ} = ∪_{i>ℓ} S_i. For the selected balls β_j let I_j = β_j \ ∪_{i<j} β_i. At
stage ℓ let U_{>ℓ} = ∪S_{>ℓ} and

Γ_{>ℓ} = Σ_{β_j∈S_{>ℓ}} (m(I_j)/m(β_j^*)) χ_{β_j^{**}},

F_ℓ = {β ∈ L_ℓ : Γ_{>ℓ}(centre of β) ≤ 1}, D_ℓ = L_ℓ \ F_ℓ, V_ℓ = (∪F_ℓ) \ U_{>ℓ}.

Let S_ℓ be the sequence given by Lemma 3 for R = n^ℓ, F_ℓ and V_ℓ. For β_j ∈ S_ℓ the increment is
I_j = (β_j \ U_{>ℓ}) \ (earlier balls of S_ℓ) = J_j, because β_j \ U_{>ℓ} = β_j ∩ V_ℓ. (This is the selection rule of [SS],
used between the bands only; inside a band Lemma 3 replaces it.)

Let S = ∪S_ℓ and U = ∪S.

*Proof of (A).* Let β ∈ D_ℓ, with centre y and radius r, and x ∈ β. If y ∈ β_j^{**} for some β_j = B(y_j,r_j) ∈ S_{>ℓ}, then
r < n^{ℓ+1} ≤ r_j and |x−y_j| < (n+1)r_j + r < (n+2)r_j. So

Σ_{β_j∈S} (m(I_j)/m(β_j^*)) χ_{β_j^{***}}(x) ≥ Γ_{>ℓ}(y) > 1 for all x ∈ ∪_ℓ ∪D_ℓ.

Integration gives m(∪_ℓ∪D_ℓ) ≤ Σ_j m(I_j)((n+2)/n)^n ≤ e² m(U). Next, ∪F_ℓ ⊂ U ∪ V_ℓ, and by Lemma 3(i)
m(V_ℓ) ≤ 4 Σ_{β_j∈S_ℓ} m(I_j). So m(∪_ℓ∪F_ℓ) ≤ m(U) + 4Σ_{β_j∈S} m(I_j) = 5m(U). Together m(∪F) ≤ (5+e²)m(U) ≤ 13 m(U).

*Proof of (B).* Let x lie in at least one β_j^*, β_j ∈ S. Let ℓ be the smallest index such that x ∈ β_k^* for some β_k ∈ S_ℓ. By
Lemma 3(ii) the balls of S_ℓ contribute at most 9K_1 to the sum in (B) at x, and so do the balls of S_{ℓ+1}. Let β_j ∈ S_i with
i ≥ ℓ+2 and x ∈ β_j^*. Then nr_k < n^{ℓ+2} ≤ r_j, so |y_k − y_j| < nr_k + nr_j ≤ (n+1)r_j, i.e. y_k ∈ β_j^{**}. Hence the
balls of S_{≥ℓ+2} contribute at most Γ_{>ℓ}(y_k) ≤ 1, because β_k ∈ F_ℓ. The total is at most 18K_1 + 1 ≤ 19K_1 = 38e³W. ∎

## 3. Remarks

1. *A selection rule that is optimal for every B.* The rule in Step 2 ("take next the ball for which the relative increase of the
   potential per newly covered measure is smallest") does not use the number W. It is a new selection process in the sense of
   Aldaz's remark, and by the converse part of Theorem 1 no selection process has a worst case that is better by more than
   an absolute factor.
2. *Why the individual balls do no harm.* The weights of Lemma 2 are rounded to a true subcollection without loss because one ball
   changes the sum in (2.13) by at most n^{−n}, while only n^{O(n)} test points matter. With undilated balls (B_j in place of
   B_j^*) this argument is not available.
3. In [NaTa, Theorem 1.4] (read in the TeX source of arXiv:0912.1140) there is, for each n ≥ 2, an Abelian group with an invariant
   measure and an invariant metric, Ahlfors–David n-regular with constant 81, for which the weak type constant is ≥ c n log n.
   So for an improvement of (2.13) in the general case the geometry of R^n has to enter; Theorem 1 says that it has to enter
   through C_{1,∞}(B).
4. *Closed balls.* Theorem 1 is stated for open balls, as in [SS]. For closed balls apply it to the open balls with radii
   (1+ε)r_α. For some sequence ε → 0 the selected indices and their order are constant, and (A), (B) pass to the limit (the
   measures of finite unions of the balls are continuous in ε at 0, and closed balls lie in the enlarged open ones).

## 4. What this does and does not settle

- **Settled:** for the Euclidean ball Bourgain's hope is true: (2.13) holds with Cn (only refereed results are used). If
  arXiv:2612.15441 is correct, it holds with an absolute constant.
- **Settled:** for each B the best constant in (2.13), with an absolute constant in (2.12), is C_{1,∞}(B) up to absolute
  factors. So the covering lemma loses nothing against the maximal inequality, and "improve (2.13)" and "improve
  C_{1,∞}(B) ≤ Cn log n" are the same problem for every class of bodies.
- **Not settled:** whether C_{1,∞}(B) = o(n log n), or O(n), for all symmetric convex bodies (or for cubes). Theorem 1 gives no
  new information on the size of C_{1,∞}(B) for any B: its direct part goes from the maximal inequality to the covering
  estimate. In particular it does not give a covering proof of the bound Cn for Euclidean balls that is independent
  of the heat semigroup.
- The constants 13 and 38e³ are not optimized and have no meaning.

## 5. Sources and credit

- [SS] E. M. Stein, J.-O. Strömberg, *Behavior of maximal functions in R^n for large n*, Ark. Mat. 21 (1983), 259–269. Read:
  Theorem 1, the Lemma and its proof (pp. 260–263), Theorem 3 (p. 264). The converse part of Theorem 1 and the
  selection rule in 2.3 are theirs.
- [HNR] P. Hagelstein, F. Nazarov, B. Radillo-Murguia, *Covering lemmas associated to maximal operators of weak type*,
  arXiv:2610.30327 (21 October 2026, preprint). Read completely. Theorem 2 and Corollary 1: for the uncentred maximal operator
  of a basis, weak type (1,1) is equivalent to a covering property; the proof uses linear programming duality. The idea
  to get coverings from a weak type inequality by LP duality is theirs (Lemma 2 above is a variant of it). Their result does not
  contain Theorem 1: the operator is uncentred, there are no increments and no n-fold balls, and the selected balls cover only
  a part ≥ 1/(256γ²) of the union, γ = the weak type constant (end of the proof of their Lemma 3 with Φ(x) = x), while
  (2.12) asks for an absolute constant.
- [Al] J. M. Aldaz, *The Stein Strömberg covering theorem in metric spaces*, arXiv:1605.05596v2. Read: Section 4.
- [NaTa] A. Naor, T. Tao, arXiv:0912.1140. Read: Theorem 1.4.
- D. Spector, C. B. Stockdale, arXiv:2609.05377v2 (Theorem 1.1 read; unrefereed; the authors report AI assistance);
  Z. Wang, J. Yu, F. Zhang, X. Zhang, S. Zhao, arXiv:2612.15441 (Theorem B read; unrefereed). Mentioned only.
- Literature search of 22 December 2026 (see NOTE.md): no paper found that improves (2.13) for some body or derives it from the weak
  type inequality.

## Corrections after the audit (22 December 2026)

Audit (`AUDIT.md`): valid with minor fixes. Blind reconstruction (`BLIND.md`): reconstructed, with better constants (5 and 131) and a different proof. The numbers are those of `AUDIT.md`, Section 7. Where the text above differs, the following holds.

1. Scope. (2.13) holds with Cn for Euclidean balls. For general B an improvement of (2.13) is equivalent to an improvement of C_{1,inf}(B) <= C n log n and stays open. The covering estimate is deduced here from the maximal inequality; it gives no new bound for the maximal operator. Aldaz does not ask "the same thing": he asks for an additional selection process that improves the bounds.
2. Status: partial progress. The problem stays open.
3. Credit. Lemma 2 is the dual form of a weak type inequality (N. X. Uy 1979; A. M. Davie and B. Oksendal 1982, Lemma 2; see J. Verdera, arXiv:2109.06690). The way to join the bands in Section 2.3 is known from A. Criado and F. Soria, J. Funct. Anal. 265 (2013) 2553-2583, proof of Theorem 2.1 (localization theorem of A. Naor and T. Tao). Close in technique: arXiv:2612.15441, Lemma 3.56; for p > 1, A. Cordoba and R. Fefferman, Ann. of Math. 102 (1975) 95-100. New: the step to a true subcollection with its own increments I_j, and the equivalence for (2.12) and (2.13).
4. Whenever the best constant in (2.13) is mentioned, the constant in (2.12) is a fixed number (13 above, 5 in the blind reconstruction).
5. The sentence of the IHES survey is quoted from the problem sheet.
6. Corollary 2: Theorem 3 of Stein and Stromberg is written for large n; for each of the remaining n the constant is finite.
7. The gain is one of order only: with these constants the bound is smaller than that of Stein and Stromberg only for extremely large n.
