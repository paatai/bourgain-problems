# CONSTRUCTOR — parallels at heights with rational square

Constructor worker, hunt 2026-12-20, target P246 (remaining part): Bourgain–Rudnick,
arXiv:1003.1743, §1.4: *whether the other parallels (besides the equator) lie on nodal sets of
infinitely many eigenfunctions* of the round sphere S².

Everything below is proved in this file, from standard facts listed in §1.4. The proof of
Theorem A uses one finite computation (§11). That computation uses exact rationals and
interval-arithmetic logarithms; the script is `scripts/exceptional.py` and its output is
`out/exceptional.txt`. All other computations (§12) are consistency checks and are not used
in any proof.

---------------------------------------------------------------------------------------------

## 1. Statements

### 1.1 Notation

For integers 0 ≤ r ≤ ℓ put n = ℓ − r = 2M + δ with δ ∈ {0,1}, and for 0 ≤ k ≤ M

  a_k = (2ℓ−2k)! / ( k! (ℓ−k)! (n−2k)! ),   Q_{ℓ,r}(y) = Σ_{k=0}^{M} (−1)^k a_k y^{M−k}.

Let κ = gcd(a_0,…,a_M), ã_k = a_k/κ, Q̃ = Q/κ ∈ Z[y] (primitive, degree M, leading coefficient
ã_0, constant term (−1)^M ã_M). By Lemma 2.1, P_ℓ^{(r)}(x) = 2^{−ℓ} x^δ Q_{ℓ,r}(x²), where
P_ℓ^{(r)} is the r-th derivative of the Legendre polynomial P_ℓ. For y0 ∈ (0,1) put

  Z(y0) = { (ℓ, r) : 0 ≤ r ≤ ℓ, Q_{ℓ,r}(y0) = 0 }.

s(m) is the binary digit sum, v_p is the p-adic valuation (also of rationals), and
{x} = x − ⌊x⌋.

### 1.2 Results

**Theorem A.** For every rational y0 ∈ (0,1), the set Z(y0) is finite.

**Corollary B (P246 for heights with rational square).** Let t0 ∈ (−1,1), t0 ≠ 0, with
t0² ∈ Q; for example any rational t0 ≠ 0. Then only finitely many eigenvalues ℓ(ℓ+1) of the
Laplacian on S² have a nonzero eigenfunction vanishing identically on the parallel
{z = t0}. Equivalently, all eigenfunctions vanishing on this parallel lie in a finite sum of
eigenspaces. The same holds for every circle on S² whose plane has distance |t0| from the
centre. The equator t0 = 0 lies in the nodal set of an eigenfunction for every ℓ ≥ 1, and a
parallel with transcendental t0 lies in no nodal set at all. Hence, among all parallels whose
height is transcendental or has rational square, the equator is the only one in the nodal sets
of eigenfunctions with infinitely many eigenvalues.

**Corollary C (cones).** Let ξ > 0 be rational. Only finitely many degrees ℓ admit a nonzero
homogeneous harmonic polynomial h ∈ R[x,y,z] of degree ℓ divisible by x² + y² − ξz². For
ξ = 2, degrees 2 and 5 occur, and no other degree ℓ ≤ 400 does. The last claim is an exact,
computer-assisted check (§12: exact factorisation over Z) and is not part of the proof of
Theorem A.

**Theorem D (elementary facts, all ℓ).** Let y0 = b/c ∈ (0,1) with gcd(b, c) = 1.
1. If b or c is even, then Z(y0) = ∅.
2. If (ℓ, r) ∈ Z(y0), then r² < (1 − y0) ℓ(ℓ+1).
3. Z(y0) has no element with n ≤ 1. It has at most one element with n = 2, namely
   ℓ = (1/y0 + 1)/2 if that is an integer, and at most one with n = 3, namely
   ℓ = (3/y0 + 1)/2 if that is an integer.

### 1.3 Structure of the proof of Theorem A

Write y0 = b/c. By Theorem D(1) we may assume b and c odd. At a root with M ≥ 2 the number
N = c^{M−2} Q̃'(y0) is a nonzero integer. We bound log|N| from below by a Sonine monotonicity
argument (§3) and from above prime by prime (§§4–8). The upper bounds come from the classical
Christoffel identity σH'Q_H = lc(H)²K at roots of an orthogonal polynomial, at odd p, at
p | c (a reversal trick), at p = 2 (after the change of variables y = 1 − 4s), and from the
differential equation at large p. A new floor-function lemma (Lemma 7.1) shows that the local
bounds exceed v_p(ã_M) by at most 1 at medium primes. The archimedean bound contains
log ã_M, and so log ã_M cancels. The prime number theorem then turns the comparison into the
inequality Ψ_{y0}(m) ≤ 0 for a piecewise linear function of m = lim M/ℓ (§10). This
inequality is false on the admissible range of m: trivially for all y0 except 1/3, 1/5, 3/7,
and for these three by the finite check of §11.

### 1.4 Standard facts used without proof

- Legendre's formula v_p(m!) = Σ_{i≥1} ⌊m/p^i⌋, and v_2(m!) = m − s(m). Kummer:
  v_2(C(M,k)) = s(k) + s(M−k) − s(M).
- Hermite's identity ⌊x⌋ + ⌊x + 1/2⌋ = ⌊2x⌋, and ⌊u⌋ + ⌊v⌋ ≤ ⌊u + v⌋ ≤ ⌊u⌋ + ⌊v⌋ + 1.
- Gauss's lemma: products of primitive polynomials in Z[y] are primitive.
- Orthogonal polynomials for a positive weight on (0,1): orthonormal polynomials exist and
  satisfy a three-term recurrence. The degree-M one has M simple zeros in (0,1). Gauss
  quadrature with weights λ_i = I[ℓ_i] is exact in degree ≤ 2M−1 (proof: divide by the
  orthogonal polynomial). See DLMF §3.5(v), eqs. 3.5.18 and 3.5.20_1, read in `refs/dlmf_3.5.html`.
- The Legendre equation (1−x²)P'' − 2xP' + ℓ(ℓ+1)P = 0, and the orthogonality of
  associated Legendre functions of fixed order (Sturm–Liouville).
- Prime number theorem θ(x) = Σ_{p≤x} log p = x + o(x), and Chebyshev's bound θ(x) ≤ x log 4.

