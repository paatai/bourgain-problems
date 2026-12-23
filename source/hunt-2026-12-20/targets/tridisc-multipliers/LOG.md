# LOG, P046 (tridisc-multipliers)

All times UTC, 22 December 2026.

## 06:48-07:20  Source and openness
- Read EXTENSION.md, ATTACK_PROTOCOL.md, the sheet of P046, and the notes on P046 in lit/L09.md and lit/X2.md.
- Source read on the page images (Numdam scan): Bourgain, Asterisque 131 (1985), pp. 279-290. Statements copied into NOTE.md.
- Openness. Read at the relevant places (copies in refs/):
  - Kislyakov, Ann. Inst. Fourier 38:2 (1988), 147-183, p. 157: the inequality for the Riesz projection of (Z_+)^n is unknown for n >= 3.
  - Kislyakov, Zlotnikov, arXiv:1903.09959 (2019), introduction: K-closedness of (H^p(T^n), H^inf(T^n)) for n > 2 "is an open problem".
  - Bakas, arXiv:2001.09368 (Pure Appl. Funct. Anal. 6 (2021)): "is not yet available for d >= 3".
  - Borovitskiy, Kislyakov, J. Math. Sci. (2022), introduction: "It is unknown whether a similar statement is true for d > 2".
  - Rutsky, Zap. Nauchn. Sem. POMI 527 (2023), 155-182, p. 158: massive sets (this is question (a)) and K-closedness (question (b)):
    "the case of the polydisc n >= 3 remains an open problem" (Russian). Section 6 there: obstacles for H^inf(T^3).
  - Xu, Illinois J. Math. 37 (1993), 437-454: treats L^1(T^d)/H^1(D^d), i.e. the functions with NO spectrum in the negative octant.
    That is the easy side (its annihilator is a Hardy space); it says nothing about A(D^3).
  - Fournier, Studia Math. 64 (1979), 33-63: every l^1-multiplier of A(D^N) is square summable on proper cones and on chains;
    "it remains unknown ... whether every Paley multiplier belong[s] to l^2".
  - Kulikov, Saucedo, Tikhonov, arXiv:2605.06025 (May 2026): massive sets on the circle, nothing on the polydisc.
- Result: both questions are open in everything I could find (latest source that says so: 2023/24). Go to the attack.

