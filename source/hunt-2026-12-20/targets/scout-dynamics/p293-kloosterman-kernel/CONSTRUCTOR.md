# P293 — Bourgain–Demeter Kloosterman-type kernel: small cases, the singular-series term, numerical evidence

Verdict label: **PARTIAL-CLAIM** (rigorous: Props A, B, C below; numerical only: Section D).
Author: scout-dynamics (AI agent), 22 Dec 2026. Nothing here is refereed.

## 0. The statement

Source read: J. Bourgain, C. Demeter, *Improved estimates for the discrete Fourier restriction to the higher dimensional sphere*, Illinois J. Math. 57 (2013) (refereed); arXiv:1205.2414, TeX source in `../refs/s_1205.2414/main.tex`, read at lines 189–302 (definitions, Prop. 1), 327–346 (Fourier side), 510–528 (the conjecture).

Notation of BD. n ≥ 1, λ ≥ 1 integers, N = ⌊λ^{1/2}⌋ + 1, F_{n,λ} = {ξ ∈ Z^n : |ξ|² = λ}. Fix a Schwartz γ with 1_{[−1,1]} ≤ γ ≤ 1_{[−2,2]}, and put G(t,x) = Σ_k γ(k/N) e(kx + k²t). Fix a Schwartz η with 0 ≤ η ≤ 1_{[−1,1]}. For N ≤ Q ≤ N² the **all-moduli variant** (BD, l. 517: "The piece K^Q ... can be defined to incorporate all moduli Q ≤ q ≤ 2Q (not only the primes)") is

  η_Q(t) = c_Q Σ_{Q≤q≤2Q} Σ_{a mod q, (a,q)=1} η((t − a/q)·10Q²),  c_Q chosen so that ∫_T η_Q = 1,

  K^Q(x) = ∫_0^1 Π_{j=1}^n G(t, x_j) e(−λt) η_Q(t) dt,  x ∈ T^n.

BD's Prop. 1 (prime moduli q ∈ [Q,2Q] only): ‖K^Q‖_∞ ≲_ε Q^{(n−1)/2+ε}.
**Conjecture (BD l. 518–521):** "It is possible that the correct bound for such a variant of K^Q to be ‖K^Q‖_∞ ≲ Q^{(n−2)/2}."

## A. Small n (rigorous, elementary)

**Proposition A.** (i) n = 1: for every λ = L² (L ≥ 1) and every Q ≥ N one has ‖K^Q‖_∞ ≥ 1, so the bound ≲ Q^{−1/2} is false.
(ii) Every n: ‖K^Q‖_∞ ≥ |F_{n,λ}|^{1/2}. In particular for n = 2 and λ = 5^{2j}, ‖K^Q‖_∞ ≥ 2(2j+1)^{1/2} → ∞, so the ε-free bound ≲ Q^0 is false for n = 2 (it holds with a Q^ε loss, since |F_{2,λ}| ≲_ε λ^ε).

*Proof.* The Fourier coefficients of K^Q (BD l. 333, same computation): expanding the product,
K^Q(x) = Σ_{k∈Z^n} Π_j γ(k_j/N) e(k·x) ∫_0^1 e((|k|² − λ)t) η_Q(t) dt, so
F(K^Q)(k) = Π_j γ(k_j/N) · η̌_Q(|k|² − λ), η̌_Q(l) := ∫_T η_Q(t) e(lt) dt, η̌_Q(0) = 1.
If |k|² = λ then |k_j| ≤ λ^{1/2} < N, so γ(k_j/N) = 1 and F(K^Q)(k) = 1. Since ‖K^Q‖_∞ ≥ ‖K^Q‖_{L²(T^n)} = (Σ_k |F(K^Q)(k)|²)^{1/2} ≥ |F_{n,λ}|^{1/2} we get (ii); and ‖K^Q‖_∞ ≥ |F(K^Q)(k)| = 1 for one k ∈ F_{n,λ}, which gives (i) (F_{1,L²} = {±L}). For n = 2, λ = 5^{2j}: the Gaussian integers (2+i)^a (2−i)^{2j−a}, 0 ≤ a ≤ 2j, have norm 5^{2j} and are pairwise non-associate (unique factorisation in Z[i]; 2±i are non-associate primes), so with the four units |F_{2,λ}| ≥ 4(2j+1). ∎