---------------------------------------------------------------------------------------------

## 2. Reduction and algebraic preliminaries

**Lemma 2.1.** P_ℓ^{(r)}(x) = 2^{−ℓ} x^δ Q_{ℓ,r}(x²).

*Proof.* Start from P_ℓ(x) = 2^{−ℓ} Σ_k (−1)^k C(ℓ,k) C(2ℓ−2k, ℓ) x^{ℓ−2k}. Differentiating r
times multiplies x^{ℓ−2k} by (ℓ−2k)!/(ℓ−2k−r)! and lowers the exponent to n−2k; terms with
n − 2k < 0 vanish. Finally C(ℓ,k) C(2ℓ−2k,ℓ) (ℓ−2k)!/(n−2k)! = a_k, and
x^{n−2k} = x^δ (x²)^{M−k}. ∎ (Exact check: `scripts/check_reduction.py`.)

**Lemma 2.2 (reduction).** Let t0 ∈ (−1,1). The eigenspace of eigenvalue ℓ(ℓ+1) contains a
nonzero function vanishing on {z = t0} iff P_ℓ^{(r)}(t0) = 0 for some 0 ≤ r ≤ ℓ. For
t0 ≠ 0 this means (ℓ, r) ∈ Z(t0²).

*Proof.* Write F = Σ_{|m|≤ℓ} c_m Y_ℓ^m with Y_ℓ^m = P_ℓ^{|m|}(cos θ) e^{imφ} (up to
normalisation). Here P_ℓ^{m}(t) = (−1)^m (1−t²)^{m/2} P_ℓ^{(m)}(t). On the parallel,
F = Σ c_m P_ℓ^{|m|}(t0) e^{imφ}. This vanishes for all φ iff c_m P_ℓ^{|m|}(t0) = 0 for all m.
Since 1 − t0² ≠ 0, the claim follows. The last sentence uses Lemma 2.1. ∎

So Corollary B follows from Theorem A: finitely many pairs (ℓ, r) give finitely many ℓ, and
each eigenspace is finite-dimensional. Transcendental t0 are never roots, since P_ℓ^{(r)} has
rational coefficients. For t0 = 0 take r = ℓ − 1.

*Proof of Corollary C from Theorem A.* The quadratic form q_ξ = x² + y² − ξz² is irreducible
and indefinite, with nonsingular real points. So its real zero set (the cone) is Zariski dense
in its complex zero set, and a polynomial vanishing on the cone is divisible by q_ξ. For
homogeneous h, vanishing on the cone means vanishing on S² ∩ cone, i.e. on the two parallels
z = ±(1+ξ)^{−1/2}. By Lemma 2.2 applied mode by mode, using
P_ℓ^{(r)}(−t) = ±P_ℓ^{(r)}(t), this happens iff some (ℓ, r) ∈ Z(1/(1+ξ)), and
1/(1+ξ) ∈ Q ∩ (0,1). For ξ = 2 we get y0 = 1/3. The pairs (2,0) and (5,2) lie in Z(1/3),
since P_2 = (3x²−1)/2 and P_5'' = (105/2)x(3x²−1). ∎

**Lemma 2.3 (parity).** v_2(a_k) = r + δ + s(k) + s(M−k). Hence κ_2 := v_2(κ) = r + δ + s(M),
v_2(ã_k) = v_2(C(M,k)), Q̃ ≡ (1+y)^M (mod 2), and v_2(ã_0) = v_2(ã_M) = 0.

*Proof.* Use v_2(m!) = m − s(m) and s(2m) = s(m): v_2(a_k) = r + s(k) + s(n−2k), and
s(n−2k) = s(2(M−k)+δ) = s(M−k) + δ. The minimum over k is attained at k = 0, and then
apply Kummer. ∎

*Proof of Theorem D(1).* If Q̃(b/c) = 0 then Σ_k (−1)^k ã_k b^{M−k} c^k = 0. Suppose c is even
(so b is odd). Modulo 2 every term with k ≥ 1 vanishes, leaving ã_0 b^M ≡ 1, a contradiction.
If b is even, only the term ã_M c^M ≡ 1 survives, again a contradiction. For M = 0, Q is a
nonzero constant. ∎

*Proof of Theorem D(3).* For n ≤ 1, Q is constant. For n = 2, Q = a_0 y − a_1 with
a_1/a_0 = 1/(2ℓ−1). For n = 3, a_1/a_0 = 3/(2ℓ−1). ∎

**Lemma 2.4 (Jacobi equation and orthogonality).** Let w(y) = y^{α}(1−y)^{β} on (0,1), with
α = δ − 1/2 and β = r. Then
(i) 2y(1−y)Q'' + [(2δ+1) − (2δ+2r+3)y]Q' + M(2M+2δ+2r+1)Q = 0;
(ii) ∫_0^1 Q(y) y^j w(y) dy = 0 for 0 ≤ j < M.
So Q is the degree-M orthogonal polynomial for w. Its zeros are simple and lie in (0,1).

