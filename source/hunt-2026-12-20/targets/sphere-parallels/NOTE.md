# NOTE — P246, remaining part: parallels on the round sphere

Constructor worker, hunt of 20-21 December 2026. Folder: `targets/sphere-parallels/`.

**Update, 21 Dec 2026, 05:20 UTC: the full question is claimed in the literature.** W. Xie,
*Eventual irreducibility and Galois groups of Gegenbauer polynomials*, Zenodo preprint
(v1 doi:10.5281/zenodo.24433335, 22 Nov 2026; v2 record 25076675, 11 Dec 2026). Corollary 5.5
claims that every parallel 0 < |t| < 1 lies in nodal sets of only finitely many degrees, and
Remark 5.6 says it answers Bourgain–Rudnick. The same author's cone preprint (record 24830322,
4 Dec 2026, Theorem 1) claims the degrees for x² + y² = 2z² are exactly 2 and 5. Both are
unrefereed, have no formal proof and no AI disclosure, and come from an author with 57 Zenodo
preprints on diverse topics in Sept–Dec 2026. My openness check on 20 Dec searched arXiv and
the web but not Zenodo, which is why it missed them. The results in `CONSTRUCTOR.md` (Theorem A
for rational t0², Theorem E for t0² = 1/3) are now independent proofs of special cases of these
claims. Details and the comparison of proofs are in `CONSTRUCTOR.md` §13. Render (Ramanujan J.
2013, refereed; abstract only) shows that rational t0² = b/c can occur only if b ∈ {1, 3}.

The rest of this note is the plan as written on 20 Dec, before the literature find.

## The question (Bourgain–Rudnick, arXiv:1003.1743, §1.4)

On the round sphere S², which parallels (circles of constant height t0 = cos θ0, other than the
equator t0 = 0) lie in the nodal set of eigenfunctions of infinitely many eigenvalues?

## Reduction (verified, see `scripts/check_reduction.py`, `out/check_reduction.txt`)

A parallel at height t0 ∈ (−1,1) lies in the nodal set of some eigenfunction with eigenvalue
ℓ(ℓ+1) iff P_ℓ^r(t0) = 0 for some 0 ≤ r ≤ ℓ, iff (for |t0|<1) P_ℓ^{(r)}(t0) = 0, where
P_ℓ^{(r)} is the r-th derivative of the Legendre polynomial. Write n = ℓ − r = 2M + δ (δ ∈ {0,1}),
a_k = (2ℓ−2k)!/(k!(ℓ−k)!(n−2k)!), Q(y) = Σ_{k=0}^{M} (−1)^k a_k y^{M−k}. Then
P_ℓ^{(r)}(x) = 2^{−ℓ} x^δ Q(x²). For t0 ≠ 0 the question becomes:

  is Z(y0) := {(ℓ, r) : 0 ≤ r ≤ ℓ, Q_{ℓ,r}(y0) = 0} infinite, where y0 = t0² ∈ (0,1)?

Transcendental t0 never occur (Q has rational coefficients). Any circle on S² is a parallel for a
suitable axis, so the question is exactly about the numbers y0.

## Precise statement attacked

Main target: **for every rational y0 ∈ (0,1), Z(y0) is finite.** Equivalently: every parallel at
a height t0 ≠ 0 with t0² ∈ Q (in particular every rational height t0 = a/q) lies in the nodal sets
of eigenfunctions of only finitely many eigenvalues.

Sub-cases in order of difficulty:
1. y0 = b/c with b or c even: Z(y0) = ∅ (2-adic, elementary).
2. y0 = b/c with b, c odd and λ(b,c) := log c − min(v₂(c−b),2)·log 2 − 2(1 − log 2) > 0.
   This includes all squares y0 = a²/q² (rational heights), and all b/c except 1/3, 1/5, 3/7.
3. The three exceptional values y0 ∈ {1/3, 1/5, 3/7} (1/3 is the coordinator's example).

## Why this is not constant-chasing

Before this work, finiteness of Z(y0) was not known for a single y0 ≠ 0 with Z(y0) ≠ ∅
(literature: K.-H. Nguyen-Dang, arXiv:2611.35364 v2 of 10 Dec 2026 — unrefereed, with a disclosure
of AI assistance — only confines zeros to a window r > (ℓ−1)/5 for rational t0; B. Kadets and
D. Mangoubi, arXiv:2611.09312 (unrefereed) handle only r = 0, i.e. Legendre polynomials).
A finiteness theorem for all rational heights answers the Bourgain–Rudnick question for a natural
infinite class of parallels (qualitative statement, no constants involved).

## Plan

Fix y0 = b/c and suppose Q_{ℓ,r}(y0) = 0 with M ≥ 2. Then N := c^{M−2} Q̃'(y0) is a nonzero
integer (Q̃ = Q/content). Compare:
- archimedean lower bound for |N| (Sonine–Pólya monotone quantity for the associated Legendre
  equation), which carries the factor c^M (c/(c−b))^{r/2} times the constant term ã_M;
- p-adic upper bounds: (i) p > M odd, p ∤ bc(c−b): v_p(N) = 0 (hypergeometric ODE mod p);
  (ii) odd p ≤ M: v_p(N) ≤ E_p from the Christoffel/Gauss–Jacobi root identity
  σ H' Q_H ≡ lc(H)² K (mod H) (projective version for p | c, after Nguyen-Dang);
  (iii) p = 2: the same identity after the substitution w = 1 − y = 4s, giving
  v₂(N) ≤ (M−1)·min(v₂(c−b),2) + O(log ℓ).
- Key new per-prime inequality: E_p − v_p(ã_M) ≤ 1 for odd p with p² > 2ℓ, and ≤ 0 when
  {M/p} ≥ 1/2 (Hermite-identity bookkeeping of floor functions). Then log ã_M cancels and
  by the prime number theorem the p-adic side costs ≤ (2 − 2 log 2 + o(1)) M.
- Conclude by comparing linear-in-ℓ terms; compactness in r/ℓ gives finiteness.

## Known obstacles

- 2-adic: all roots of Q̃ are 2-adically clustered at y = 1; the naive bound costs ~2ℓ·log 2.
  Overcome by rescaling (s = (1−y)/4).
- Exceptional y0 ∈ {1/3, 1/5, 3/7}: the crude comparison fails for small r/ℓ; needs the extra
  positive contribution of primes in (M, n] (exact formula for v_p(ã_M) there).
- Algebraic y0 of degree ≥ 2 (e.g. t0² irrational): not attempted beyond remarks (norms over
  number fields; the 2-adic and Sonine steps would need redoing).
- Result is ineffective as written (uses the prime number theorem with o(·) errors).