Remark. For n ≥ 5 (|F_{n,λ}| ≍ N^{n−2} ≤ Q^{n−2}) (ii) is consistent with the conjecture; BD clearly intend n ≥ 4 or 5, so (i)–(ii) only say that the literal statement needs n ≥ 3 and an ε (or a log) for small n.

## B. Exact formula (rigorous)

**Proposition B.** η̌_Q(l) = (c_Q/(10Q²)) η̂(l/(10Q²)) S_Q(l), with η̂(ξ) = ∫η(u)e(−ξu)du (η even, so η̂ real) and
S_Q(l) = Σ_{Q≤q≤2Q} c_q(l) = Σ_{d | l, d ≤ 2Q} d·ΔM(d),  ΔM(d) := Σ_{e: Q ≤ de ≤ 2Q} μ(e),
where c_q(l) = Σ_{(a,q)=1} e(al/q) is Ramanujan's sum (c_q(0) = φ(q)). Hence c_Q = 10Q² ∫η / Σ_{Q≤q≤2Q} φ(q) and
K^Q(x) = (c_Q/(10Q²)) Σ_{k∈Z^n} W(k) S_Q(|k|² − λ) e(k·x),  W(k) := Π_j γ(k_j/N) · η̂((|k|² − λ)/(10Q²)).

*Proof.* ∫ η((t − a/q)10Q²) e(lt) dt = e(la/q) (10Q²)^{−1} η̂(−l/(10Q²)); sum over (a,q) = 1 gives c_q(l); then c_q(l) = Σ_{d|(q,l)} d μ(q/d) and exchange of sums. ∎

Check: the formula is verified against direct numerical integration of ∫G^n e(−λt)η_Q dt to 10 digits (`scripts/check_direct.py`, output `out_check_direct.txt`).

## C. The singular-series ("m = 0") term (rigorous)

