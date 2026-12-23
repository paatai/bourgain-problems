# A second proof of tool (T1), Lemma 2, by a different method

Written by the auditor (an AI worker) on 22 December 2026 as an independent check. The verdict in AUDIT.md does not need it: the published proof was
read and is correct. Nobody else has checked this page.

It proves more than Lemma 2: the cell may be any compact set of the right measure and diameter, and every large L is allowed.

**Proposition.** Let d >= 2 and c_3 >= 1. There are L_2 and D_0 > 0, depending only on d and c_3, such that the following holds for every L >= L_2.
Let Q in S^d be compact with mu(Q) = 1/M = D^d, D <= D_0, diam Q <= c_3 D, and let nu = M mu|_Q. Then there is a random L-tuple (y_1, ..., y_L) in Q^L with
sum_i y_i = L int y dnu almost surely, and with E L^{-1} sum_i f(y_i) = int f dnu for every f in C(Q). In particular nu lies in the w*-closed convex hull of the
L-point equal-weight measures on Q with the barycentre of nu.

All constants below depend only on d and c_3. Put r = d+1.

**0. Coordinates.** Rotate so that e_r is in Q. Write y = (Dt, (1 - D^2|t|^2)^{1/2}) with t in a compact set Omega, |t| <= c_3. Put F(t) = (t, N(t)),
N(t) = D^{-2}((1 - D^2|t|^2)^{1/2} - 1). Then y is an affine bijective image of F(t), so the condition on the barycentre is sum F(t_i) = L m, m = int F dnu. In the variable t the
measure nu has a density at most H on Omega (here M D^d = 1 is used), and |F| <= R. On |t| <= 2c_3 the derivatives of N are bounded for D <= 1/(4c_3), and the Hessian of N is <= -Id.

**1. Four-fold sums have a bounded density.** Let psi >= 0 be smooth, supported in |t| < 2c_3, with psi >= 1 on |t| <= c_3. Then
|int psi(t) exp(i(xi'.t + xi_r N(t))) dt| <= C (1+|xi|)^{-d/2}. If |xi'| is large compared with |xi_r|, integrate by parts. Otherwise the phase is xi_r Phi(t), and the gradient of Phi is
strongly monotone, so |grad Phi(t)| >= |t - t_0|/2, where t_0 minimises |grad Phi|. Integrate by parts outside |t - t_0| <= |xi_r|^{-1/2}. The fourth power of the bound is integrable on R^r because 2d > d+1.
Hence: if X_1, ..., X_4 are independent with laws g_i nu, 0 <= g_i <= 2, then F(X_1) + ... + F(X_4) has a density <= P.

**2. Characteristic functions.** Let phi_g(xi) = E exp(i xi.F(X)), X with law g nu, 0 <= g <= 2.
(a) int |phi_g|^8 <= (2 pi)^r P, by Plancherel.
(b) |phi_g(xi)| <= 1 - kappa min(1, |xi|^2). Indeed |phi_g|^4 = int p(s) cos(xi.s - a) ds with a density p <= P on |s| <= 4R. The part of this ball where xi.s - a is within eta of 2 pi Z has
measure <= C eta (1 + 1/|xi|), so p-mass <= 1/2 for eta = c min(1,|xi|).
(c) Var(u.F(X)) >= 2 kappa for unit vectors u, by (b) for small xi.

**3. Conditioning on the sum.** Let 0 <= g <= 2, int g dnu = 1, int F g dnu = m, and let X_1, ..., X_L be independent with law g nu. Let p_L be the density of S_L = sum F(X_i); it is continuous for L >= 8. By
Fourier inversion and (a), (b), (c), for L >= L_1:
p_L(Lm) >= c L^{-r/2}, and |p_{L-1}(Lm - F(t)) - p_L(Lm)| <= C L^{-(r+1)/2} for all t in Omega.
For the second bound use |exp(i xi.F(t)) - phi_g(xi)| <= min(2, 2R|xi|). So R_g(t) := p_{L-1}(Lm - F(t))/p_L(Lm) satisfies |R_g - 1| <= C_4 L^{-1/2}. Let eps -> 0 in the law of (X_1, ..., X_L)
conditioned on |S_L - Lm| < eps. A weak limit is an exchangeable law on Omega^L with sum F(X_i) = Lm almost surely, and X_1 has the law g R_g nu.

**4. Choice of g.** Take a partition of Omega into finitely many Borel sets A of positive measure and small diameter, and let F_A be the nu-mean of F on A. Let K be the set of functions g = sum g_A 1_A
with |g_A - 1| <= B L^{-1/2}, int g dnu = 1 and int F g dnu = m. It is compact, convex, finite-dimensional, and contains 1. For g in K let r_A be the nu-mean of R_g on A and put
T(g)_A = r_A^{-1} exp(lambda.(F_A - m))/Z, where lambda and Z are determined by the two integral conditions. They exist and are unique: lambda is the critical point of the strictly convex function
log sum_A r_A^{-1} exp(lambda.(F_A - m)) nu(A), whose gradient at 0 is O(L^{-1/2}) and whose Hessian near 0 is >= kappa by (c), if the partition is fine. So |lambda| <= C L^{-1/2} and
|T(g)_A - 1| <= C_6 L^{-1/2}, where C_6 does not depend on B. Take B = C_6 and L large. Then T maps K into K. It is continuous, because p_L and p_{L-1} are multilinear in the g's with the bounds of step 1.
Brouwer's theorem gives a fixed point g, that is, g_A r_A = exp(lambda.(F_A - m))/Z for all A. For this g the law of X_1 in step 3 gives A the mass exp(lambda.(F_A - m)) nu(A)/Z.

**5. Limit.** Let the diameters of the sets of the partition tend to 0 and pass to weak limits. The result is an exchangeable law on Omega^L with sum F(t_i) = Lm almost surely, whose one-point marginal is
exp(lambda.(F - m)) nu/Z for some lambda. By exchangeability this marginal has F-mean m. The function log int exp(lambda.(F - m)) dnu is strictly convex with gradient 0 at lambda = 0, so lambda = 0 and
the marginal is nu. QED

**What this means for the proof of the theorem.** Lemma 1 is then needed only without the part on GSPs: M sets of measure 1/M and diameter <= c_3 D. All cells are good, and the term with the bad cells disappears.
Small M (D > D_0) are absorbed in the constant of (*).
