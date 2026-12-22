# P412 (FIKS): absolutely continuous spectrum and ballistic pairs created by the interaction

Author: scout-schroedinger (Cursor agent). 22 December 2026. Status: complete proof modulo one cited refereed theorem (Avila-Fayad-Krikorian). Audit (`AUDIT-2-ac.md`): valid with minor fixes, see Section 15. Blind reconstruction (`BLIND-ac.md`): reconstructed, by a self-contained proof that does not use the cited theorem.
Companion of `CONSTRUCTOR.md` (same folder; conservation law, dynamical delocalization). Section 3.1 of that file (commutator form) is used here.

## 1. Question and what was announced

J. Bourgain, I. Kachkovskiy, GAFA 29 (2019), arXiv:1811.09692, Section 1. The FIKS conjecture of Frahm-Shepelyansky: for the almost Mathieu potential
"there are some regimes where the addition of the interaction potential can generate some delocalized states". The authors announce ("[BJK], currently in preparation"), for
v = 2 cos 2 pi theta, U = u delta_{n_1 n_2}, lambda fixed and u >> lambda: "for fixed u >> lambda and some subsequent choice of theta_1 - theta_2 ~ pi (depending on u), the operator has some
non-trivial absolutely continuous spectrum" near u. I found no public version of [BJK] (web search of 22 December 2026; it is listed as a preprint "in final stages" in S. Jitomirskaya's CV), so I could not compare statements or methods.
Here is a proof of a statement of this kind, for *all* |u| above an explicit threshold and for an *open* set of phases.

## 2. Statement

Let a, w be real-valued, 1-periodic and real analytic, with bounded holomorphic extensions to Delta_{r_0} = {|Im theta| < r_0}; ||.||_r is the sup norm on Delta_r. For theta in T = R/Z
and u in R let H_theta act on l^2(Z^2) by

    (H_theta psi)(n,m) = psi(n+1,m) + psi(n-1,m) + psi(n,m+1) + psi(n,m-1) + [ a(theta+n omega) - a(theta+m omega) + w(theta+m omega) + u 1_{n=m} ] psi(n,m).     (1)

Let Sigma be the spectrum of h_theta = Delta + a(theta + n omega) on l^2(Z) (independent of theta for irrational omega) and D(a) = max Sigma - min Sigma <= 4 + 2||a||_infinity.

**Theorem 3.** Let omega be Diophantine (||k omega|| >= gamma |k|^{-tau} for k != 0, some gamma, tau > 0) and |u| > D(a). For every zeta_* > 0 there is s_0 > 0 such that for all w with
||w||_{r_0} <= s_0 and for **every** theta in T:

(a) H_theta has non-trivial absolutely continuous spectrum in (u, u + zeta_*) if u > 0, and in (u - zeta_*, u) if u < 0. More precisely, there is a closed H_theta-invariant subspace, not {0}, on which
H_theta is unitarily equivalent to the multiplication by a function E on L^2(K, d phi), K c R compact of diameter < 1 with |K| > 0, E with values in this interval, such that |phi - phi'| <= C |E(phi) - E(phi')| on K.

(b) (Ballistic pairs.) There are k in Z, c > 0 and T_0 such that for psi_t = e^{-itH_theta} delta_{(k,k)}, all p > 0 and all T >= T_0:  (1/T) int_0^T sum_x |x|^p |psi_t(x)|^2 dt >= c (cT)^p.

For w = 0 the conclusion holds for every zeta_* > 0, so u is an accumulation point of the absolutely continuous spectrum.

**Corollary 5** (two almost Mathieu particles). Let v = 2 cos 2 pi theta, lambda > 0, omega Diophantine, |u| > 4 + 4 lambda. There is s_0 = s_0(lambda, omega, u) > 0 such that for all theta_1 and all theta_2 with
||theta_2 - theta_1 - 1/2|| < s_0 the operator H(theta_1,theta_2) = Delta + lambda(v(n_1 omega+theta_1) + v(n_2 omega + theta_2)) + u delta_{n_1 n_2} has non-trivial absolutely continuous spectrum near u, and pairs started at
some (k,k) spread ballistically. If lambda > 1, then for a.e. (theta_1,theta_2) the non-interacting operator (u = 0) has pure point spectrum and is dynamically localized. So the interaction creates the delocalized states,
for a set of phases of positive measure. The same holds for every real analytic v with v(theta+1/2) = -v(theta) if 4 + 4 lambda is replaced by D(lambda v).

*Proof of the corollary from Theorem 3.* Put theta = theta_1, theta_2 = theta + 1/2 + s, a = lambda v. Then lambda v(m omega + theta_2) = -a(theta + s + m omega) = -a(theta+m omega) + w(theta+m omega) with
w(theta) = a(theta) - a(theta+s), ||w||_{r_0} <= C|s|. For lambda > 1: h_theta is pure point and dynamically localized for a.e. theta (Jitomirskaya, Annals 1999; Jitomirskaya-Krueger, CMP 2013, Corollary 1.2, read),
and H(theta_1,theta_2) with u = 0 is h_{theta_1} (x) 1 + 1 (x) h_{theta_2}. QED

The energies are outside the spectrum of the non-interacting operator, as in the announcement.

## 3. Conventions

By the map A_{nm} = (-1)^m psi(n,m), H_theta becomes (same letter)

    (H_theta A)_{nm} = [Delta, A]_{nm} + ( a(theta_n) - a(theta_m) + w(theta_m) ) A_{nm} + u 1_{n=m} A_{nm},        theta_n := theta + n omega.                   (2)

