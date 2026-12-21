# LOG — sphere-parallels (P246 remaining part)

All times Pacific (PT). Earlier entries (before 19:50 PT, 20 Dec) are reconstructed from my
working notes; their order is exact, their times approximate.

## Sun 20 Dec, evening — openness check and reduction
- Read ATTACK_PROTOCOL.md, the P246 sheet, Bourgain–Rudnick §1.4 (refs/src_1003.1743).
- Verified the coordinator's reduction (parallel at height t0 on a nodal set for eigenvalue
  ℓ(ℓ+1) ⟺ P_ℓ^{(r)}(t0) = 0 for some r) by hand and exactly for ℓ ≤ 15
  (`scripts/check_reduction.py` → `out/check_reduction.txt`).
- Literature (fetched sources in refs/): Nguyen-Dang arXiv:2611.35364 v2 (10 Dec 2026; unrefereed,
  discloses AI assistance): Jacobi root identity, projective moment bound, and for rational t0 the
  window r > (ℓ−1)/5 for large ℓ; no finiteness for any t0 ≠ 0. Kadets–Mangoubi arXiv:2611.09312:
  r = 0 only. Deng arXiv:2609.22330/22336 (Stieltjes conjectures for Legendre): r = 0 only.
  Verdict: open for every t0 ≠ 0 with nonempty zero set.

## Sun 20 Dec, evening — first attack: size of N versus local bounds
- Set N = c^{M−2} Q̃'(1/c) ∈ Z∖{0} at a hypothetical root y0 = 1/c.
- Verified the root identity σ H' Q_H ≡ lc² K (mod H) exactly for 2 ≤ ℓ ≤ 25
  (`scripts/check_identity.py` → `out/check_identity.txt`).
- First comparison (`scripts/feasibility.py`) FAILED: the y-variable 2-adic bound costs ~2ℓ log 2
  because all roots of Q̃ are ≡ 1 mod 2. Fixed by the rescaling w = 1−y = 4s
  (`scripts/feasibility2.py`): heuristically positive margin for c = 3, ℓ = 400 across the window.
- Wrote rigorous local bounds (`scripts/bounds.py`) and tested them at all actual roots
  y0 = 1/c, ℓ < 140, odd c < 400 (`scripts/sanity_at_roots.py`): 5 roots with M ≥ 2, no violation,
  some bounds tight.

## 19:50 PT — asymptotics
- `scripts/asymptotic.py`, `scan_phi.py`, `parts_phi.py`: prime-number-theorem limit of
  (lower − upper)/ℓ as integrals of floor patterns. Positive for all tested c; the c-independent part
  D(ρ) = I2 − I1 is ≈ 0 at its worst (ρ ≈ 0.33), so the margin is the explicit c-dependent term.
- Problem: making D(ρ) ≤ (margin) rigorous over a continuum of ρ looked heavy (interval arithmetic).

## 20:05 PT — structural breakthrough
- Near ρ → 1 sampling (`scripts/near1.py`) suggested the small-prime integrand J never exceeds 1.
- Exact check (`scripts/check_Jp.py`, ℓ ≤ 120): J_p := 2v_p(a_0) − κ_p − v_p(a_M) + v_p(K) − η_p ≤ 1
  for all odd p ≤ M with p² > 4ℓ (12087 cases), max attained.
- PROOF found: with F(x) = ⌊x/p⌋, G(x) = ⌊x/p + 1/2⌋ and Hermite's identity, J_p splits into four
  pieces bounded separately; J_p ≤ 1 + F(M) − G(M) ≤ 1 for all odd p with p² > 2ℓ, and per level
  p^i in general. Consequence: log ã_M cancels between the two sides and the odd primes cost at
  most Σ_{p ≤ M, {M/p}<1/2} log p ~ (2 − 2 log 2) M.
