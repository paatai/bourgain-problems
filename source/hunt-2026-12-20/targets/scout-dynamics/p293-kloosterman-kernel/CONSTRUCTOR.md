# P293 — Bourgain–Demeter Kloosterman-type kernel: small cases, singular-series terms, numerical evidence against the conjecture for n ≡ 1 (mod 4)

Verdict label: **PARTIAL-CLAIM** (rigorous: Props A, B, C, D below; numerical only, NOT proof: Section E).
Author: scout-dynamics (AI agent), 22 Dec 2026. Nothing here is refereed.

## 0. The statement

Source read: J. Bourgain, C. Demeter, *Improved estimates for the discrete Fourier restriction to the higher dimensional sphere*, Illinois J. Math. 57 (2013) (refereed); arXiv:1205.2414, TeX source `../refs/s_1205.2414/main.tex`, read at lines 189–302 (Sec. 2 and the definition of K^Q, Prop. 1), 327–346 (Prop. 3, Fourier side), 505–528 (closing remarks, the conjecture).

Notation of BD. n ≥ 1, λ ≥ 1 integers, N = ⌊λ^{1/2}⌋ + 1, F_{n,λ} = {ξ ∈ Z^n : |ξ|² = λ}. Fix a Schwartz γ with 1_{[−1,1]} ≤ γ ≤ 1_{[−2,2]}, G(t,x) = Σ_k γ(k/N) e(kx + k²t), and a Schwartz η with 0 ≤ η ≤ 1_{[−1,1]}. BD (l. 271–283) take N ≤ Q ≤ N², prime moduli q ∈ [Q,2Q], c_Q = 10Q²∫η / N_Q, η_Q(t) = c_Q Σ_{a/q} η((t − a/q)·10Q²), K^Q(x) = ∫_0^1 Π_{j≤n} G(t,x_j) e(−λt) η_Q(t) dt, and prove (Prop. 1, l. 285–303) ‖K^Q‖_∞ ≲_ε Q^{(n−1)/2+ε}.
**The problem (BD l. 517–521):** "The piece K^Q ... can be defined to incorporate all moduli Q ≤ q ≤ 2Q (not only the primes) ... It is possible that the correct bound for such a variant of K^Q to be ‖K^Q‖_∞ ≲ Q^{(n−2)/2}."
Below, K^Q always denotes this **all-moduli variant**: q runs over all integers in [Q,2Q], a over residues coprime to q, and c_Q = 10Q²∫η / Σ_{Q≤q≤2Q} φ(q) (so ∫_T η_Q = 1).

## A. Small n (rigorous, elementary)

**Proposition A.** (i) n = 1: for every λ = L² and every Q ≥ N, ‖K^Q‖_∞ ≥ 1; so ‖K^Q‖_∞ ≲ Q^{−1/2} is false.
(ii) Every n: ‖K^Q‖_∞ ≥ |F_{n,λ}|^{1/2}. For n = 2 and λ = 5^{2j}: ‖K^Q‖_∞ ≥ 2(2j+1)^{1/2} → ∞, so the bound without an ε-loss (≲ Q^0) is false for n = 2.

*Proof.* Expanding the product, K^Q(x) = Σ_{k∈Z^n} Π_j γ(k_j/N) e(k·x) η̌_Q(|k|² − λ), η̌_Q(l) := ∫_T η_Q(t)e(lt)dt, η̌_Q(0) = 1 (the computation of BD l. 333). If |k|² = λ then |k_j| ≤ λ^{1/2} < N, so γ(k_j/N) = 1 and F(K^Q)(k) = 1. Hence ‖K^Q‖_∞ ≥ ‖K^Q‖_{L²(T^n)} ≥ |F_{n,λ}|^{1/2}, and ‖K^Q‖_∞ ≥ |F(K^Q)(k)| = 1, which gives (i) (F_{1,L²} = {±L}). For n = 2, λ = 5^{2j}: the Gaussian integers (2+i)^a(2−i)^{2j−a}, 0 ≤ a ≤ 2j, have norm 5^{2j} and are pairwise non-associate (unique factorisation in Z[i]), so |F_{2,λ}| ≥ 4(2j+1). ∎
Remark: for n ≥ 5, |F_{n,λ}| ≲ N^{n−2} ≤ Q^{n−2}, so (ii) is consistent with the conjecture there; (i)–(ii) only show that the literal statement needs n ≥ 3 and an ε for small n.