(2) is also used for bounded matrices A that are not Hilbert-Schmidt (H_theta has finite range). Replacing H by -H and conjugating with (-1)^{n+m} (a, w, u change sign) we may assume **u > 0**, so u > D(a).
G_theta is the operator (2) with u = 0; Q the set (projection) of off-diagonal pairs n != m; G_{Q,theta} the compression of G_theta to l^2(Q). R_x is the rotation by the angle 2 pi x, R_x = [[cos 2 pi x, -sin 2 pi x],[sin 2 pi x, cos 2 pi x]].
Matrices are written by rows. C, c denote constants that depend on a, u, omega, r_0 only, unless said otherwise.
For sequences: (nabla D)_n = D_{n+1} - D_n, (nabla* f)_n = f_{n-1} - f_n; for a sequence f, Jf is the matrix with (Jf)_{n,n+1} = f_n, (Jf)_{n+1,n} = -f_n and zero otherwise; (J*R)_n = R_{n,n+1} - R_{n+1,n}; J*J = 2.
For a diagonal matrix D and a matrix R with zero diagonal, a direct computation gives

    [Delta, D] = J nabla D,        diag [Delta, R] = nabla* J* R.                                                                                                       (3)

## 4. The effective equation on the diagonal

Let d = u - D(a) > 0. For w = 0 and real theta, G_theta = [h_theta, .], with spectrum in [-D(a), D(a)]; so max sigma(G_{Q,theta}) <= D(a). There are r in (0,r_0), d_1 > 0, s_1 > 0, kappa_0 > 0 such that for |z - u| <= d_1,
theta in Delta_r, ||w||_{r_0} <= s_1 the operator z - G_{Q,theta} is invertible and

    | (z - G_{Q,theta})^{-1}(x,y) | <= C e^{-kappa_0 |x-y|}       (|.| = l^1 distance on Z^2).                                                                    (4)

(For real theta the distance of z to the spectrum is at least d/2. Passing to theta in Delta_r and to small w changes the operator by a multiplication operator of small norm. Conjugation with e^{kappa rho}, rho bounded and
1-Lipschitz, changes it by a term of norm <= 4(e^kappa - 1). Take rho(x) = min(|x-x_0|, L), L -> infinity.) The matrix M_theta(z) = J*(z - G_{Q,theta})^{-1} J on sequences is symmetric (M_{nm} = M_{mn}), has exponential
off-diagonal decay, and for real theta, z it is real and M_theta(z) >= 2/(z - min sigma(G_{Q,theta})) >= c_0 > 0. By the same perturbation argument (reduce r, d_1, s_1) M_theta(z) is invertible for all theta in Delta_r, |z-u| <= d_1, and
N_theta(z) = M_theta(z)^{-1} is symmetric with |N_theta(z)_{nm}| <= C_1 e^{-kappa_1|n-m|}. By covariance under (n,m) -> (n+1,m+1),

    N_theta(z)_{n,n+k} = N_k(theta_n; z),     N_k(.;.) holomorphic in Delta_r x {|z-u| < d_1},  |N_k| <= C_1 e^{-kappa_1|k|},  real for real arguments,                          (5)