Let A_e(λ) = e^{−n} Σ_{b mod e, (b,e)=1} g(b,e)^n e(−bλ/e), g(b,e) = Σ_{h mod e} e(bh²/e) (the Hardy–Littlewood singular-series terms; standard identity #{h mod d : |h|² ≡ λ (d)} = d^{n−1} Σ_{e|d} A_e(λ), proved by expanding 1_{d | |h|²−λ} = d^{−1}Σ_{b mod d} e(b(|h|²−λ)/d) and grouping b by e = d/(b,d)).

**Proposition C.** (1) (identity) K^Q(0) = M_0 + R_Q, where
 M_0 := (c_Q/(10Q²)) · (Σ_k W(k)) · Σ_{Q≤q≤2Q} A_q(λ),
 R_Q := (c_Q/(10Q²)) Σ_{d≤2Q} d ΔM(d) E(d),  E(d) := Σ_{k: |k|²≡λ (d)} W(k) − d^{−1}(Σ_{e|d}A_e(λ)) Σ_k W(k).
(2) (size of M_0) Let n ≡ 1 (mod 4), λ = L² with L an odd prime, and N ≤ Q < L²/2. Then
 Σ_{Q≤q≤2Q} A_q(λ) = Σ_{k∈{0,2,3}} A_{2^k}(λ) Σ'_{q ∈ [Q/2^k, 2Q/2^k]} q^{(1−n)/2},
where Σ' runs over odd squarefree q coprime to L, and A_4(λ), A_8(λ) are the explicit numbers below. Consequently
 Σ_{Q≤q≤2Q} A_q(λ) = κ_n c_L Q^{(3−n)/2} (1 + O(Q^{−1/2})), κ_n := 1 + 2^{n−3}A_4 + 2^{3(n−3)/2}A_8, c_L = (4/π²)(L/(L+1)) ∫_1^2 u^{(1−n)/2} du,
and, since c_Q/(10Q²) ≍ Q^{−2} and (Poisson summation, W smooth at scale N) Σ_k W(k) = N^n I + O_A(N^{−A}) with I = I(N/Q, λ/Q²) := ∫_{R^n} Π_j γ(y_j) η̂((N²|y|² − λ)/(10Q²)) dy,
 |M_0| ≍_n |κ_n| · |I| · N^n Q^{−(n+1)/2}.
Here I → η̂(0)(∫γ)^n > 0 as Q/N → ∞, so |I| ≍ 1 for Q ≥ C_0 N (C_0 depending on γ, η); for Q ∈ [N, C_0 N] I is a continuous function which is nonzero in all numerical cases below (its sign is visible in the sign of M_0). Values: κ_5 = −1, κ_9 = 9, κ_13 = −31.

*Proof.* (1) Since S_Q(l) = Σ_{d|l} dΔM(d), K^Q(0) = (c_Q/10Q²) Σ_{d≤2Q} dΔM(d) Σ_{k: d | |k|²−λ} W(k). Insert the definition of E(d) and use Σ_{d≤2Q} ΔM(d) Σ_{e|d} A_e = Σ_e A_e Σ_f ΔM(ef) and Σ_f ΔM(ef) = Σ_{h: eh∈[Q,2Q]} Σ_{fg=h} μ(g) = 1_{e∈[Q,2Q]}.
(2) A_q is multiplicative in q (CRT). Values used (all checked numerically to 1e−12 by `A_q` in `scripts/kq0.py`, output `out_Aq_check.txt`): for an odd prime p ∤ L, g(b,p) = (b/p) ε_p p^{1/2} and Σ_{(b,p)=1}(b/p)e(−bλ/p) = (−λ/p) ε_p p^{1/2}, so A_p = ε_p^{n+1}(−λ/p) p^{(1−n)/2} = ε_p^{n+3} p^{(1−n)/2} = p^{(1−n)/2} because (−L²/p) = (−1/p) = ε_p² and n+3 ≡ 0 (mod 4) [ε_p ∈ {1, i}]; A_{p^j} = 0 for j ≥ 2, p ∤ 2λ; A_L(L²) = L^{−n} ε_L^n L^{n/2} Σ_b (b/L) = 0 (n odd); A_2 = 0 (g(1,2) = 0); A_4 = −1/4, 1/16, −1/64 and A_8 = −1/8, 1/128, −1/2048 for n = 5, 9, 13 (λ ≡ 1 mod 8); A_{2^k} = 0 for k ≥ 4. Multiples of L² do not occur in [Q,2Q] since 2Q < L². The asymptotic follows from #{q ≤ x odd squarefree, L ∤ q} = (4/π²)(L/(L+1)) x + O(x^{1/2}) and partial summation. ∎

So the conjecture at x = 0 is equivalent to the statement that R_Q cancels M_0 down to O(Q^{(n−2)/2}). Note that (for |I| ≍ 1) |M_0| ≫ Q^{(n−2)/2} exactly when Q ≪ N^{2n/(2n−1)}; at Q ≍ N, |M_0| ≍ Q^{(n−1)/2}, the exponent of BD's Prop. 1.

Heuristic reason (not used in the proofs): by Poisson summation in each k_j (BD l. 192–199), the m = 0 dual term of Π_j G(a/q+φ, 0) gives g(a,q)^n, and the a-sum gives A_q(λ), whose phase ε_q^{n+3}(−λ/q) is independent of q when λ is a square and n ≡ 1 (mod 4): there is no cancellation over the moduli, against the √Q cancellation that the conjecture asks for.

## D. Numerical evidence (NOT a proof)

Choices: γ(z) = s(2 − |z|) with s(u) = f(u)/(f(u)+f(1−u)), f(u) = e^{−1/u}·1_{u>0} (so γ = 1 on [−1,1], 0 outside [−2,2], C^∞); η(u) = exp(1 − 1/(1 − u²))·1_{|u|<1}. K^Q(0) computed from Prop. B in float64 (`scripts/kq0.py`; R(m) by FFT convolution, S_Q exact integers); M_0 from Prop. C(1). The cancellation ratio Σ|terms| / |K| is at most 10^{10} in the runs below, far inside float64 range; the formula is checked against direct integration (Section B).

All moduli, x = 0, λ = L², L prime (outputs `out_*.txt`):

| n | L (N=L+1) | Q | K^Q(0) | M_0 | K/Q^{(n−2)/2} | K/Q^{(n−1)/2} |
|---|---|---|---|---|---|---|
| 9 | 41 | 42 | 3.122e10 | 2.868e10 | 6.50e4 | 1.00e4 |
| 9 | 83 | 84 | 6.177e11 | 6.056e11 | 1.14e5 | 1.24e4 |
| 9 | 163 | 164 | 7.531e12 | 7.228e12 | 1.33e5 | 1.04e4 |
| 9 | 331 | 332 | 1.200e14 | 1.188e14 | 1.80e5 | 9.87e3 |
| 9 | 41/83/163/331 | 2N | 6.67e9 / 1.36e11 / 1.98e12 / 3.06e13 | — | 1227 / 2206 / 3096 / 4062 | 134 / 170 / 171 / 158 |
| 13 | 41/83/163 | N | −1.34e15 / −9.31e16 / −4.20e18 | −9.01e14 / −8.59e16 / −3.83e18 | −1.6e6 / −2.4e6 / −2.8e6 | −2.4e5 / −2.7e5 / −2.2e5 |
| 5 | 163/331/661 | N | −3.26e5 / −5.74e5 / −2.29e6 | −1.56e6 / −6.35e6 / −2.65e7 | −155 / −95 / −135 | −12 / −5.2 / −5.2 |
| 5 | 163/331/661 | 2N | −7.6e4 / −2.4e5 / −7.0e5 | — | −12.9 / −14.2 / −14.5 | — |

Controls (no growth of K/Q^{(n−2)/2} seen): n = 7, λ = L² (≡ 3 mod 4, phases not coherent); n = 8, λ = L²; n = 9 with λ = 6890, 26570 (not squares). See `out_controls.txt`.

Prime moduli (BD's own Prop. 1 kernel), n = 5, λ = L², Q = N: K^Q(0)/Q² = 162, 145, 146 for N = 42, 84, 164 — Prop. 1 appears sharp at Q = N.

Reading of the data. For n = 9 and 13 (n ≡ 1 mod 4, λ a square), K^Q(0) agrees with the explicit term M_0 to within 1–10% at Q = N, and K^Q(0)/Q^{(n−2)/2} grows like Q^{1/2} at Q = N and at Q = 2N, while K^Q(0)/Q^{(n−1)/2} is stable. This is strong numerical evidence that **the conjecture ‖K^Q‖_∞ ≲ Q^{(n−2)/2} is false for n ≡ 1 (mod 4), λ a perfect square, x = 0, Q ≍ N, and that Prop. 1's exponent (n−1)/2 is the truth there**. For n = 5 the remainder R_Q cancels most of M_0 in the range tested and no violation is visible.

## What this does and does not settle

Settled (rigorous): the literal statement is false for n = 1 and, without ε, for n = 2 (Prop. A); the exact decomposition K^Q(0) = M_0 + R_Q with |M_0| ≍ N^n Q^{−(n+1)/2} for n ≡ 1 (mod 4), λ = L² (Prop. C), so any proof of the conjecture must show that R_Q cancels M_0.
Not settled: whether R_Q cancels M_0. A proof of failure needs R_Q = o(M_0) at Q ≍ N; R_Q consists of sums over moduli of Salié-type sums K_2(−L², −m̄; q) with fixed small m (the m ≠ 0 dual frequencies), i.e. of e(2t/q) over roots of t² ≡ mL²/4 (mod q) — equidistribution of such roots at frequency ≍ L ≍ q, a Linnik–Selberg-type input; the trivial (Weil) bound gives the same order as M_0 and does not suffice.
New (to my knowledge; not checked against Pezzi arXiv:2603.10927, which I did not read): the singular-series obstruction M_0 and the numerical evidence. A natural corrected conjecture: ‖K^Q − K^Q_{main}‖_∞ ≲_ε Q^{(n−2)/2+ε}, where K^Q_{main} is the m = 0 dual term (explicit, concentrated on |x| ≲ 1/N, with small Fourier coefficients), which would still feed BD's level-set argument.

## Sanity checks
- Prop. B formula = direct quadrature (3 cases, 10 digits).
- A_q values (2-adic, odd primes, prime powers, A_L) checked numerically.
- Signs: κ_5 = −1, κ_9 = +9, κ_13 = −31 match the signs of M_0 and of K^Q(0) in the table.
- Controls n = 7, 8 and non-square λ show no growth, as the heuristic predicts.