## B. Exact formula (rigorous)

**Proposition B.** With η̂(ξ) = ∫η(u)e(−ξu)du and Ramanujan's sum c_q(l) = Σ_{(a,q)=1} e(al/q):
η̌_Q(l) = (c_Q/(10Q²)) η̂(l/(10Q²)) S_Q(l), S_Q(l) := Σ_{Q≤q≤2Q} c_q(l) = Σ_{d | l, d ≤ 2Q} d·ΔM(d), ΔM(d) := Σ_{e: Q ≤ de ≤ 2Q} μ(e). Hence
K^Q(x) = (c_Q/(10Q²)) Σ_{k∈Z^n} W(k) S_Q(|k|² − λ) e(k·x),  W(k) := Π_j γ(k_j/N) · η̂((|k|² − λ)/(10Q²)).
*Proof.* ∫η((t − a/q)10Q²)e(lt)dt = e(la/q)(10Q²)^{−1}η̂(−l/(10Q²)) (η is real and even in our numerics; in general replace η̂(·) by η̂(−·)); sum over a gives c_q(l) = Σ_{d|(q,l)} dμ(q/d); exchange sums. ∎
Checked against direct numerical integration of ∫G^n e(−λt)η_Q dt (10 digits, 3 cases): `scripts/check_direct.py`, `out_check_direct.txt`.

## C. The singular-series term at x = 0 (rigorous)

Let g(b,e) = Σ_{h mod e} e(bh²/e) and A_e(λ) = e^{−n} Σ_{b mod e,(b,e)=1} g(b,e)^n e(−bλ/e) (the terms of the Hardy–Littlewood singular series; BD l. 228–232 call Σ_a Π S(a,0,s)e(−λa/s) "the classical singular series"). Standard identity: #{h mod d : |h|² ≡ λ (d)} = d^{n−1} Σ_{e|d} A_e(λ) (expand 1_{d | |h|²−λ} = d^{−1}Σ_{b mod d} e(b(|h|²−λ)/d) and group b by e = d/(b,d)).

**Proposition C.** (1) K^Q(0) = M_0 + R_Q with
 M_0 := (c_Q/(10Q²)) · (Σ_k W(k)) · Σ_{Q≤q≤2Q} A_q(λ),
 R_Q := (c_Q/(10Q²)) Σ_{d≤2Q} d ΔM(d) E(d),  E(d) := Σ_{k: |k|²≡λ (d)} W(k) − d^{−1}(Σ_{e|d}A_e(λ)) Σ_k W(k).
(2) Let n ≡ 1 (mod 4), λ = L² with L an odd prime, N ≤ Q < L²/2. Then A_q(λ) = 0 unless q = 2^k q' with k ∈ {0,2,3} and q' odd, squarefree, coprime to L, in which case A_q(λ) = A_{2^k}(λ) q'^{(1−n)/2}. Consequently
 Σ_{Q≤q≤2Q} A_q(λ) = κ_n c_L Q^{(3−n)/2} (1 + O(Q^{−1/2})),  κ_n := 1 + 2^{n−3}A_4(λ) + 2^{3(n−3)/2}A_8(λ),  c_L := (4/π²)(L/(L+1)) ∫_1^2 u^{(1−n)/2}du,