and |N_k(theta;z) - N_k(theta;z')| <= C|z-z'| e^{-kappa_1|k|}, |N_k^{(w)} - N_k^{(0)}| <= C||w||_{r_0} e^{-kappa_1|k|} (after shrinking kappa_1, d_1).

**Lemma 1.** Let theta be real, E = u + zeta real, |zeta| < d_1. Let D, f be bounded sequences with

    D_{n+1} - D_n = (N_theta(E) f)_n,                f_n - f_{n-1} = ( w(theta_n) - zeta ) D_n        (n in Z).                                                      (6)

Let R = (E - G_{Q,theta})^{-1} J nabla D (as a kernel). Then A = D + R (D as diagonal matrix) is a bounded matrix, |R_{nm}| <= C e^{-kappa_2|n-m|}, and H_theta A = E A.
*Proof.* By (4) the sums converge absolutely; (E - G_{Q,theta})R = J nabla D = [Delta,D] is the off-diagonal part of H_theta A = EA (the potential part of G_theta D is diagonal). The diagonal part is diag[Delta,R] + (w(theta_n)+u) D_n = E D_n.
Here diag[Delta,R] = nabla* J*(E-G_{Q,theta})^{-1} J nabla D = nabla* M N f = nabla* f, and (nabla* f)_n = (zeta - w(theta_n)) D_n by (6). QED

## 5. Transfer matrices for (6)

(6) is non-local, but its slowly varying solutions are given by a 2 x 2 cocycle.

**Lemma 2.** There are nu_0 > 0 and C such that the following holds for nu <= nu_0, |zeta| + ||w||_{r_0} <= nu (zeta = z - u, z possibly complex). There are holomorphic functions q, p on Delta_r with ||q||_r <= C nu, ||p - P||_r <= C nu^{1/2},
P(theta) = sum_k N_k(theta; u), such that for

    T(theta) = [[1, 0],[w(theta+omega) - zeta, 1]] . [[1+q(theta), p(theta)],[0, 1]]                                                                                    (7)

and every theta in Delta_r, every solution Y_n = (D_n, f_n)^T, n in Z, of Y_{n+1} = T(theta_n) Y_n satisfies (6). q, p are real on R if zeta and w are real, and they depend continuously on zeta (sup norm on Delta_r).

*Proof.* For (q,p) in the set B = {||q||_r <= C_* nu, ||p-P||_r <= C_* nu^{1/2}} let T^{(k)}(theta), k in Z, be the k-step products of (7) and l_k = (l_{k,1}, l_{k,2}) = (0,1) T^{(k)}(theta) the second row. If Y_{n+1} = T(theta_n)Y_n then
f_{n+k} = l_k(theta_n) Y_n. Look for a solution of the fixed point equation

    (q,p) = Phi(q,p),      Phi(q,p)(theta) = sum_{k in Z} N_k(theta;z) l_k(theta).                                                                                         (8)

If (8) holds, then (N_theta(z) f)_n = sum_k N_k(theta_n) l_k(theta_n) Y_n = q(theta_n)D_n + p(theta_n) f_n, and this is D_{n+1} - D_n by (7); the second row of (7) is the second equation in (6) (index n+1).
Let X = Lambda T Lambda^{-1}, Lambda = diag(1, nu^{-1/2}). Then X = [[1,0],[nu^{-1/2}(w_+ - zeta),1]] [[1+q, nu^{1/2}p],[0,1]] = I + O(nu^{1/2}), with a constant C_2 that depends only on sup|P| if C_* nu^{1/2} <= 1. So
||X^{(k)} - I|| <= C_2 nu^{1/2}|k| e^{C_2 nu^{1/2}|k|}, and because T^{(k)} = Lambda^{-1} X^{(k)} Lambda,

    |l_{k,1}| = nu^{1/2}|X^{(k)}_{21}| <= C_2 nu |k| e^{C_2 nu^{1/2}|k|},          |l_{k,2} - 1| = |X^{(k)}_{22} - 1| <= C_2 nu^{1/2}|k| e^{C_2 nu^{1/2}|k|}.                          (9)

If C_2 nu_0^{1/2} <= kappa_1/2, (5) and (9) show that Phi maps B into B for a suitable C_* that depends only on C_1, kappa_1, sup|P| (we use P(.;z) - P(.;u) = O(nu)). For (q,p), (q',p') in B put ||(q,p)||_* = ||q||_r + nu^{1/2}||p||_r. Then
||X - X'|| <= C||(q-q',p-p')||_*, ||X^{(k)} - X'^{(k)}|| <= C|k| e^{C nu^{1/2}|k|} ||(q-q',p-p')||_*, so the first component of Phi - Phi' is at most C nu^{1/2}||(q-q',p-p')||_* and the second one at most C||(q-q',p-p')||_*. Hence
||Phi - Phi'||_* <= 2C nu^{1/2} ||(q-q',p-p')||_*, a contraction for nu_0 small. Real-valuedness and continuous dependence on zeta follow from uniqueness and the uniform contraction. QED

**Lemma 3.** With T from Lemma 2 there is a holomorphic sigma on Delta_r, ||sigma||_r <= C nu, real on R for real zeta, w, continuous in zeta, such that (1 + sigma(theta+omega)) det T(theta) = 1 + sigma(theta).

*Proof.* Let (D,f), (D',f') be two solutions as in Lemma 2 (same zeta), Y_n, Y'_n the vectors, j_n = det[Y_n,Y'_n] = D_n f'_n - D'_n f_n. By the second equation of (6), j_{n+1} = D_{n+1}f'_n - D'_{n+1}f_n, and by the first one
j_{n+1} - j_n = (Nf)_n f'_n - (Nf')_n f_n = sum_m g_{nm}, g_{nm} := N_{nm}(f_m f'_n - f'_m f_n). Since N is symmetric, g_{mn} = -g_{nm}. Let S_n = sum_{k >= n > m} g_{km}. Then
S_{n+1} - S_n = sum_{k >= n+1} g_{kn} - sum_{m <= n-1} g_{nm} = - sum_m g_{nm}. So J_n := j_n + S_n does not depend on n. With f_m = l_{m-n}(theta_n)Y_n we have f_m f'_k - f'_m f_k = det[l_{m-n}(theta_n); l_{k-n}(theta_n)] det[Y_n,Y'_n], hence
S_n = sigma(theta_n) j_n with sigma(theta) = sum_{i >= 0 > l} N_theta(z)_{i,l} det[l_l(theta); l_i(theta)]. By (9) the determinant l_{l,1}l_{i,2} - l_{l,2}l_{i,1} is O(nu(|i|+|l|) e^{C nu^{1/2}(|i|+|l|)}), so ||sigma||_r <= C nu. Finally
J_0 = J_1 for independent Y_0, Y'_0 gives the claim. QED

So with g = (1+sigma)^{1/2}, cal A(theta) := g(theta+omega) T(theta) g(theta)^{-1} is holomorphic on Delta_r with values in SL(2,C), and in SL(2,R) for theta in R (zeta, w real).

## 6. Normal form near the band edge

Let P_0 = P for w = 0, and p_0 = int_T P_0. **p_0 > 0**: with 1_L the indicator function of [1,L], L^{-1}<1_L, N_theta(u) 1_L> >= 1/||M_theta(u)|| > 0, and the left side equals L^{-1} sum_{n=1}^L P_0(theta_n) + O(1/L) -> p_0.
Since omega is Diophantine there is b, real analytic, bounded on Delta_{r/2}, with b(theta+omega) - b(theta) = p_0 - P_0(theta). From now on

    zeta in I_1 = [zeta_1/4, zeta_1],      ||w||_{r_0} <= zeta_1^2,      nu = 2 zeta_1,

zeta_1 > 0 small; O(.) is uniform in zeta in I_1, w, theta in Delta_{r/2}. By Lemmas 2 and 3,

    cal A = [[1+O(zeta_1), P_0 + O(zeta_1^{1/2})],[-zeta + O(zeta_1^2), 1+O(zeta_1)]].

Let U = [[1,b],[0,1]] and K_zeta = diag((zeta/p_0)^{1/4}, (zeta/p_0)^{-1/4}). Conjugation with U replaces P_0 by p_0 and keeps the orders of the other entries; conjugation with K_zeta multiplies the entry (1,2) by (zeta/p_0)^{1/2} and the entry (2,1) by its inverse:

    A^_zeta(theta) := K_zeta U(theta+omega) cal A(theta) U(theta)^{-1} K_zeta^{-1} = I + (zeta p_0)^{1/2} [[0,1],[-1,0]] + O(zeta_1) = R_{-vartheta} + O(zeta_1),    vartheta = vartheta(zeta) = (zeta p_0)^{1/2}/(2 pi).     (10)

**Iterates.** Let m = ceil(zeta_1^{-1/2}). The m-step product satisfies, on Delta_{r/2},

    A^_zeta^{(m)}(theta) = R_{-m vartheta(zeta)} + O(m zeta_1) = R_{-m vartheta(zeta)} + O(zeta_1^{1/2}).                                                                 (11)

**Rotation numbers.** The cocycle (omega, A^_zeta) is close to the identity; let varrho(zeta) in R be its fibered rotation number, computed with the lift close to x -> x - vartheta(zeta). It is continuous in zeta and |varrho(zeta) + vartheta(zeta)| <= C zeta_1.
The iterate (m omega, A^_zeta^{(m)}) has rotation number m varrho(zeta) mod 1. When zeta runs through I_1, m vartheta(zeta) runs through an interval of length at least p_0^{1/2}/(4 pi). So for small zeta_1 the interval m varrho(I_1) contains an interval of length
l_0 := min(1/2, p_0^{1/2}/(8 pi)), and l_0 does **not** depend on zeta_1.

## 7. Reducibility: the theorem of Avila, Fayad and Krikorian for the iterate

For irrational alpha with best denominators q_0 = 1 <= q_1 < q_2 < ... let Q_alpha(tau,nu,eps) be the set of rho in T with ||2 q_i rho|| > eps max{q_{i+1}^{-nu}, q_i^{-tau}} for all i.

> **Theorem (Avila-Fayad-Krikorian, GAFA 21 (2011), Theorem 1.3; arXiv:1001.2878, read).** For every tau > 0, 0 < nu < 1/2, eps > 0, h_* > 0 there is epsilon > 0 with the following property. Let h > h_*, let alpha be irrational and let
> A in C^omega_h(T, SL(2,R)) satisfy ||A - R||_h < epsilon for some rotation matrix R, and rho(alpha,A) in Q_alpha(tau,nu,eps). Then there are real-symmetric B : Delta_{h-h_*} -> SL(2,C), phi : Delta_{h-h_*} -> C with ||B - id|| < eps, ||phi - rho|| < eps and B(x+alpha)A(x)B(x)^{-1} = R_{phi(x)}.

The point is that epsilon does **not** depend on alpha, so the theorem can be applied to the iterate (m omega, A^_zeta^{(m)}) although m -> infinity as zeta_1 -> 0. This is in the statement (epsilon = epsilon(tau,nu,eps)), and I checked it in the proof:
the constants of Proposition 3.1 (Birkhoff sums) hold "for any irrational alpha"; the thresholds in Section 4 depend on (h_*, D, eta, eps, nu, tau) only; in Section 5 the first denominator used satisfies Q_{n_0} <= T^{A^4} with T, A independent of alpha, and
epsilon is chosen "depending on h, eps, tau, nu" so that A^{(Q_{n_0})} is still close to a rotation. (So epsilon may depend on h as well. Here h = r/3 is fixed.)

The complement of Q_alpha(1,1/4,eps) has measure at most sum_i 2 eps (q_{i+1}^{-1/4} + q_i^{-1}) <= C_A eps, with an absolute C_A because q_{i+2} >= 2 q_i. Fix eps in (0,1/2) with C_A eps <= l_0/2, and let epsilon be the constant of the theorem for (1,1/4,eps), h = r/3, h_* = r/6.
**Now fix zeta_1** so small that zeta_1 < zeta_*, all previous smallness conditions hold and the error in (11) is < epsilon. Put s_0 = zeta_1^2 (or smaller, if required in Section 4).

**Lemma 4.** Let zeta in I_1 with (i) m varrho(zeta) mod 1 in Q_{m omega}(1,1/4,eps) and (ii) 2 m varrho(zeta) not in m omega Z + Z. Then there is a holomorphic Z = Z_zeta : Delta_{r/12} -> GL(2,C), bounded with bounded inverse, real on R, such that
Z(theta+omega) T_zeta(theta) Z(theta)^{-1} = R_{varrho(zeta)}.

*Proof.* The theorem gives B, phi with B(theta+m omega) A^_zeta^{(m)}(theta) B(theta)^{-1} = R_{phi(theta)}. Since m omega is Diophantine we can solve c(theta+m omega) - c(theta) = phi(theta) - int phi with c real analytic, bounded on Delta_{r/12}. Then B_1 = R_{-c}B satisfies
B_1(theta+m omega) A^_zeta^{(m)}(theta) B_1(theta)^{-1} = R_{rho_*}, rho_* = int phi. B_1 is homotopic to the identity, so rho_* = m varrho(zeta) mod 1. Let cal C(theta) = B_1(theta+omega) A^_zeta(theta) B_1(theta)^{-1}. The cocycle (omega, cal C) commutes with its own m-th iterate
(m omega, R_{rho_*}): cal C(theta+m omega) R_{rho_*} = R_{rho_*} cal C(theta). Write cal C = C_1 + C_2, where C_1 commutes with all rotations and C_2 R_x = R_{-x} C_2. Then C_1(theta+m omega) = C_1(theta), so C_1 is constant, and
C_2(theta+m omega) = R_{2 rho_*} C_2(theta). In a basis that diagonalizes the rotations, the Fourier coefficients of the entries of C_2 satisfy (e^{2 pi i k m omega} - e^{+-4 pi i rho_*}) c_k = 0, so C_2 = 0 by (ii). So cal C is a constant element of SL(2,R) that commutes with
the rotations, i.e. a rotation, and its angle is the rotation number varrho(zeta) (mod 1) of (omega, A^_zeta), again because B_1 is homotopic to the identity. Take Z = B_1 K_zeta U g. QED

## 8. Bloch waves and the wave packet map

Let F = varrho(I_1), a compact interval of length < 1, and let F_g be the set of phi in F such that m phi mod 1 is in Q_{m omega}(1,1/4,eps) and 2 m phi is not in m omega Z + Z. By Sections 6 and 7, |F_g| >= l_0/(2m) > 0; F_g is a Borel set. For phi in F_g let
zeta(phi) = min{zeta in I_1 : varrho(zeta) = phi} (a Borel function: {phi in F : zeta(phi) <= c} = varrho([zeta_1/4,c]) is compact) and E(phi) = u + zeta(phi).

By Lemma 4 and R_x(1,-i)^T = e^{2 pi i x}(1,-i)^T, the function y_phi = Z^{-1}(1,-i)^T (up to a scalar factor) satisfies

    T_{zeta(phi)}(theta) y_phi(theta) = e^{2 pi i phi} y_phi(theta+omega),    y_phi = (d_phi, e_phi)^T holomorphic in Delta_{r/12}.                                       (12)

So D^phi_n = e^{2 pi i n phi} d_phi(theta_n), f^phi_n = e^{2 pi i n phi} e_phi(theta_n) is a bounded solution of (6), and by Lemma 1 it gives a bounded matrix A^phi = D^phi + R^phi with H_theta A^phi = E(phi) A^phi, for every real theta.
d_phi is not identically 0 (otherwise D^phi = 0 for some theta, N_theta f^phi = 0 by (6), f^phi = M N f^phi = 0 and y_phi = 0).

**Measurable choice.** On L^2(T;C^2) let (cal T_phi g)(theta) = T_{zeta(phi)}(theta-omega) g(theta-omega). Multiplication by Z conjugates cal T_phi to g -> R_phi g(.-omega), a unitary operator with eigenbasis e^{2 pi i k theta}(1,-+i)^T and eigenvalues e^{2 pi i(+-phi - k omega)}.
Since 2 phi is not in omega Z + Z, e^{2 pi i phi} is a simple eigenvalue, and P_phi = s-lim N^{-1} sum_{j<N} e^{-2 pi i j phi} cal T_phi^j exists and has rank one with range C y_phi. phi -> cal T_phi is Borel in operator norm, so P_phi is weakly Borel, and we may choose y_phi as a Borel function of phi in F_g with
values in L^2(T;C^2) and norm 1 (apply P_phi to the first element of a fixed dense sequence that is not annihilated). C(phi) = sup_k |hat y_phi(k)| e^{2 pi kappa_3|k|}, kappa_3 = r/24, is finite and Borel. So there are C_5 and, by Lusin's theorem, a compact set K_0 c F_g with |K_0| > 0, C(phi) <= C_5 on K_0, such
that phi -> y_phi in L^2 and phi -> zeta(phi) are continuous on K_0. Let phi_0 be a density point of K_0 and K = K_0 n [phi_0 - eta, phi_0 + eta], eta > 0 small (to be chosen); |K| > 0. The bound C(phi) <= C_5 and continuity in L^2 give continuity of phi -> y_phi in the sup norm on Delta_{kappa_3/2}, and

    delta(eta) := sum_k sup_{phi in K} |hat d_phi(k) - hat d_{phi_0}(k)| -> 0      as eta -> 0.                                                                       (13)

**The map W.** For a in L^2(K) let (Wa)_{nm} = int_K a(phi) A^phi_{nm} d phi. (Fix a real theta.)

*W is bounded from L^2(K) to l^2(Z^2).* If b_phi(theta) = sum_k hat b_phi(k) e^{2 pi i k theta} with beta_k = sup_K |hat b_phi(k)|, then by Plancherel (K lies in an interval of length < 1)

    || ( int_K a(phi) e^{2 pi i n phi} b_phi(theta_n) d phi )_n ||_{l^2(Z)} <= sum_k || int_K a(phi) hat b_phi(k) e^{2 pi i n(phi + k omega)} d phi ||_{l^2_n} <= ( sum_k beta_k ) ||a||.                                (14)

This applies to the diagonal part. By covariance of (4), R^phi_{n,n+l} = e^{2 pi i n phi} rho_{phi,l}(theta_n), l != 0, with rho_{phi,l} holomorphic and bounded by C e^{-kappa_4|l|} in Delta_{kappa_3/2}, uniformly in phi in K (rho_{phi,l}(theta) is the sum over j of
[(E(phi)-G_{Q,theta})^{-1}((0,l),(j,j+1)) - (E(phi)-G_{Q,theta})^{-1}((0,l),(j+1,j))] e^{2 pi i j phi}(e^{2 pi i phi} d_phi(theta_{j+1}) - d_phi(theta_j))). So |hat rho_{phi,l}(k)| <= C e^{-kappa_4|l| - pi kappa_3|k|/2}, and (14) for each l gives

    || (Wa) restricted to {|n-m| >= L} || <= C e^{-kappa_4 L} ||a||     (L >= 1),            ||Wa|| <= C||a||.                                                            (15)

*Intertwining.* H_theta has finite range, so H_theta W a = W(E a).

*W is bounded below.* By (13), (14), (Wa)_{nn} = d_{phi_0}(theta_n) a^(n) + (error of norm <= delta(eta)||a||), a^(n) = int_K a(phi) e^{2 pi i n phi} d phi, ||a^||_{l^2} = ||a||. Let V_0 = |d_{phi_0}|^2 on T, c_1 = int V_0 > 0, and L such that L^{-1} sum_{j<L} V_0(theta+j omega) >= c_1/2 for all real theta
(unique ergodicity; c_1 and L depend on phi_0 only, not on eta). Since ||a^(.+j) e^{-2 pi i j phi_0} - a^|| <= 2 pi j eta ||a||, we get
(sum_n V_0(theta_n)|a^(n)|^2)^{1/2} = (sum_n V_0(theta_{n+j})|a^(n+j)|^2)^{1/2} >= (sum_n V_0(theta_{n+j})|a^(n)|^2)^{1/2} - C L eta||a|| for 0 <= j < L; taking the quadratic mean over j < L, the left side is at least ((c_1/2)^{1/2} - C L eta)||a||. Hence ||Wa|| >= ||diag(Wa)|| >= ((c_1/2)^{1/2} - C L eta - delta(eta))||a|| >= c||a|| for eta small.

*Conclusion.* W*W is bounded, invertible and commutes with the multiplication operator M_E (M_E W*W = W*HW = W*W M_E). So W_1 = W(W*W)^{-1/2} is an isometry from L^2(K) onto the closed subspace ran W, and H_theta W_1 = W_1 M_E. So H_theta restricted to ran W is unitarily equivalent to M_E on L^2(K, d phi).

## 9. E has a Lipschitz inverse on K

Let phi, phi' in K, zeta = zeta(phi), zeta' = zeta(phi'). Let (D,f) = (D^phi,f^phi), a solution of (6) for zeta, and (D',f') = complex conjugate of (D^{phi'},f^{phi'}), a solution of (6) for zeta' (theta real). Let N = N_theta(u+zeta), N' = N_theta(u+zeta'), j_n = D_n f'_n - D'_n f_n,
S_n = sum_{k >= n > m} N_{km}(f_m f'_k - f'_m f_k), J_n = j_n + S_n. As in the proof of Lemma 3,

    J_{n+1} - J_n = (zeta - zeta') D_{n+1}D'_{n+1} - ((N'-N)f')_n f_n = O(|zeta - zeta'|),      uniformly in n and phi, phi' in K,                                              (16)

because of the Lipschitz bound after (5). On the other hand J_n = e^{2 pi i n(phi - phi')} q_{phi,phi'}(theta_n), where q_{phi,phi'} is continuous on T and depends continuously on (phi,phi') in K x K in the sup norm. For phi = phi' = phi_0 Lemma 3 gives q_{phi_0,phi_0}(theta) = (1+sigma(theta)) det[y_{phi_0}(theta), conj y_{phi_0}(theta)], a constant
q_0 in theta, and q_0 != 0: y_{phi_0} is a non-zero multiple of Z^{-1}(1,-i)^T with Z real, and det[(1,-i)^T,(1,i)^T] = 2i. Choose eta so small that |q_{phi,phi'} - q_0| <= |q_0|/8 on T for all phi, phi' in K, and 2 pi * 2 eta <= 1/8. For phi != phi' in K let n >= 0 be the integer with
1/2 - |phi-phi'| < n|phi-phi'| <= 1/2. Then |e^{2 pi i n(phi-phi')} + 1| <= 2 pi|phi-phi'| <= 1/8 and |J_n - J_0| >= 2|q_0| - |q_0|/8 - (9/8)(1/8)|q_0| - |q_0|/8 >= |q_0|. By (16), |J_n - J_0| <= C n|zeta-zeta'| <= C|zeta-zeta'|/|phi-phi'|. Hence

    |phi - phi'| <= C |E(phi) - E(phi')|,       phi, phi' in K.                                                                                                           (17)

So E is injective on K, and for a Lebesgue null set S in R the set {phi in K : E(phi) in S} is the image of a null set under a Lipschitz map, hence a null set. So M_E on L^2(K,d phi) has purely absolutely continuous spectrum, contained in [u+zeta_1/4, u+zeta_1] c (u,u+zeta_*), and K has positive measure. This proves (a), for every real theta.

## 10. Ballistic motion (part (b))

Let P_W be the orthogonal projection onto ran W; it commutes with H = H_theta. ran W contains matrices with non-zero diagonal (Section 8), so xi := P_W delta_{(k,k)} != 0 for some k. Note ||xi|| <= 1 and, with psi_t = e^{-itH} delta_{(k,k)},

    <psi_t, e^{-itH} xi> = <delta_{(k,k)}, P_W delta_{(k,k)}> = ||xi||^2       for all t.                                                                                 (18)

*Step 1: approximation.* The set {W_1 a : a bounded on K} is dense in ran W. Choose chi = W_1 a, a bounded, with ||xi - chi|| <= ||xi||^2/16.

*Step 2: tail.* e^{-itH}chi = W_1(e^{-itE}a) = W( (W*W)^{-1/2} e^{-itE} a ), so by (15) there is L with || 1_{|n-m| >= L} e^{-itH}chi || <= C e^{-kappa_4 L} ||(W*W)^{-1/2}|| ||a|| <= ||xi||^2/16 for all t.

*Step 3: decay at a point.* <chi, F(H)chi> = int_K F(E(phi))|a(phi)|^2 d phi, and by (17) this spectral measure mu_chi has a density bounded by C||a||_infinity^2. For x in Z^2 the complex measure S -> <delta_x, 1_S(H)chi> satisfies |.|^2 <= mu_x(S) mu_chi(S);
so it has a density h_x with |h_x|^2 <= (d mu_x^{ac}/dE)(d mu_chi/dE) a.e., and int|h_x|^2 dE <= C. By Plancherel int_R |<delta_x, e^{-itH}chi>|^2 dt = 2 pi int |h_x|^2 dE <= C', with C' independent of x.

*Step 4.* The set {|n| <= rho, |n-m| < L} has at most (2 rho+1)(2L+1) points. So with alpha_t := || 1_{|n| <= rho} e^{-itH} xi ||, Steps 1-3 and Cauchy-Schwarz in t give

    (1/T) int_0^T alpha_t dt <= ||xi||^2/8 + ( C'(2 rho+1)(2L+1)/T )^{1/2} <= ||xi||^2/2         for rho = c_0 T, T >= T_0, with c_0 > 0 small.

*Step 5.* By (18), ||xi||^2 <= || 1_{|n| > rho} psi_t || ||xi|| + alpha_t (since ||psi_t|| = 1). Averaging: (1/T) int_0^T || 1_{|n|>rho} psi_t || dt >= ||xi||/2, so (1/T) int_0^T || 1_{|n|>rho} psi_t ||^2 dt >= ||xi||^2/4 by Cauchy-Schwarz. On {|n| > rho} we have |x| >= rho = c_0 T.
So the averaged p-th moment is at least (c_0 T)^p ||xi||^2/4 for T >= T_0. QED

## 11. Remarks (not used, and not proved in detail)

1. The method should also give the lines theta_2 = theta_1 + 1/2 + j omega with an interaction f(n_1-n_2) of finite range, near the energy f(j), if f(j) > max sigma of the operator without the j-th diagonal. I did not write this out.
2. s_0 depends on u. Heuristics for large u: to leading order the pair is an almost Mathieu operator with hopping 2/u and potential amplitude 4 lambda |sin pi s|, whose self-dual point is x := lambda |u| |sin pi s| = 1. So one expects s_0 ~ 1/(lambda |u|) and localization of the pair for x > 1, u -> infinity.
   Section 12 supports this for large u, but the criterion x = 1 is **not** accurate for moderate u (at u = 12 the bands survive up to about x = 1.4).
3. Diophantine omega is used for b, for c, and to pass from rotation-valued to constant cocycles; the theorem of Avila-Fayad-Krikorian itself needs only irrational frequencies.

## 12. Sanity checks (floating point, not used in the proof)

**Lemmas 1, 2, 3** (`cocycle_check.py`, output `cocycle_check.out`; lambda = 1.5, golden mean, u = 12 or 16, s = 0 or 0.0005, zeta = 0.04, 0.01, 0.0025). The fixed point iteration for (8) converges in 4-6 steps. The determinant identity of Lemma 3 holds with residual 2.2e-16, while q is of size 4e-5 to 1e-3 and sigma of
size 1e-4 to 2e-3 (so the identity is not trivially satisfied). For an orbit of the cocycle (7) the matrix A = D + R of Lemma 1 satisfies H A = E A in the middle of the box with residual <= 7.1e-15 (|A| up to 5). The rotation number is, e.g., 0.036847 for (u,s,zeta) = (12,0,0.01), against vartheta = 0.036760 in (10).
(This tests real theta only.)

**Bands** (`band_measure.py`, `band_measure_large.py`, `band_measure_u.py` with outputs `*.out`). omega replaced by p/q, |n-m| <= 9 (or 6, same digits). The table shows the sum over the q top eigenvalue branches of |E_j(0) - E_j(1/2)|, a **lower bound** for the total length of these bands. lambda = 1.5, u = 12 (threshold 4 + 4 lambda = 10):

| s = theta_2-theta_1-1/2 | x = lambda u sin(pi s) | 13/21 | 21/34 | 34/55 | 55/89 |
|---|---|---|---|---|---|
| 0.005  | 0.28 | 0.47640 | 0.47633 | 0.47635 | 0.47634 |
| 0.010  | 0.57 | 0.33302 | 0.33225 | 0.33250 | 0.33240 |
| 0.015  | 0.85 | 0.23005 | 0.22725 | 0.22722 | 0.22710 |
| 0.0175 | 0.99 | 0.17052 | 0.16505 | 0.16272 | 0.16192 |
| 0.020  | 1.13 | 0.09713 | 0.09079 | 0.08758 | 0.08690 |
| 0.025  | 1.41 | 0.01047 | 0.00555 | 0.00272 | 0.00146 |
| 0.030  | 1.69 | 0.00020 | 0.00000 | 0.00000 | 0.00000 |

For s = 0 the sums are 0.6443 (21/34) and the lower edge of the bands is at u; for s != 0 it lies slightly below u. For u = 400 the sums times u/2 are 2.0007 (x = 0.5) and 0.801 (x = 0.8) at 34/55, against the leading order values 4 - 4x = 2.00 and 0.80, and they decrease towards 0 with growing q for x > 1 (0.117, 0.046, 0.020 at x = 1.05).
These numbers are consistent with the theorem (bands of positive total length for small |s|); they are not evidence for the theorem at a specific s, because s_0 is not explicit.

## 13. What this does and does not settle

* It proves an interaction-induced absolutely continuous spectrum near E = u in the almost Mathieu two-particle model, for every |u| > 4 + 4 lambda (any lambda > 0, in particular in the localized regime lambda > 1), for an open set of phases of positive measure around theta_2 = theta_1 + 1/2.
  A result of this kind was announced for u >> lambda and "some subsequent choice of theta_1 - theta_2 ~ pi (depending on u)" in [BJK]; I found no public proof. If the unpublished paper exists, the overlap has to be checked with the authors' text.
* It does **not** treat equal phases theta_1 = theta_2 (two particles in the same potential: the setting of the numerical work of Flach-Ivanchenko-Khomeriki and Frahm-Shepelyansky), and it does not treat energies inside the non-interacting spectrum. For those energies on the line theta_2 = theta_1 + 1/2 see `CONSTRUCTOR.md`
  (dynamical statement only).
* s_0 is not explicit. The theorem does not claim that the spectrum near u is purely absolutely continuous, nor full measure statements inside the band, nor anything for |u| <= D(a).

## 14. Sources

1. A. Avila, B. Fayad, R. Krikorian, *A KAM scheme for SL(2,R) cocycles with Liouvillean frequencies*, Geom. Funct. Anal. 21 (2011), no. 5, 1001-1019 (journal data: Crossref); arXiv:1001.2878 (TeX of the preprint read: Introduction with Theorem 1.3, Sections 2-5; the journal version was not compared). Refereed.
2. arXiv:1811.09692 (Bourgain-Kachkovskiy), Sections 1, 2. Refereed (GAFA 2019).
3. S. Jitomirskaya, H. Krueger, CMP 322 (2013) 877-882, arXiv:1208.2674 (read). Refereed. It quotes S. Jitomirskaya, *Metal-insulator transition for the almost Mathieu operator*, Ann. of Math. 150 (1999), for pure point spectrum (not read separately).
4. AMS abstract 1137-47-103 (January 2018), "Preliminary report" (not refereed).

## 15. Corrections after the audit (22 December 2026)

None of them changes the proof. The letters are those of `AUDIT-2-ac.md`, Section 6.

(a) Corollary 5, general v: r_0 is taken smaller than the width of the strip of v; this is needed for ||w||_{r_0} <= C|s|.
(b) Corollary 5, last sentence, now reads: the statements about absolutely continuous spectrum and ballistic pairs hold for every real analytic v with v(theta+1/2) = -v(theta), if 4 + 4 lambda is replaced by D(lambda v). Localization at u = 0 is not claimed for general v.
(c) Theorem 3(b): k, c and T_0 may depend on theta and w. (In the blind reconstruction (b) holds for every k, and K and E do not depend on theta.) Corollary 5: "near u" means within a prescribed distance zeta_*, on which s_0 depends too.
(d) Section 4: d_1 <= d/2 is assumed as well.
(e) Section 7: eps < r/6 (= h/2) is assumed as well, because the proof of the cited theorem assumes eps < h/2.
(f), (g) Sections 1 and 13: the public announcements can be compared. The lecture of I. Kachkovskiy at the IAS (15 March 2019) already states absolutely continuous spectrum for large interaction and for an open set of phase differences around 1/2, with a sketch of a proof by reduction to the diagonal. So these points are not new. New, as far as is public: a complete written proof, the explicit threshold, every theta_1, every Diophantine omega, general real analytic v with v(theta+1/2) = -v(theta), and the ballistic bound.
(h) Section 11.2: the criterion x = 1 at equal phases is due to G. Dufour and G. Orso, arXiv:1206.0121.
(i) Sections 1 and 14: the effect was found by S. Flach, M. Ivanchenko and R. Khomeriki, EPL 98 (2012) 66002, arXiv:1112.3847. K. Frahm and D. Shepelyansky, Eur. Phys. J. B 88 (2015) 337, arXiv:1509.02788, gave it the name FIKS. The two-phase model is in D. Shepelyansky, Phys. Rev. B 54 (1996) 14896.
(j) The statement about u = 0 also holds for almost every theta_1 on each line theta_2 = theta_1 + 1/2 + s, |s| < s_0. So the comparison is possible for each fixed phase difference.