*Proof.* (i) Differentiating the Legendre equation r times gives
(1−x²)f'' − 2(r+1)xf' + n(ℓ+r+1)f = 0 for f = P_ℓ^{(r)}. Substitute f = x^δ Q(x²); since
δ(δ−1) = 0,
f'' = (4δ+2)x^δQ' + 4x^{δ+2}Q''. Dividing by 2x^δ gives the stated equation, using
(1/2)[n(ℓ+r+1) − 2(r+1)δ] = M(2M+2δ+2r+1). This is an exact computation; it is also checked
in `scripts/lemmas_exact.py` [L2].
(ii) For fixed r the operator (1−x²)^{−r}((1−x²)^{r+1} f')' is symmetric for (1−x²)^r dx, and
the P_ℓ^{(r)} (ℓ ≥ r) are its eigenfunctions with distinct eigenvalues. Hence P_ℓ^{(r)} is
orthogonal to all polynomials of degree < n. Take g = x^δ x^{2j} with j < M and substitute
y = x² in ∫_{−1}^1 x^δ Q(x²) g(x) (1−x²)^r dx = 0. ∎

**Lemma 2.5 (the integer N).** Let y0 = b/c ∈ (0,1) with gcd(b,c) = 1, Q̃(y0) = 0 and
M ≥ 2. Then N := c^{M−2} Q̃'(y0) is a nonzero integer.

*Proof.* By Gauss's lemma, Q̃ = (cy − b)T with T ∈ Z[y] of degree M−1. Then
Q̃'(y0) = cT(y0), so N = c^{M−1}T(b/c) ∈ Z. N ≠ 0 because roots are simple (Lemma 2.4). ∎

---------------------------------------------------------------------------------------------

## 3. Archimedean lower bound

Put u(x) = (1−x²)^{r/2} f(x) with f = P_ℓ^{(r)}. Then u satisfies
((1−x²)u')' + (ℓ(ℓ+1) − r²/(1−x²))u = 0. Write A(x) = 1−x² and
B(x) = ℓ(ℓ+1) − r²/(1−x²); then AB = ℓ(ℓ+1)(1−x²) − r², which is strictly decreasing on
[0,1) when ℓ ≥ 1.

**Lemma 3.1 (forbidden region = Theorem D(2)).** If f(x0) = 0 with x0 ∈ (0,1), then
AB(x0) > 0, i.e. r² < (1−x0²)ℓ(ℓ+1).

*Proof.* For r = 0 this is clear. Let r ≥ 1 and suppose AB(x0) ≤ 0, so B < 0 on (x0, 1).
Multiply the equation by u and integrate over [x0, 1). The boundary terms vanish:
u(x0) = 0, and (1−x²)uu' = O((1−x)^r) as x → 1. Also Bu² = O((1−x)^{r−1}) is integrable.
This gives −∫(1−x²)u'² + ∫ B u² = 0. Both terms are ≤ 0, so u ≡ 0 on (x0,1), which is
impossible. ∎

**Lemma 3.2 (Sonine).** Let x0 = √y0 ∈ (0,1) be a zero of f. Then

  f'(x0)² ≥ T1 · 2^{−2ℓ} a_M² / ( (1−x0²)^{r+2} (ℓ(ℓ+1) − r²)^δ ),   T1 = AB(x0) > 0.

*Proof.* Let Φ = u² + (Au')²/(AB) on [0, x0]; AB > 0 there by Lemma 3.1 and monotonicity.
Using (Au')' = −Bu we get Φ' = −(Au')² (AB)'/(AB)² ≥ 0, because (AB)' = −2ℓ(ℓ+1)x ≤ 0. So
Φ(x0) ≥ Φ(0). At x0, Φ = (1−x0²)^{r+2} f'(x0)²/T1. At 0, f(0) = 2^{−ℓ}(−1)^M a_M if δ = 0;
if δ = 1, f'(0) = 2^{−ℓ}(−1)^M a_M and u(0) = 0. Hence Φ(0) ≥ 2^{−2ℓ} a_M² when δ = 0, and
Φ(0) = 2^{−2ℓ} a_M²/(ℓ(ℓ+1) − r²) when δ = 1. ∎

**Corollary 3.3 (lower bound for N).** In the situation of Lemma 2.5, let
T := ℓ(ℓ+1)(c−b) − c r². Then T is an integer and T ≥ 1. Moreover

  log|N| ≥ (M − 2 + δ/2) log c − ((δ+1)/2) log b − log 2 + ½ log T + ((r+2)/2) log(c/(c−b))
           + log ã_M − (δ/2) log(ℓ(ℓ+1) − r²).                                        (3.1)

*Proof.* We have T = c·T1 > 0. From f = 2^{−ℓ}x^δ Q(x²) and Q(y0) = 0 we get
f'(x0) = 2^{1−ℓ} x0^{δ+1} Q'(y0) and |N| = c^{M−2}|Q'(y0)|/κ. Insert Lemma 3.2 and use
a_M/κ = ã_M. ∎

---------------------------------------------------------------------------------------------

## 4. The root identity

Let α, β > −1, w = y^α(1−y)^β on (0,1), I[g] = ∫g w / ∫w, μ_j = I[y^j], σ(y) = y(1−y). Let
H be a polynomial of degree M ≥ 1 orthogonal (w.r.t. I) to all polynomials of lower degree.
Put Q_H(t) = I_s[(H(t) − H(s))/(t − s)].

**Lemma 4.1 (moments).** μ_j = (α+1)_j/(α+β+2)_j. Also I[(1−y)^j] = (β+1)_j/(α+β+2)_j.

*Proof.* Beta integrals: μ_j = B(α+1+j, β+1)/B(α+1, β+1). ∎

**Lemma 4.2 (root identity).** For every zero y_i of H,

  σ(y_i) H'(y_i) Q_H(y_i) = (2M + α + β + 1) I[H²].

*Proof.* Let p_k = γ_k y^k + … (γ_k > 0) be the orthonormal polynomials, with recurrence
y p_k = ρ_{k+1}p_{k+1} + β_k' p_k + ρ_k p_{k−1}, where ρ_k = γ_{k−1}/γ_k. Because I[H²] scales
with lc(H)², it suffices to treat H = p_M, i.e. I[H²] = 1. Let y_i be a zero,
L_i(s) = p_M(s)/((s−y_i)p_M'(y_i)), and λ_i = I[L_i] the Gauss weights.

(a) Q_H(y_i) = I_s[p_M(s)/(s − y_i)] = p_M'(y_i) λ_i.

(b) g(s) = p_M(s)/(s − y_i) has degree M−1 and leading coefficient γ_M, so
I[g p_{M−1}] = γ_M/γ_{M−1} = 1/ρ_M. By Gauss quadrature (degree 2M−2 ≤ 2M−1),
I[g p_{M−1}] = Σ_j λ_j g(y_j)p_{M−1}(y_j) = λ_i p_M'(y_i) p_{M−1}(y_i). Hence
λ_i p_M'(y_i) p_{M−1}(y_i) = 1/ρ_M.

(c) Structure relation. Since (σw)' = τw with τ = (α+1) − (α+β+2)y, and σw vanishes at 0
and 1, integration by parts gives I[σ p_M' g] = −I[p_M(σg' + τg)] for every polynomial g.
For deg g ≤ M−2 this vanishes, so σ p_M' = A' p_{M+1} + B' p_M + C' p_{M−1} with:
A' = lc(σ p_M')/γ_{M+1} = −M ρ_{M+1}, and
C' = I[σ p_M' p_{M−1}] = −I[p_M(σ p_{M−1}' + τ p_{M−1})] = (M+α+β+1) ρ_M. (The polynomial
σp_{M−1}' + τp_{M−1} has degree M and leading coefficient −(M+α+β+1)γ_{M−1}, and
I[p_M y^M] = 1/γ_M.) At y_i the recurrence gives ρ_{M+1}p_{M+1}(y_i) = −ρ_M p_{M−1}(y_i).
Therefore σ(y_i) p_M'(y_i) = (A'(−ρ_M/ρ_{M+1}) + C') p_{M−1}(y_i) = (2M+α+β+1) ρ_M p_{M−1}(y_i).

Combining (a), (c) and (b):
σ(y_i)p_M'(y_i)Q_H(y_i) = σ(y_i) p_M'(y_i)² λ_i = (2M+α+β+1) ρ_M p_{M−1}(y_i) p_M'(y_i) λ_i
= 2M+α+β+1. ∎

**Lemma 4.3 (the constant).** I[H²] = lc(H)² h_M with
h_M = M!(α+1)_M(β+1)_M / ((α+β+2)_{2M}(M+α+β+1)_M). Hence at every zero of H

  σ H' Q_H = lc(H)² K,   K = (2M+α+β+1) h_M = M!(α+1)_M(β+1)_M(α+β+2)_{M−1} / ((α+β+2)_{2M−1})².

*Proof.* Rodrigues: R := w^{−1}(d/dy)^M[y^{M+α}(1−y)^{M+β}] is a polynomial of degree M with
leading coefficient (−1)^M(M+α+β+1)_M (Leibniz and Vandermonde). Integrating by parts M times
shows R is orthogonal to lower degrees; boundary terms vanish because all derivatives of order
< M vanish at 0 and 1, as α+1, β+1 > 0. So the monic orthogonal polynomial is
π_M = (−1)^M R/(M+α+β+1)_M, and

  ∫π_M² w = ∫π_M y^M w = M! B(M+α+1, M+β+1)/(M+α+β+1)_M.

Divide by B(α+1,β+1). The second expression for K follows from
(α+β+2)_{2M} = (α+β+2)_{2M−1}(2M+α+β+1) and
(α+β+2)_{2M−1} = (α+β+2)_{M−1}(M+α+β+1)_M. ∎

Exact checks: `scripts/check_identity.py` checks the congruence σH'Q_H ≡ lc²K (mod H) for
2 ≤ ℓ ≤ 25 and all r (`out/check_identity.txt`). [L3] of `scripts/lemmas_exact.py` checks
K = (2M+α+β+1)I[π_M²] for ℓ ≤ 60. `scripts/chain_at_roots.py` checks the identity exactly at
every rational root found.

The identity is the classical formula for Gauss–Jacobi weights. A version is Lemma
"jacobi-wronskian" of K.-H. Nguyen-Dang, arXiv:2611.35364v2 (unrefereed; the author discloses
AI assistance), proved there by a Wronskian at infinity. The proof above is independent.

**Application.** For Q = Q_{ℓ,r} we have α = δ − 1/2 and β = r (Lemma 2.4), so

  μ_j = (δ+½)_j/(r+δ+3/2)_j,   K = M!(δ+½)_M(r+1)_M(r+δ+3/2)_{M−1}/((r+δ+3/2)_{2M−1})²,

and we apply Lemmas 4.2–4.3 to H = Q̃ (lc = ã_0). For a prime p define

  η_p = min_{0≤j≤2M−1} v_p(μ_j),   E_p = v_p(ã_0² K) − η_p,   J_p = E_p − v_p(ã_M).

---------------------------------------------------------------------------------------------

## 5. Odd primes

Let y0 = b/c (b, c odd, coprime) be a root of Q̃, M ≥ 2, and N as in Lemma 2.5.

**Proposition 5.1 (p ∤ c).** For odd p ∤ c: v_p(N) ≤ E_p − v_p(b(c−b)) ≤ E_p.

*Proof.* Here v_p(N) = v_p(Q̃'(y0)), and σ(y0) = b(c−b)/c² has v_p = v_p(b(c−b)). The
identity gives v_p(Q̃'(y0)) = v_p(ã_0²K) − v_p(σ(y0)) − v_p(Q_H(y0)). Since
Q_H(t) = Σ_i h_i Σ_{j<i} t^{i−1−j}μ_j with h_i ∈ Z and y0 p-integral, v_p(Q_H(y0)) ≥ η_p. ∎

**Proposition 5.2 (p | c; reversal, after Nguyen-Dang).** For odd p | c, with e = v_p(c):
v_p(N) ≤ E_p − e.

*Proof.* Put b' = 1/y0 = c/b, so v_p(b') = e > 0. Since H = Q̃ vanishes at 1/b',
H(s) = (1 − b's)q(s) with q(s) = Σ_k(Σ_{i≤k} h_i b'^{k−i})s^k ∈ Z_p[s] of degree M−1. Then
Q_H(y0) = I_s[H(s)/(s − y0)] = −b' I[q]. Also q(s)(1 − (b's)^M) = H(s)Σ_{j<M}(b's)^j, and H is
orthogonal to degree < M, so I[q] = b'^M I[s^M q]. Since deg(s^M q) ≤ 2M−1, we get
v_p(Q_H(y0)) ≥ e + Me + η_p. With v_p(σ(y0)) = −2e (as p ∤ b(c−b)),
v_p(Q̃'(y0)) ≤ v_p(ã_0²K) + 2e − (M+1)e − η_p = E_p − (M−1)e, and
v_p(N) = (M−2)e + v_p(Q̃'(y0)) ≤ E_p − e. ∎

(The reversal device, I[q] = b'^M I[s^M q], is the core of Lemma "projective-moment-budget"
in Nguyen-Dang, arXiv:2611.35364v2, lines 765–852 of the source; we reproduced it here.)

**Proposition 5.3 (large primes).** For odd p > M with p ∤ bc(c−b): v_p(N) = 0.

*Proof.* v_p(N) = v_p(T(y0)) with Q̃ = (cy − b)T. If p | T(y0), then ȳ0 = y0 mod p is a double
root of Q̃ mod p, so Q̃(ȳ0) = Q̃'(ȳ0) = 0. Differentiating the equation of Lemma 2.4(i)
k times gives

  2σQ^{(k+2)} + [2k(1−2y) + (2δ+1) − (2δ+2r+3)y]Q^{(k+1)} + [−2k(k−1) − k(2δ+2r+3) + M(2M+2δ+2r+1)]Q^{(k)} = 0.

Since 2σ(ȳ0) = 2b(c−b)/c² is a p-unit, induction gives Q̃^{(k)}(ȳ0) ≡ 0 for all k. For
k ≤ M < p, k! is a unit, so every Taylor coefficient Q̃^{(k)}(y0)/k! is ≡ 0 mod p. Then Q̃ ≡ 0
mod p, contradicting primitivity. ∎

---------------------------------------------------------------------------------------------

## 6. The prime 2

**Proposition 6.1.** Let e2 = v_2(c − b) ≥ 1, with b, c odd. Then

  v_2(N) ≤ B_2 := (M−1)·min(e2, 2) + 1 + max_{0≤j≤2M−1} s(r+j).

*Proof.* Let W(w) = Q̃(1−w) ∈ Z[w], which is primitive. W is the degree-M orthogonal
polynomial for (1−w)^α w^β. Lemma 2.4(i) with y = 1 − w becomes Gauss's equation with
parameters (−M, M+r+δ+½; r+1). Its polynomial solution is unique up to a scalar (the
coefficient recursion (k+1)(k+r+1)χ_{k+1} = (k−M)(k+M+r+δ+½)χ_k starts from χ_0), so
W_k = C_W·χ_k with χ_k = (−M)_k(M+r+δ+½)_k/((r+1)_k k!). Here
v_2(χ_k) = s(k)+s(M−k)−s(M) − 2k + s(r+k) − s(r), and, W being primitive,
v_2(C_W) = −min_k v_2(χ_k) ≥ −v_2(χ_M) = 2M − s(r+M) + s(r). Put

  g = min_k (v_2(W_k) + 2k),   S(s) = W(4s)/2^g ∈ Z_(2)[s].

Then g ≥ 2M − s(r+M) + min_k s(r+k) ≥ 2M − s(r+M).

*Identity for S.* Substitute y = 1 − 4s, u = 1 − 4u' in Lemma 4.3 (H = Q̃). We get
σ(y) = 4σ_S(s) with σ_S(s) = s(1−4s), H'(y) = −2^{g−2}S'(s) and Q_H(y) = −2^{g−2}Q_S(s).
Here Q_S(t) = I[(S(t)−S(u'))/(t−u')] is formed with the moments
μ^S_j = I[((1−y)/4)^j] = 4^{−j}(r+1)_j/(r+δ+3/2)_j. So at every root,

  σ_S S' Q_S = 2^{2−2g} ã_0² K.

S is orthogonal to degree < M for the pushforward functional. Valuations:
v_2(μ^S_j) = s(r) − s(r+j), so η_S := min_{j≤2M−1} v_2(μ^S_j) = s(r) − max_j s(r+j). Also
v_2(K) = 4M − 1 − s(M) − s(r+M) + s(r) (Legendre; the half-integer Pochhammers are 2^{−k}
times odd products), and v_2(ã_0) = 0 (Lemma 2.3).

The root is s0 = (1 − y0)/4, with v_2(s0) = e2 − 2, and W'(w0) = 2^{g−2}S'(s0), so
v_2(N) = v_2(Q̃'(y0)) = g − 2 + v_2(S'(s0)).

*Case e2 ≥ 2.* s0 is 2-integral and v_2(σ_S(s0)) = e2 − 2. As in Proposition 5.1,
v_2(Q_S(s0)) ≥ η_S. Hence

  v_2(N) ≤ g − 2 + (2 − 2g + v_2(K)) − (e2 − 2) − η_S
         = v_2(K) − g − η_S − e2 + 2 ≤ 2M + 1 − s(M) − e2 + max_j s(r+j),

which is ≤ 2(M−1) + 1 + max_j s(r+j).

*Case e2 = 1.* Then v_2(s0) = −1. Put b'' = 1/s0 = 4c/(c−b), so v_2(b'') = 1. The reversal
argument of Proposition 5.2 applied to S gives v_2(Q_S(s0)) ≥ (M+1)·1 + η_S, and
v_2(σ_S(s0)) = −1. Hence

  v_2(N) ≤ v_2(K) − g − M − η_S ≤ M − 1 − s(M) + max_j s(r+j) ≤ (M−1) + 1 + max_j s(r+j). ∎

---------------------------------------------------------------------------------------------

## 7. The key valuation lemma

For q = p^i (p odd) write F(x) = ⌊x/q⌋ and G(x) = ⌊x/q + 1/2⌋. By Hermite,
G(m) = F(2m) − F(m) = #{odd multiples of q in [1, 2m−1]}.

**Lemma 7.1.** For every odd prime p,

  J_p = 2v_p(a_0) − κ_p − v_p(a_M) + v_p(K) − η_p ≤ Σ_{i≥1, p^i ≤ 2ℓ} (1 + F_{p^i}(M) − G_{p^i}(M)).

In particular J_p ≤ ⌊log(2ℓ)/log p⌋. If p² > 2ℓ, then J_p ≤ 1 when {M/p} < 1/2 and J_p ≤ 0
when {M/p} ≥ 1/2.

*Proof.* Every valuation involved is a sum over levels q = p^i of floor expressions; write
v_q(X) for the level-q summand, so that v_p(X) = Σ_q v_q(X):
- v_p(m!) = Σ_q F(m);
- the odd product (2A+1)(2A+3)⋯(2B−1) has p-adic valuation Σ_q (G(B) − G(A)), since an odd
  number x has v_p(x) = #{i : p^i | x}.

Since −κ_p = max_k(−v_p(a_k)) ≤ Σ_q max_k(−v_q(a_k)), and similarly for −η_p, we have
J_p ≤ Σ_q J^{(q)}. Using v_q(a_k) = G(ℓ−k) − F(k) − F(n−2k), the factorisation of K from §4
and v_q(μ_j) = G(δ+j) − G(r+δ+1+j) + G(r+δ+1), the terms 2G(ℓ), G(ℓ−M) and G(r+δ+1) cancel
(note r+δ+M = ℓ−M and r+δ+2M = ℓ). This leaves

  J^{(q)} = T1 + T2 + T3 + T4,
  T1 = −2F(2M+δ) + 2F(M) + G(M+δ),     T2 = F(r+M) − F(r),
  T3 = max_{0≤k≤M} [F(k) + F(n−2k) − G(ℓ−k)],     T4 = max_{0≤j≤2M−1} [G(r+δ+1+j) − G(δ+j)].

*T1 ≤ −G(M).* By Hermite F(2M) = F(M) + G(M). If δ = 0 we are done. If δ = 1 and
G(M+1) = G(M) + 1, then q | 2M+1, so F(2M+1) = F(2M) + 1 and T1 = −G(M) − 1. Otherwise
G(M+1) = G(M) and T1 ≤ −2F(2M) + 2F(M) + G(M) = −G(M).

*T3 ≤ F(M) − F(r+M).* Put u = M − k, so ℓ − k = (r+M) + (u+δ). Then F(k) ≤ F(M) − F(u) and
G((r+M)+(u+δ)) ≥ F(r+M) + G(u+δ). It remains to show F(2u+δ) ≤ F(u) + G(u+δ). For δ = 0 this
is Hermite. For δ = 1, Hermite at x = (u+½)/q gives
F(2u+1) = ⌊(u+½)/q⌋ + ⌊(u+½)/q + ½⌋ ≤ F(u) + G(u+1).

*T4 ≤ F(r) + 1.* G(r+δ+1+j) − G(δ+j) counts odd multiples of q among the 2r+1 consecutive
integers [2(δ+j)+1, 2(δ+j)+2r+1]. Odd multiples of q are 2q apart, so there are at most
⌈(2r+1)/(2q)⌉ ≤ ⌊r/q + 1/(2q)⌋ + 1 = F(r) + 1 of them.

Summing: J^{(q)} ≤ −G(M) + (F(r+M) − F(r)) + (F(M) − F(r+M)) + F(r) + 1 = 1 + F(M) − G(M),
which is 1 if {M/q} < ½ and 0 otherwise. For q > 2ℓ all of F and G vanish on the arguments
that occur, so J^{(q)} = 0. ∎

Checks: [L4a] of `scripts/lemmas_exact.py` computes J_p from the exact integers and rationals
for ℓ ≤ 70, all r and all odd p < 2ℓ (56 485 cases): no violation, and equality in
28 378 cases. [L4b] checks the three piece bounds level by level. `scripts/check_Jp.py`
(ℓ ≤ 120) finds max J_p = 1 over p ≤ M with p² > 4ℓ.

---------------------------------------------------------------------------------------------

## 8. Primes between M and n

**Lemma 8.1.** Let p be a prime with M < p ≤ n and p² > 2ℓ, and put K0 = ⌊(n−p)/2⌋. Then
v_p(ã_M) = 1 if no odd multiple of p lies in [2ℓ−2M+1, 2ℓ−2K0−1], and v_p(ã_M) = 0
otherwise. In particular, if ⌊(2ℓ−2M)/p⌋ is odd, then v_p(ã_M) = 1.

*Proof.* Since p² > 2ℓ and p > M ≥ k, only first powers occur and v_p(k!) = 0. Since
(2m)!/m! = 2^m(2m−1)!!, v_p((2ℓ−2k)!/(ℓ−k)!) = O(2ℓ−2k−1), where O(X) counts odd multiples
of p in [1, X]. Also n − 2k ≤ n < 2p (since n ≤ 2M+1 ≤ 2p−1), so
v_p((n−2k)!) = [k ≤ K0]. Hence v_p(a_k) = O(2ℓ−2k−1) − [k ≤ K0]. O is nonincreasing in k, and
K0 < M, so

  κ_p = min(O(2ℓ−2M−1), O(2ℓ−2K0−1) − 1)   and   v_p(ã_M) = max(0, 1 − #odd multiples in [2ℓ−2M+1, 2ℓ−2K0−1]).

For the last claim let j0 = ⌊(2ℓ−2M)/p⌋ be odd. Then j0p ≤ 2ℓ−2M, and the next odd multiple
satisfies (j0+2)p > 2ℓ−2M+p ≥ 2ℓ−2K0−1, because 2K0 ≥ n−p−1. ∎

(Exact check [L5], ℓ ≤ 200: no violation.)

---------------------------------------------------------------------------------------------

## 9. The master inequality

**Proposition 9.1.** Let y0 = b/c (b, c odd, coprime) and (ℓ, r) ∈ Z(y0) with M ≥ 2. Let
S = {odd p ≤ M} ∪ {odd p | bc(c−b)} and P_> = {odd primes} ∖ S. Then

  (M − 2 + δ/2) log c − ((δ+1)/2) log b − log 2 + ½ log T + ((r+2)/2) log(c/(c−b))
  − (δ/2) log(ℓ(ℓ+1) − r²) + Σ_{p∈P_>} v_p(ã_M) log p
      ≤ B_2 log 2 + Σ_{p∈S} J_p log p.                                                   (9.1)

*Proof.* log|N| = Σ_p v_p(N) log p. Primes in P_> contribute 0 (Proposition 5.3). For p ∈ S,
v_p(N) ≤ E_p = v_p(ã_M) + J_p (Propositions 5.1–5.2). For p = 2, v_2(N) ≤ B_2
(Proposition 6.1). Compare with (3.1), writing
log ã_M = Σ_{p∈S} v_p(ã_M) log p + Σ_{p∈P_>} v_p(ã_M) log p (v_2(ã_M) = 0 by Lemma 2.3).
The terms Σ_{p∈S} v_p(ã_M) log p cancel. ∎

Check: `scripts/chain_at_roots.py` verifies (3.1), every local bound, the vanishing at P_>,
and (9.1) at every rational root with M ≥ 2 and ℓ ≤ 400. All seven such roots have ℓ ≤ 250
(`out/chain_at_roots_L250.txt`).

---------------------------------------------------------------------------------------------

## 10. Proof of Theorem A

Fix y0 = b/c. By Theorem D(1) assume b and c odd. By Theorem D(3) only finitely many elements
of Z(y0) have M ≤ 1. Suppose Z(y0) contains infinitely many (ℓ, r) with M ≥ 2. By Lemma 3.1,
r/ℓ < √(1−y0)·√(1+1/ℓ), so along this sequence ℓ → ∞ and
liminf M/ℓ ≥ m_min := (1 − √(1−y0))/2 > 0. Pass to a subsequence with M/ℓ → m* ∈ [m_min, ½].
Then r/ℓ → 1 − 2m*. Divide (9.1) by ℓ and let ℓ → ∞.

*Left side.* All terms except the first, the fifth and the sum are O(log ℓ); note
½ log T ≥ 0. So the left side is ≥ M log c + (r/2) log(c/(c−b)) + I1 − O(log ℓ), where
I1 = Σ_{p∈P_>} v_p(ã_M) log p. By Lemma 8.1, I1 is at least the sum of log p over primes p in
(M, n] with p ∤ bc(c−b) and ⌊(2ℓ−2M)/p⌋ odd. For large ℓ we have p > M > √(2ℓ). For odd j,
these p fill the intervals ((2ℓ−2M)/(j+1), (2ℓ−2M)/j] ∩ (M, n]. Only j < (2ℓ−2M)/M + 1 can
contribute, which is a bounded number of j because m* > 0. By the prime number theorem
(θ(vℓ) − θ(uℓ) = (v−u)ℓ + o(ℓ) uniformly for 0 ≤ u ≤ v ≤ 2) and continuity of the endpoints
in M/ℓ:

  I1 ≥ ℓ f(m*) − o(ℓ),   f(m) := Σ_{j odd ≥ 1} | ((2−2m)/(j+1), (2−2m)/j] ∩ (m, 2m] |.

*Right side.* B_2 log 2 = M·min(e2,2) log 2 + O(log ℓ). Split S into three parts:
- p ≤ √(2ℓ): total ≤ π(√(2ℓ)) log(2ℓ) = o(ℓ) by Lemma 7.1;
- p > M (so p | bc(c−b)): finitely many primes, each J_p ≤ log(2ℓ)/log p, total O(log ℓ);
- √(2ℓ) < p ≤ M: J_p ≤ [{M/p} < ½] by Lemma 7.1.

{M/p} < ½ with p ≤ M means p ∈ (2M/(2i+1), M/i] for some i ≥ 1. For every fixed I, the prime
number theorem for i ≤ I and Chebyshev's bound θ(M/I) ≤ (log 4)M/I for the rest give

  Σ_{√(2ℓ)<p≤M, {M/p}<½} log p ≤ M Σ_{i≤I} (1/i − 2/(2i+1)) + (log 4) M/I + o(M).

Since Σ_{i≥1}(1/i − 2/(2i+1)) = 2Σ_{i≥1}(1/(2i) − 1/(2i+1)) = 2(1 − log 2), letting I → ∞
gives ≤ (2 − 2 log 2)M + o(M).

*Limit.* Dividing by ℓ:

  Ψ_{y0}(m*) := m*·λ + ((1−2m*)/2)·log(c/(c−b)) + f(m*) ≤ 0,
  λ := log c − min(e2, 2) log 2 − 2(1 − log 2).                                          (10.1)

*Conclusion.* If λ > 0 then Ψ_{y0}(m) ≥ mλ > 0 for all m ∈ [m_min, ½], contradicting (10.1).
λ > 0 always holds except for y0 ∈ {1/3, 1/5, 3/7}:
- If e2 ≥ 2, λ = log c − 2 > 0 iff c ≥ 9; for c ∈ {5, 7} the values with e2 ≥ 2 are 1/5 and
  3/7 (c = 3 has none).
- If e2 = 1, λ = log(2c) − 2 > 0 iff c ≥ 5; c = 3 gives 1/3.

For the three exceptional values, §11 shows Ψ_{y0} > 0 on [m_min, ½], again contradicting
(10.1). Hence Z(y0) is finite. ∎

*Remark (rational heights).* If t0 = a/q in lowest terms with a, q odd, then
c − b = q² − a² ≡ 0 (mod 8), so e2 ≥ 2 and λ = 2 log q − 2 > 0. So the trivial case already
covers all rational heights; §11 is needed only for t0² ∈ {1/3, 1/5, 3/7}.

---------------------------------------------------------------------------------------------

## 11. The three exceptional values (finite exact check)

f is continuous and piecewise linear, with breakpoints in {2/(j+2), 1/(j+1) : j ≥ 1}; the
other terms of Ψ are linear. So Ψ is continuous and piecewise linear on [m_lo, ½], where
m_lo ≤ m_min is a rational lower bound, and its minimum is attained at an endpoint or a
breakpoint. `scripts/exceptional.py` evaluates Ψ at all of these points: f exactly (Fractions)
and the logarithms in mpmath interval arithmetic with outward rounding. It reports rigorous
lower bounds for min Ψ (`out/exceptional.txt`):

| y0 | λ | min Ψ without f | min Ψ with f (rigorous lower bound) | attained at |
|----|---|-----------------|-------------------------------------|-------------|
| 1/3 | −0.2082 | −0.104 (negative) | **0.10927** | m = 1/3 |
| 1/5 | −0.3906 | −0.195 (negative) | **0.01811** | m = 1/3 |
| 3/7 | −0.0541 | −0.027 (negative) | **0.18635** | m = 1/3 |

At m = 1/3, f(1/3) = 1/9: only j = 3 contributes, giving (1/3, 4/9]. The same script certifies
λ > 0 for every other coprime odd pair b < c < 400, and for c ≥ 9 we have
λ ≥ log 9 − 2 > 0 by hand.

---------------------------------------------------------------------------------------------

## 12. Computations (only §11 is used in the proof; the rest are consistency checks, exact unless marked)

| script | output | content |
|---|---|---|
| `scripts/check_reduction.py` | `out/check_reduction.txt` | Lemma 2.1 / reduction, ℓ ≤ 15 |
| `scripts/check_identity.py` | `out/check_identity.txt` | root identity as a congruence mod H, 2 ≤ ℓ ≤ 25 |
| `scripts/lemmas_exact.py` | `out/lemmas_exact.txt` | [L1] parity ℓ ≤ 150; [L2] ODE ℓ ≤ 80; [L3] K-formula ℓ ≤ 60; [L4a] Lemma 7.1 from exact data ℓ ≤ 70; [L4b] piece bounds; [L5] Lemma 8.1 ℓ ≤ 200; [L6] 2-adic data ℓ ≤ 120 |
| `scripts/rational_roots.py` | `out/rational_roots_L60.txt`, `out/rational_roots_L250.txt`, `out/rational_roots_L251-400.txt` (+ `.log`) | **all** rational roots of all Q̃_{ℓ,r}, ℓ ≤ 400, via exact factorisation over Z (FLINT) |
| `scripts/chain_at_roots.py` | `out/chain_at_roots_L250.txt` | every inequality of §§3–9 at every rational root with M ≥ 2 (there are none with 250 < ℓ ≤ 400) |
| `scripts/exceptional.py` | `out/exceptional.txt` | §11 (used in the proof) |
| `scripts/sanity_at_roots.py` (uses `scripts/bounds.py`) | `out/sanity_at_roots.txt` | earlier version of the chain check at the roots 1/c, c < 400, ℓ < 140: 5 roots, 0 violations |
| `scripts/finite_margin.py` | `out/finite_margin_1_3.txt` | **exploratory, floating point**: (9.1) at finite ℓ for y0 = 1/3, 200 ≤ ℓ ≤ 1500 (see below) |
| `scripts/check_Jp.py`, `scripts/bounds.py` | — | earlier exploratory checks |
| `scripts/asymptotic.py`, `scan_phi.py`, `parts_phi.py`, `near1.py`, `feasibility*.py` | — | heuristic exploration (floating point; not evidence for anything proved) |

**Census of rational roots with M ≥ 2** (complete for ℓ ≤ 400, by exact factorisation of
every Q̃_{ℓ,r}):

  (ℓ, r; y0) = (14,5; 1/5), (14,10; 1/5), (14,10; 1/45), (123,119; 1/45), (123,119; 1/441),
  (124,119; 3/91), (124,119; 1/133).

There are none with 250 < ℓ ≤ 400 (`out/rational_roots_L251-400.txt`, 300 rational roots, all
with M = 1). Every other rational root for ℓ ≤ 400 has M = 1, i.e. n ∈ {2,3} and
y0 = 1/(2ℓ−1) or 3/(2ℓ−1), as in Theorem D(3). In particular
Z(1/3) ∩ {ℓ ≤ 400} = {(2,0), (5,2)}, and no harmonic polynomial of degree 6 ≤ ℓ ≤ 400 is
divisible by x² + y² − 2z².

**Finite-ℓ margins (exploratory, not a proof).** `scripts/finite_margin.py` evaluates both
sides of (9.1) in floating point at fixed ℓ for every admissible r. It uses the level bounds
of Lemma 7.1 for the primes p ≤ M and the formula of Lemma 8.1 for the primes in (M, n]. For
y0 = 1/3 and 200 ≤ ℓ ≤ 1500, see `out/finite_margin_1_3.txt` for the values of ℓ where some r
is not excluded. This suggests, but does not prove, that an explicit version of §10 with a
finite search would settle Agranovsky's question; see §13.

---------------------------------------------------------------------------------------------

## 13. What this does and does not settle

**Settled (proved).**
- For every parallel at height t0 with t0² ∈ Q∖{0}, in particular every rational height
  t0 ≠ 0: only finitely many eigenvalues have eigenfunctions vanishing on it. For these
  parallels, and for transcendental heights, the answer to the Bourgain–Rudnick question is
  negative: no parallel other than the equator lies on nodal sets of eigenfunctions with
  infinitely many eigenvalues.
- The same finiteness holds for nodal cones x² + y² = ξz² with ξ ∈ Q_{>0} (Corollary C),
  including the cone x² + y² = 2z² of Agranovsky's question as quoted by Nguyen-Dang.
- Theorem D: elementary constraints valid for every ℓ.

**Not settled.**
- Algebraic heights with t0² irrational, e.g. t0⁴ = 1/2. Nguyen-Dang (Corollary "angular",
  unrefereed) shows for algebraic t0 of degree ≤ D that zeros with large ℓ satisfy
  17r > ℓ − 1; finiteness is open there. Our method uses y0 ∈ Q at three places: the integer
  N, the 2-adic structure, and the cancellation of log ã_M. Extending it would need norms
  from a number field and a 2-adic analysis in extensions; not attempted.
- The result is ineffective: it uses the prime number theorem with o(·) errors, so it gives
  no explicit bound for max{ℓ : (ℓ,r) ∈ Z(y0)}. In particular Agranovsky's question, whether
  degree > 5 is possible for x² + y² − 2z², is answered only up to finitely many degrees. An
  explicit version of §10 (explicit Chebyshev-type bounds for θ in short intervals) combined
  with a finite search would settle it; not done.
- No claim about the exact sets Z(y0) beyond the census of §12.

**Novelty status.** The strongest prior result I found for rational t0 is the window
5r > ℓ − 1 for large ℓ (Nguyen-Dang v2, 10 Dec 2026, Corollary "angular"). The cone question
is described there as open. I found no finiteness result for any single y0 ≠ 0 with
Z(y0) ≠ ∅. A web search and an arXiv API search on 21 Dec 2026 found nothing newer.
Kadets–Mangoubi (arXiv:2611.09312) and Deng (arXiv:2609.22330, 2609.22336) treat r = 0 only. All four sources are unrefereed preprints; Nguyen-Dang discloses AI
assistance.

---------------------------------------------------------------------------------------------

## 14. Sources (fetched copies in `refs/`)

- J. Bourgain, Z. Rudnick, arXiv:1003.1743, §1.4: the question.
- K.-H. Nguyen-Dang, *Arithmetic of Jacobi polynomials*, arXiv:2611.35364v2 (10 Dec 2026),
  unrefereed, with a disclosure of AI assistance. Read: Lemma jacobi-wronskian (root identity;
  our §4 proof is independent), Lemma projective-moment-budget (reversal device, used in
  Propositions 5.2 and 6.1), Corollaries rational-roots and angular, and the section on circular
  cones (status of Agranovsky's question).
- B. Kadets, D. Mangoubi, arXiv:2611.09312 (unrefereed): r = 0 only.
- Z. Deng, arXiv:2609.22330 and arXiv:2609.22336 (unrefereed): r = 0 only.
- DLMF §3.5(v) (Gauss quadrature, eqs. 3.5.18, 3.5.20_1): definitions only (`refs/dlmf_3.5.html`).