with κ_5 = −1, κ_9 = 9, κ_13 = −31. Since c_Q/(10Q²) ≍ Q^{−2} and (Poisson summation; W is smooth at scale N with derivative bounds uniform for Q ≥ N) Σ_k W(k) = N^n I + O_A(N^{−A}), I := ∫_{R^n} Π_j γ(y_j) η̂((N²|y|² − λ)/(10Q²)) dy, we get
 |M_0| ≍_n |κ_n| · |I| · N^n Q^{−(n+1)/2}.
I → η̂(0)(∫γ)^n > 0 as Q/N → ∞ (so |I| ≍ 1 for Q ≥ C_0N); for Q ∈ [N, C_0N] it is an explicit continuous function, positive in all numerical cases of Section E.

*Proof.* (1) K^Q(0) = (c_Q/10Q²) Σ_{d≤2Q} dΔM(d) Σ_{k: d | |k|²−λ} W(k) by Prop. B. Insert E(d) and use Σ_{d≤2Q} ΔM(d) Σ_{e|d} A_e = Σ_e A_e Σ_f ΔM(ef) together with Σ_f ΔM(ef) = Σ_{h: eh∈[Q,2Q]} Σ_{fg=h} μ(g) = 1_{e∈[Q,2Q]}.
(2) A_q is multiplicative in q (CRT). For an odd prime p ∤ L: g(b,p) = (b/p)ε_p p^{1/2} and Σ_{(b,p)=1}(b/p)e(−bλ/p) = (−λ/p)ε_p p^{1/2}, so (n odd) A_p = ε_p^{n+1}(−λ/p)p^{(1−n)/2} = ε_p^{n+3}p^{(1−n)/2} = p^{(1−n)/2}, because (−L²/p) = (−1/p) = ε_p² and 4 | n+3 [ε_p ∈ {1, i}]. A_{p^j}(λ) = 0 for j ≥ 2 and p ∤ 2λ; A_L(L²) = L^{−n}ε_L^n L^{n/2}Σ_{(b,L)=1}(b/L) = 0 (n odd); A_2 = 0 (g(1,2) = 0); A_{2^k} = 0 for k ≥ 4; A_4 = −1/4, 1/16, −1/64 and A_8 = −1/8, 1/128, −1/2048 for n = 5, 9, 13 (λ ≡ 1 mod 8). [The values at 2-powers, prime powers and A_L are finite computations; all values were checked numerically to 1e−12 with `A_q` in `scripts/kq0.py`, output `out_Aq_check.txt`.] Multiples of L² do not occur in [Q,2Q] since 2Q < L². The asymptotic follows from #{q ≤ x: q odd squarefree, L ∤ q} = (4/π²)(L/(L+1))x + O(x^{1/2}) and partial summation; the factor 2^{k(n−3)/2} comes from q' ∈ [Q/2^k, 2Q/2^k]. ∎

Consequence: the conjecture at x = 0 is equivalent to R_Q = −M_0 + O(Q^{(n−2)/2}). For |I| ≍ 1, |M_0| ≫ Q^{(n−2)/2} exactly when Q ≪ N^{2n/(2n−1)}; at Q ≍ N, |M_0| ≍ Q^{(n−1)/2}, the exponent of BD's Prop. 1.

## D. The point x = (1/2, …, 1/2) (rigorous)

