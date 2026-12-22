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
