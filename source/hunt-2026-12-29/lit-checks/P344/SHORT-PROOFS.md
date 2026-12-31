# Short proofs that belong to `reader-D.md` (arXiv:2612.48329v1)

*This text was written by an AI agent (Grok Bot using Grok Build). No human has checked it.*

Line numbers are those of the TeX file. Notation of the paper.

## P1. The interpolation with change of measure (lines 726-733; instead of Stein and Weiss 1958, which I could not open)

Claim. Let (Q_ij) be the finite family of the paper, V > 0 and V_ij > 0 the weights there. Suppose
  (0) sum int |Q_ij g|^2 <= A_0^2 int |g|^2,     (1) sum int V_ij |Q_ij g|^2 <= A_1^2 int V |g|^2.
Then for 0 < t < 1:  sum int V_ij^t |Q_ij g|^2 <= A_0^{2(1-t)} A_1^{2t} int V^t |g|^2.   (The paper uses t = 2-q, 0 < t < 1.)

Proof. The weights are bounded above and below on compact sets, because they are positive and satisfy (4). Let f and h = (h_ij) be
bounded with compact support. For 0 <= Re z <= 1 put
  G(z) = sum int V_ij^{z/2} Q_ij( V^{-z/2} f ) h_ij.
V^{-z/2} f and V_ij^{z/2} h_ij are bounded analytic functions of z with values in L^2 (all supports are compact, the family is finite). So G is
analytic, bounded and continuous on the closed strip. On Re z = 0 we have |V^{-z/2} f| = |f|, and (0) gives |G| <= A_0 ||f||_2 ||h||_2. On
Re z = 1 we use |V_ij^{z/2}| = V_ij^{1/2} and (1) for g = V^{-z/2} f: |G| <= A_1 (int V V^{-1} |f|^2)^{1/2} ||h||_2 = A_1 ||f||_2 ||h||_2. The three lines
lemma gives |G(t)| <= A_0^{1-t} A_1^t ||f||_2 ||h||_2. Take the supremum over h and put g = V^{-t/2} f. This is the claim for bounded g with compact
support. For general g in L^2 with int V^t |g|^2 finite take g_n = g on {|z| <= n, |g| <= n} and 0 elsewhere. Then Q_ij g_n -> Q_ij g in L^2, hence
almost everywhere for a subsequence, and Fatou's lemma gives the claim. QED

(0) holds because the supports of the multipliers have bounded overlap; (1) is (15) of the paper.

## P2. The square function in Section 3.4 (lines 2279-2300; Rubio de Francia 1983 not opened)

The paper gives the proof itself; I checked that it is complete. Q_i has the symbol chi((xi-c_i)/s), c_i/s = n_i + alpha with distinct n_i in Z^d.
With v = s(x-y): Q_i g(x) = int_{R^d} H_x(v) e(n_i . v) dv, H_x(v) = check chi(v) e(alpha . v) g(x - v/s). This is the Fourier coefficient with index -n_i
of the periodic function sum_m H_x(v+m). Bessel's inequality and Cauchy-Schwarz with the weights (1+|v+m|)^{-d-1} give
  sum_i |Q_i g(x)|^2 <= C int (1+|v|)^{d+1} |check chi(v)|^2 |g(x-v/s)|^2 dv <= C_N int |g(x-v/s)|^2 (1+|v|)^{-d-2N} dv.
The constant does not depend on s, alpha, the number of caps. If g = 0 outside E and s dist(x,E) >= 2^j - 1, only |v| >= 2^j - 1 contributes. So the
right side is at most C_N 2^{-2Nj} M(|g|^2)(x), and the weak (1,1) bound of M gives the weak L^2 bound of the square root. For an exponent
b = (2a)' < 2 and a set B' of finite measure: ||S||\_{L^b(B')} <= C |B'|^{1/b-1/2} ||S||\_{L^{2,infinity}}. All this is as in the paper.

## P3. Section 3.4 when U or V is empty (lines 2315, 2352-2355, 2385-2388)

The paper assumes "both sums are nonempty" for the mixed estimate and does not come back to the other case. It is trivial. Say V = 0. Then F = U + F_r, where
F_r is the median level, and the mass of U is at most 1/2. So int |U|^{2a}/W^{a-q} <= J_k(M) 2^{-q}, and F_r costs o(J(M)^{1/2a}) in norm. Near equality gives
1 <= 2^{-q} + o(1), a contradiction. If the discarded subtrees of the finer part leave V = 0, the same argument applies.

## P4. Matousek's simplices in (37) (lines 2460-2479)

In Matousek's paper (Discrete Comput. Geom. 8 (1992), footnote 2 on p. 318, and p. 319) a "simplex" is relatively open, may have any dimension and may be
unbounded (an intersection of half-spaces). In the proof of Lemma 3.2 (p. 320), on which the proof of Theorem 3.1 rests, the last class receives the whole space E^d. The argument of the paper does not change:
(i) if the simplex D is full-dimensional and not crossed by H, then H does not contain D, so H and D are disjoint. The segment from x in D to its projection
on H leaves D through the boundary, so it meets a facet hyperplane, and dist(x,Gamma) <= dist(x,H).
(ii) if D is lower-dimensional, Gamma contains a hyperplane through D, and dist(x,Gamma) = 0.
(iii) D = E^d has no facet, but every hyperplane H crosses it (H meets E^d and does not contain it). So its points are counted in the crossed classes.
(iv) Gamma is not empty for large R: otherwise all classes have the simplex E^d, every H crosses all of them, and there are more than R/2 classes, but at most C R^{1-1/d}
are crossed.
A simplex has at most d+1 facets, so Gamma has at most (d+1) R hyperplanes (at most n / (n/R) = R classes).

## P5. (22) for one colour (lines 1122-1137, used in line 2669)

(22) is stated for U, V with total mass one and total weight W. In Section 4 U is the sum over one colour, the total mass m' of U and V is at most 1, and W is at
least W_U + W_V. Replace (f_i, W_i) by (m'^{-1/2} f_i, m'^{-1} W_i): both sides of (22) are homogeneous of degree q in this scaling, so (22) holds with
the factor m'^q <= 1 on the right, and with W_U + W_V in place of W. A larger W makes the left side smaller. So the use is right.

## P6. What happens at a = 1 + 2/d

The proof must fail there, because for the lattice sums with coefficients 1 the integral constant is at least c log N (Wei, arXiv:2612.43362, Theorem 1.2, (1.8); test lattice_ratio.py). It fails
at two places. (i) Proposition 3.4 gives nothing there: 2 beta_* = 2/(d(a-1)) = 1, so (2 beta_*)^J does not grow, J cannot be chosen (line 1688), and the proof of Lemma 3.3 stops.
(ii) Section 4 needs an exponent A with a < A < 1 + 2/d, see (12), for the higher moment (11), and there is none. For A > 1 + 2/d the needed bound C_eps M^eps is false: for
the lattice {1,...,N}^d take the N hyperplanes v_1 = const; the constant is at least c N^{dA-d-2}, a positive power of M = N.
(For (i) I do not claim that Proposition 1.4 is false at a = 1 + 2/d; the logarithm does not contradict C_eps M^eps.)