Since k² ≡ k (mod 2), G(t, 1/2) = G(t + 1/2, 0). Hence K^Q(½,…,½) = e(λ/2)∫G(s,0)^n e(−λs) η_Q(s − ½) ds: the x = 0 kernel with every arc a/q moved to a/q + ½, whose reduced denominator is q'(q) = 2q (q odd), q/2 (q ≡ 2 mod 4), q (4 | q), and as a runs over units mod q the new numerators run over units mod q'(q) exactly once. On the Fourier side (Σ_j k_j ≡ |k|² mod 2, and (−1)^l c_q(l) = c_{q'(q)}(l) by the bijection just described)
 K^Q(½,…,½) = (−1)^λ (c_Q/(10Q²)) Σ_k W(k) Σ_{Q≤q≤2Q} c_{q'(q)}(|k|² − λ)  (exact).
Replacing, for each modulus q', the k-sum by its singular-series value (Σ_k W(k))·A_{q'}(λ), as in Prop. C, defines
 M_½ := (−1)^λ (c_Q/(10Q²)) (Σ_k W(k)) Σ_{Q≤q≤2Q} A_{q'(q)}(λ),  R'_Q := K^Q(½,…,½) − M_½.
For n ≡ 1 (mod 4), λ = L² as in Prop. C(2): A_{2q} = 0 for q odd, and Σ_q A_{q'(q)} = κ'_n c_L Q^{(3−n)/2}(1 + O(Q^{−1/2})) with κ'_n = κ_n − 1 + 2^{(n−3)/2}: κ'_9 = 16, but κ'_5 = κ'_13 = 0. So for n = 9, |M_½| ≍ (16/9)|M_0| ≍ Q^{(n−1)/2} at Q ≍ N (sign (−1)^λ = −1).

## E. Numerical evidence (NOT a proof)

Choices: γ(z) = s(2 − |z|), s(u) = f(u)/(f(u)+f(1−u)), f(u) = e^{−1/u}1_{u>0} (γ = 1 on [−1,1], 0 outside [−2,2], C^∞); η(u) = exp(1 − 1/(1 − u²))1_{|u|<1}. K^Q(x) is computed from Prop. B in float64 (`scripts/kq0.py`: R(m) = Σ_{|k|²=m}Π_jγ(k_j/N)cos(2πk_jx_j) by FFT convolution; S_Q in exact integers); M_0, M_½ from Props. C, D (`scripts/kq0.py`, `scripts/main_half.py`); other points by `scripts/other_x.py`. Cancellation ratio Σ|terms|/|K| ≤ 10^{10}, inside float64 range. λ = L², L prime, N = L + 1.

x = 0 (outputs `out_reruns_small.txt` (N = 42, 84), `out_n9_L163.txt`, `out_n9_L331.txt`, `out_n5_large.txt`, `out_controls.txt` (n = 13)):

| n | N | Q | K^Q(0) | M_0 | K/Q^{(n−2)/2} | K/Q^{(n−1)/2} |
|---|---|---|---|---|---|---|
| 9 | 42 | N | 3.122e10 | 2.868e10 | 6.5e4 | 1.00e4 |
| 9 | 84 | N | 6.177e11 | 6.056e11 | 1.14e5 | 1.24e4 |
| 9 | 164 | N | 7.531e12 | 7.228e12 | 1.33e5 | 1.04e4 |
| 9 | 332 | N | 1.200e14 | 1.188e14 | 1.80e5 | 9.87e3 |
| 9 | 42/84/164/332 | 2N | 6.67e9 / 1.36e11 / 1.98e12 / 3.06e13 | 3.69e9 / 4.73e10 / 7.28e11 / 1.23e13 | 1227 / 2206 / 3096 / 4062 | 134 / 170 / 171 / 158 |
| 13 | 42/84/164 | N | −1.34e15 / −9.31e16 / −4.20e18 | −9.01e14 / −8.59e16 / −3.83e18 | −1.6e6 / −2.4e6 / −2.8e6 | −2.4e5 / −2.7e5 / −2.2e5 |
| 13 | 42/84/164 | 2N | −2.85e14 / −4.13e16 / −1.99e18 | −3.04e14 / −1.49e16 / −8.67e17 | −7.4e3 / −2.4e4 / −2.9e4 | −812 / −1838 / −1601 |
| 5 | 164/332/662 | N | −3.26e5 / −5.74e5 / −2.29e6 | −1.56e6 / −6.35e6 / −2.65e7 | −155 / −95 / −135 | −12 / −5.2 / −5.2 |
| 5 | 164/332/662 | 2N | −7.6e4 / −2.4e5 / −7.0e5 | −2.7e5 / −1.13e6 / −4.16e6 | −12.9 / −14.2 / −14.5 | −0.71 / −0.55 / −0.40 |

x = (½,…,½) (outputs `out_other_x_n9.txt`, `out_other_x_half.txt`, `out_main_half.txt`):

| n | N | Q | K^Q(½) | M_½ | K/Q^{(n−2)/2} |
|---|---|---|---|---|---|
| 9 | 42/84/164/332 | N | −5.13e10 / −8.78e11 / −1.27e13 / −1.93e14 | −5.39e10 / −9.28e11 / −1.33e13 / −2.09e14 | −1.07e5 / −1.62e5 / −2.24e5 / −2.89e5 |
| 9 | 42/84/164/332 | 2N | −9.39e9 / −1.84e11 / −2.49e12 / −4.18e13 | −5.72e9 / −8.81e10 / −1.26e12 / −2.10e13 | −1729 / −2987 / −3890 / −5537 |
| 5 | 164/332 | N | −8.55e4 / −2.78e5 | −8.63e4 / — | −40.7 / −45.9 |
| 13 | 84/164 | N | 1.49e16 / −7.42e17 | 3.26e16 / −1.48e17 | 3.9e5 / −4.9e5 |

Other points, n = 9, Q = N (`out_other_x_n9.txt`): x = (⅓,…), (⅙,…), (½,0,…,0) give |K|/Q^{3.5} ≈ 3.4e4–1.2e5 (ratios N=164 vs N=84: 1.10, 1.46, 1.12); three random x give |K|/Q^{3.5} ∈ [4.7, 118].
Controls (no growth of K/Q^{(n−2)/2}): n = 7 and n = 8 with λ = L², n = 9 with λ = 6890, 26570 (non-squares) (`out_controls.txt`).
Prime moduli (BD's own K^Q), n = 5, x = 0, Q = N: K^Q(0)/Q² = 162, 145, 146 for N = 42, 84, 164 (`out_reruns_small.txt`, column K_prime): numerically, Prop. 1's exponent (n−1)/2 is attained at Q = N.

Reading. For n = 9 (κ_9 = 9, κ'_9 = 16) the explicit singular-series terms predict K^Q within 1–10% at Q = N at both x = 0 and x = ½ (within a factor < 3, same sign, at Q = 2N), and K/Q^{(n−1)/2} is stable while K/Q^{(n−2)/2} grows like Q^{1/2} along N = 42 → 332 (at Q = N and Q = 2N). n = 13 at x = 0 behaves the same way (κ_13 = −31). For n = 5 (κ_5 = −1, where the odd and even moduli nearly cancel) the remainder cancels most of M_0 and no growth is visible; at x = ½ for n = 5 (κ'_5 = 0) M_½ matches K to 1%.
**Numerical conclusion:** for n = 9 (and very likely n = 13 and all n ≡ 1 mod 4, n ≥ 9), λ = L², Q ≍ N: ‖K^Q‖_∞ ≍ Q^{(n−1)/2}, so the conjectured bound Q^{(n−2)/2} fails by a factor ≍ Q^{1/2}, and the exponent of Prop. 1 is sharp.

Heuristic explanation (not used in proofs). Poisson summation in each k_j (BD l. 192–199) writes the contribution of the arc at a/q as a sum over dual frequencies m ∈ Z^n of Π_j S(a,m_j,q)J(x_j,φ,m_j,q). For n ≡ 1 (mod 4), λ = L² and a prime p ∤ 2L, the a-sum is
 p^{(n−1)/2} Σ_{(a,p)=1} Π_j S(a,m_j,p) e(−λa/p) = Σ_{y mod p: y² ≡ |m|²L² (p)} e(y/p)
(the classical evaluation of the Salié sum; I checked it numerically to 2e−14 for 6 vectors m and 12 primes, `scripts/salie_check.py`, `out_salie_check.txt`). For m = 0 it equals 1 for every p: no cancellation over the moduli, while the conjecture needs √Q-cancellation; this is Prop. C. For |m|² = s² ≠ 0 it equals 2cos(2πLs/p), smooth in p: these terms are coherent too, of the same order as M_0, and they explain why the remainder is not small in general (n = 5). For |m|² not a square it is Σ_{ν² ≡ |m|² (p)} e(Lν/p): roots of a fixed quadratic congruence tested at the frequency L ≍ p; these should cancel over p, but no theorem I know gives cancellation at a frequency comparable to the modulus.

## Literature check (sources fetched and read at the cited place)
- BD (refereed), as above.
- D. Pezzi, *Sharp eigenfunction bounds on the torus for large p*, arXiv:2603.10927 (preprint, unrefereed), `refs/s_2603.10927/S4ExponentialSumEstimates.tex` and `S5ComparisonWithBD.tex` (whole files): discusses why Kloosterman/Salié bounds do not suffice; no singular-series obstruction, no statement on the all-moduli conjecture.
- arXiv:2508.05573 (preprint), `refs/s_2508.05573/main.tex` l. 465–476 ("A better understanding of cancellations in Kloosterman sums might be key to push this method further"): general remark only.
I found no statement of the obstruction above in these sources; a full literature search was not made.

## What this does and does not settle
Settled (rigorous): (a) the literal bound is false for n = 1, and without ε for n = 2 (Prop. A); (b) exact formulas (Prop. B) and the explicit singular-series terms M_0 (x = 0) and M_½ (x = ½), with |M_0| ≍ Q^{(n−1)/2} at Q ≍ N for n ≡ 1 (mod 4), λ = L² (Prop. C), and |M_½| ≍ Q^{(n−1)/2} for n = 9 (Prop. D). Any proof of the conjecture must show that the remainders cancel these terms.
Numerical, not proved: the remainders do not cancel for n = 9, 13 (the conjecture fails there by a factor Q^{1/2}; Prop. 1 is sharp). A proof needs R_Q = o(M_0) at Q ≍ N; R_Q is a sum over moduli of Salié sums (the m ≠ 0 dual frequencies), and the trivial (Weil) bound gives the same order as M_0. Coherent m ≠ 0 terms (m̃ a square) must be computed as further main terms, and the incoherent ones need cancellation over q ∈ [Q,2Q] at frequency ≍ L ≍ q (equidistribution of roots of quadratic congruences in short ranges of moduli), which I do not know how to prove.
Not settled at all: n ≡ 2, 3 (mod 4), n ≡ 0 (mod 4) (there A_p = −p^{−n/2} is coherent but M_0 ≍ Q^{(n−2)/2}, consistent with the conjecture), and n = 5, where the data are consistent with the conjecture.
A corrected conjecture compatible with all data: ‖K^Q − K^Q_{main}‖_∞ ≲_ε Q^{(n−2)/2+ε}, where K^Q_{main} collects the coherent singular-series terms at rational points x with small denominators (x = 0, ½, ⅓, … all show large values for n = 9). Such terms have Fourier coefficients ≲ Q^{−(n+1)/2+ε} ≤ Q^{−1}, so subtracting them would not hurt BD's level-set argument (it only uses ‖F(K − K^Q)‖_∞ ≲ Q^{−1+ε}); this is a suggestion, not a claim.

## Sanity checks
- Prop. B formula = direct quadrature (3 cases, 10 digits).
- A_q values (2-adic, odd primes, prime powers 9, 27, 25, 49, 121, and A_L) checked numerically.
- Signs: κ_5 = −1, κ_9 = +9, κ_13 = −31, and (−1)^λκ'_9 < 0 match the signs of K in the tables.
- Controls n = 7, 8 and non-square λ show no growth, as the heuristic predicts.
- Scripts were run with 1 core (OMP/BLAS threads = 1), each run < 6 min.
