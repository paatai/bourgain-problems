# Coordinator sketch: uniformly bounded ONB of P_N^{(d)}, d >= 4 -- EXCLUDED: SOLVED by Wang-Zhang-Zhu, arXiv:2610.29946 (Oct 2026)

Source: J. Bourgain, "On uniformly bounded basis in spaces of holomorphic functions", arXiv:1506.05694 (2015),
Problem 1 (from B. Shiffman, arXiv:1404.1508): does P_N^{(d)} (degree-N homogeneous polynomials, L^2 of the
normalized surface measure of the sphere of C^d) have an orthonormal basis bounded in sup norm by C(d), uniformly
in N? Known: d=2 (Bourgain, Proc. AMS 93 (1985) 277-283, Rudin-Shapiro modulated DFT of normalized monomials);
d=3 (arXiv:1506.05694, Section 3). Bourgain: "this approach may be generalizable".

## Structure of the d=3 proof (read from the TeX source)
1. P_N = X (+) Y, Y = span{zeta^alpha : alpha_1 = 0} (a copy of P_N^{(2)}); its d=2 basis has sup norm ~ N^{1/2}
   in L^2(dB_3) normalization.
2. Olevskii absorption with the Haar matrix: ||g_k||_inf <~ C_X + C_Y sqrt(dim Y / D). Works since
   C_Y^2 dim Y ~ N * N ~ D. For general d: Y = P_N^{(d-1)} (by induction), C_Y^2 dim Y ~ N * N^{d-2} ~ D. OK.
3. X: exponent set {alpha_1 >= 1} (triangle) is cut into two pieces, the upper piece moved by an affine map so the
   union is the rectangle {1..N} x {0..(N-1)/2}; basis = 2D DFT on the rectangle, multiplied by the chirp
   u_k = e(sqrt2 (k_1^2 + k_2^2)).
4. Sup-norm bound: e_k(zeta) has amplitude ~ sqrt(D * multinomial pmf_t(k)), t_i = |zeta_i|^2; so one needs
   |sum_k c_k pmf(k)^{1/2}| <= C with c_k unimodular (chirp times DFT phase): uniform square-root cancellation of
   chirp sums against anisotropic Gaussian bumps (Lemma 4: (3.16) diagonal form, (3.17) the moved piece; proof by
   squaring, Poisson summation, and ||sqrt2 l|| >= c/l).

## Plan for general d (to be checked by the attack team)
(A) Dissection lemma: lattice points of {alpha in Z^{d-1}_{>=0}: alpha_1 >= 1, |alpha| <= N} = box (up to
    lower-dimensional leftovers) via boundedly many unimodular affine pieces (number independent of N); parity /
    divisibility conditions on N to be handled (or leftovers absorbed).
(B) Exponential-sum lemma: for any positive-definite integral quadratic form Q obtained from |.|^2 by the
    dissection maps, |sum_k rho(k) e(sqrt2 Q(k) + psi.k)| <= C (prod M_i)^{1/2} for smooth anisotropic bumps rho of
    widths M_i >= 1, uniformly in psi; sharp cuts along lattice hyperplanes handled by a 1D Whitney decomposition
    in the normal direction (no log loss since Bourgain's bound allows independent widths).
(C) Leftover lower-dimensional sets: chirp-DFT bases on lattice slices have sup norm <~ N^{1/4} << N^{1/2}, so they
    can be absorbed too.
(D) Boundary regime (some t_i <~ 1/N): Poisson-like directions of width O(1); check the estimates there.