## 07:22-08:20  Reductions and numerics (nothing here is a proof)
- Superlacunary model (a'): N letters z_1..z_N (independent, uniform on T), three linear orders on the letters. S = set of monomials
  prod z_k^{b_k}, sum b_k = 1, whose first letter in each of the three orders has positive exponent. phi(c) = min ||A||_1 over
  A in L^1(T^N) with hat A(e_k) = c_k and hat A = 0 on S \ {e_k}. The finite constant is C_N^2 = sup_c ||c||_2^2 / phi(c)^2 (sup also over
  the orders). If C_N is unbounded, (a) is false. The converse (a') => (a) is only a sketch (ties inside a dyadic block are not treated).
- Two orders: bounded, by the SU(2) nonlinear Fourier transform (uniform c: C^2 <= (N/(N-1))^{N-1} <= e), and by Corollary 4.
- Three orders, on the finite group Z_m^N (m = 3..5, up to 24 for N = 4), Douglas-Rachford (num/dr.py, opt.py, three.py, search*.py):
  best values found for C_N^2: N=3: 3; N=4: about 3.48 (m=5), 3.39 (m=16..24); N=5,6: about 3.48; N=7: 3.43; N=8: 3.36 (searches limited).
  No visible growth, but N is far too small to exclude log N or loglog N.
- Gram-norm proxy (num/gram.py): grows slowly with N for three orders with random heights (2.32 at N=5 to 3.22 at N=11), saturates near 2.75
  for two orders. Nehari-distance proxy (num/nehari.py): 2.0, 3.0, 3.18, 3.40, 3.52, 3.56, 3.59 for N=2..8 for two reversed orders.
- Conclusion: inconclusive.

## 08:20-09:45  Partial result
- First attempt: localize the triple projection by a partition of unity on R^3 \ {0}, homogeneous of degree 0. Fails near the axes: (1,1,N) tends
  to the direction e_3, where the symbol 1_{Z_+^3} is not smooth.
- Fix: use homogeneous multipliers in TWO variables only (weak type (1,1) on fibres), then Bourgain's Prop. 12 in the third variable.
  This gives Theorems A and B of CONSTRUCTOR.md for Lambda_c (two coordinates comparable, the third arbitrary).
- Source for the weak type (1,1) multiplier theorem on the torus: Ruzhansky-Wirth, arXiv:1102.3988v3, Theorem 2.1 and Remark 2.9 (read).
- Related known results: Fournier 1979, Thm 5 (all coordinates comparable), and his Calderon-Zygmund proof on p. 58-59.
- NOTE.md written; first version of CONSTRUCTOR.md written.

## 09:45-11:08  Attack on the core (separated frequencies), nothing proved except the criterion below
- Superlacunary model with three orders. Ideas that failed: separable minorants G(z_L)D(z_R) (Volterra-type forms with singular values
  ~1/k, log divergence); the potential kappa_12(A) = inf E[A|G|] (the loss per step disappears only when the extremal measure is
  positive; a dimension-free bound would contradict C_d^2 >= d).
- New criterion ("log trick"): for an antichain E, sum_E lambda^2 <= Gamma(E) ||lambda||^2, Gamma(E) = sup of the Gram norm over the
  representing measures of 0 for A(D^d). Proof: Hahn-Banach + Jensen + one correction exp(-Q). Now Proposition D of CONSTRUCTOR.md.
- Numerics of Gamma (num/gram.py, mountain.py; Z_3^N, not reliable, see below): two orders saturate near 2.7; three orders grow slowly:
  random heights 2.3 -> 3.3 (N = 5..12), "mountain" order 2.33, 2.67, 2.85, 3.07, 3.23, 3.37, 3.47, 3.56 (N = 5..12).
- Other numerics of this session (console only): inflated 3[3] configurations give no amplification; uniform weights and random orders,
  m = 4: mean C^2 for d = 3 rises slowly from 2.1 to 2.4 (N = 4..10); inconclusive.

## 11:08-11:50  New instructions from the coordinator: (1) audit fixes, (2) continue with the question
- (1) Fixes of AUDIT.md, Section 7, put into CONSTRUCTOR.md and NOTE.md. Read for this: Kislyakov, Trudy MIAN 155 (1981), pp. 87-88, 91-93
  (page images; Theorem 6 on p. 92 is the log N bound for all n); Bourgain, Trans. AMS 286 (1984), Corollary 4.2 (text); Fournier 1979,
  Theorems 1 and 6 and Section 6, (17)-(19); Anisimov-Kislyakov 2005, Sections 0.3-0.4 (text). Of BLIND.md only Section 7, as told.
- (2) The auditor's sketch C(c) = O(1+log(1/c)) was not worked out: a simpler choice of multiplier gives more. New (proved, not audited):
  Theorem E: every dyadic slab {2^B <= n_i < 2^{B+1}} (the other two coordinates free) satisfies the inequality of (b) and the
  l^2 bound of (a) with a constant independent of B and i (symbol phi(n_2/2^B) 1[n_3 >= 0]: bounded on L^1 in x_2, weak (1,1) in x_3;
  then Bourgain's Corollary 4.2 in x_1). Consequences: sum over {min n_i <= N} lambda^2 <= C log N ||lambda||^2 (Kislyakov's Theorem 6 for
  n = 3 with min instead of max), a weighted l^2 bound, and: (a) <=> the multiplier norm satisfies an l^2 inequality over the dyadic
  slabs of one coordinate (Corollary G).
- Why this family of methods stops at log N: counting of dyadic boxes, see CONSTRUCTOR.md, Section 9 and (R4) (heuristic).
- Grid model (num/gridgram.py): frequencies (R^a, R^b, R^c), R -> infinity, three groups of letters. For the six permutations of (0,1,2)
  Gamma >= 6 (diagonal measure t -> (t,t,t); the six points have equal coordinate sums), but the finite models give 2.3 (Z_3), 4.0 (Z_5),
  4.5 (Z_7). So the finite models with small m underestimate Gamma, and the slow growth seen above proves nothing in either direction.

## 11:50-13:40  Continuation (short entries; some thinking of this period was lost by time-outs and done again)
- Written into CONSTRUCTOR.md: Corollary H (monomial substitutions), Section 8 (R1)-(R4), then (R5): a CONDITIONAL improvement of the exponent
  of log N if A(D^3)* has finite cotype q (hypothesis open, Bourgain 1985, p. 285; web searches of today found nothing newer).
- Read for this: Fournier 1979, Theorem 1 and Sections 4-5; Kislyakov 1981, proof of Theorem 6 (pp. 92-93, 2-summing norms); Bourgain 1985, p. 285.
- Ideas that failed:
  - iterating Lemma 2 in two variables (R_2 R_3 does not map L^1 to L^p for any p > 0, so there is no first step);
  - gluing test functions of the slabs by Fournier's recursion: the conjugated pieces are not analytic in the other two variables;
  - square summability over B of || R_3 Phi_B F ||_{L^r}, r < 1, by ||F||_1: false for N random point masses of mass 1/N;
  - a linear bounded interpolation l^2 -> H^inf on a lacunary set does not exist (it would be Hilbert-Schmidt), so tensor products fail;
  - Bourgain's Proposition 8 for H^inf(D^2)-valued sequences would give (a) on {(2^a,2^b,2^c)}; not available;
  - slab-cotype by "Rademacher projection x Littlewood-Paley": not a one-parameter Calderon-Zygmund operator;
  - fractional coverings by monomial images of slabs: still about log N of them (R4).
- Direction of the letter model: an earlier version of this line said that a counterexample in the letter model would not give one for the
  tridisc. That was WRONG; see the next entry: the letter model is exactly the limit R -> infinity of the tridisc.

## 13:40-14:10  Continuation in short steps (details in NOTE.md, Section 8, W2-W9)
- Correction (checked): for N lacunary points with fixed orders of size, the tridisc norm of a multiplier tends to its letter-model norm as
  R -> infinity (convolution with a product of Fejer kernels in the letters, then equidistribution). So unbounded letter constants C_N for
  three orders would disprove (a), and (a) implies that they are bounded.
- Two orders on independent letters: elementary proof of C^2 <= e by inserting letters and one outer function per step (checked).
  Three orders: C_N^2 <= C N^{2/3} (subsets on which two orders agree); nothing better.
- Dual insertion scheme for measures mu = hP; exchange number K(A) of antichains A in Z^N: K(A) <= 5 for two orders (checked), undecided for three.
- Ideas that failed: square function in x_2 times Riesz projection in x_1 (product kernel, gives log N again); unitary products with bounded
  operators for generic positions (a triangular truncation appears, Schur norm about log N); subgroup measures (exchange number <= 6).
- Corrections of my own notes: time labels of W2-W9 were guesses and are now the clock times; two passages of W9 were wrong or ambiguous.