- 2-adic bound rederived cleanly: v₂(N) ≤ (M−1) min(e₂,2) + 1 + max_{j<2M} s₂(r+j)
  (integral case e₂ ≥ 2 by the identity for S(s) = W(4s)/2^g; e₂ = 1 by the reversal trick of
  Nguyen-Dang's projective lemma, which I read in refs/src_2611.35364, lines 765–852).
- Conclusion (to be written up): Z(y0) finite for all rational y0 = b/c with
  λ = log c − min(v₂(c−b),2) log 2 − 2(1 − log 2) > 0, i.e. all except 1/3, 1/5, 3/7; this includes
  every rational height t0 = a/q (λ = 2 log q − 2 > 0).
- For 1/3, 1/5, 3/7: extra positive term from primes p ∈ (M, n]: v_p(ã_M) = 1 iff no odd multiple
  of p in [2ℓ−2M+1, 2ℓ−2⌊(n−p)/2⌋−1]; asymptotic density f(m) = Σ_{j odd} |((2−2m)/(j+1),(2−2m)/j] ∩ (m,2m]|.
  Hand computation suggests this closes all three cases (c = 5 tightest, margin ≈ 0.02 ℓ). To verify.

## 20:20 PT — write-up and verification
- NOTE.md written (statement attacked, plan, obstacles).
- `scripts/exceptional.py` (exact breakpoints + mpmath interval logs): rigorous lower bounds
  min Ψ = 0.10927 (1/3), 0.01811 (1/5), 0.18635 (3/7), all at m = 1/3; without the f-term all three
  are negative, so the extra primes are essential. λ certified > 0 for all other odd coprime b < c < 400.
- Fetched DLMF §3.5 (refs/dlmf_3.5.html): it gives Gauss weights only as integrals (3.5.18), not the
  closed Gauss–Jacobi weight formula. Decision: prove the root identity self-contained (orthonormal
  recurrence + Gauss quadrature + structure relation via integration by parts; Rodrigues for the norm).
- Installed python-flint; `scripts/rational_roots.py`: exact factorisation of every Q̃_{ℓ,r} over Z.
  ℓ ≤ 250: only 7 rational roots with M ≥ 2 (all M = 2 except (14,5)).
- `scripts/chain_at_roots.py`: at all 7 roots every inequality of the proof holds; root identity exact;
  Sonine bound tight to within 0.01–0.13 in log; several local bounds attained with equality.
- `scripts/lemmas_exact.py`: L1–L6 all pass (parity, ODE, K-formula, J_p lemma from exact data with
  equality in half the cases, the piece bounds over 3.9M level cases, Lemma 8.1 over 145k cases, 2-adic data).
- Re-read Nguyen-Dang (refs) for prior results: Corollary "angular" gives only 5r > ℓ−1 for rational t0;
  their §6.3 says Agranovsky's question (harmonic polynomial of degree > 5 divisible by x²+y²−2z²)
  "remains open for the circular cone". Our Theorem A with y0 = 1/3 gives finiteness of such degrees.
- Openness re-check (web search + arXiv API, partially rate-limited): nothing newer than
  Nguyen-Dang v2 (10 Dec 2026) on this question.
- CONSTRUCTOR.md written (theorem, full proofs, what is/isn't settled).
- Considered an effective version (would answer Agranovsky's question exactly): needs explicit
  θ-bounds valid from ~10³ (e.g. Büthe-type) and a direct search up to the effective threshold;
  not attempted within the time box — recorded as a follow-up.

## 21:00 PT — census to ℓ = 400, finite margins, CONSTRUCTOR polish
- `rational_roots.py 400 251` finished: 300 rational roots for 251 ≤ ℓ ≤ 400, all with M = 1
  (y0 = 1/(2ℓ−1) or 3/(2ℓ−1), reduced). So the 7 roots with M ≥ 2 listed above are all for ℓ ≤ 400.
- `sanity_at_roots.py` (old bounds module): 5 roots 1/c, 0 violations.
- `finite_margin.py 1 3 200 1500` (floating point, exploratory): (9.1) fails to exclude some r
  for only 16 values of ℓ in [200,1500], the largest being ℓ = 220; margin grows like ≈ 0.07ℓ.
- CONSTRUCTOR.md: §12 census completed, table extended, κ→ξ in §13, novelty wording, Corollary C
  wording (exact computer-assisted statement for ℓ ≤ 400).
- Time left (~15 h) → attempting the effective version for y0 = 1/3 after all: explicit θ bounds
  (Dusart, arXiv:1002.0442, fetched to refs/) for the tail + an exact modular census (C) for
  ℓ below the threshold.
