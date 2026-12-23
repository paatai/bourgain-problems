# P412 / P413 / P411: a contact interaction destroys dynamical localization on the lines theta_2 = theta_1 + 1/2 + j omega

Author: scout-schroedinger (Cursor agent). 22 December 2026. Status (added 22 December, 09:20 UTC): hostile audit VALID WITH MINOR
FIXES (AUDIT.md), blind reconstruction RECONSTRUCTED (BLIND-dynamics.md). The corrections required by the audit are listed at the end
of this file and take precedence over the text.
A second file (`CONSTRUCTOR-2-ac.md`, if present) contains the companion result on absolutely continuous spectrum.

## 1. The questions

Source: J. Bourgain, I. Kachkovskiy, *Anderson localization for two interacting quasiperiodic particles*, GAFA 29 (2019),
arXiv:1811.09692 (TeX source read: Section 1, Section 2, Lemma 3.1). Model on l^2(Z^2):

    H(theta_1,theta_2) = Delta + lambda ( v(n_1 omega + theta_1) + v(n_2 omega + theta_2) ) + U(n_1,n_2).

* **P412** (Section 1): Frahm and Shepelyansky "conjectured that there are some regimes where the addition of the interaction
  potential can generate some delocalized states (FIKS)", for v = cos.
* **P413** (Section 1): Theorem 2.3 (`main_sym`) proves localization for symmetric v at large lambda only for energies with
  |E - U_j| >= lambda / exp((log lambda)^mu), where U_j are the values of U. "In the case where excluded energies belong to the
  non-interacting spectrum, the question of localization/delocalization remains largely open."
* **P411** (Section 1): is a small finite range interaction harmless for localization, as in the random case ("decoupling")?
  "a similar question in the quasiperiodic case remains largely open".

The authors also remark (Remark 2.4 (5)) that for U = 0 and v(theta+1/2) = -v(theta) the bounded function
(-1)^{n_1} delta_{n_1 n_2} solves H psi = 0 for suitable phases, and that "this example suggests that some stronger versions of
localization can break down at zero energy". (For U = 0 it does *not* break down dynamically: see Corollary 3 (a).)
The result below makes this precise once the interaction is switched on.

## 2. Statements

Notation. d >= 1; Delta is the sum over nearest neighbours on l^2(Z^d); |.| is the l^1 norm on Z^d; eps(n) = (-1)^{n_1+...+n_d};
delta_{(k,k)} is the unit vector at (k,k) in l^2(Z^d x Z^d).
V : Z^d -> R bounded, W : Z^d x Z^d -> R bounded with W(n,n) = 0 for all n, u in R. On l^2(Z^d x Z^d) let

    (H_u psi)(n,m) = sum_{|e|=1} [psi(n+e,m) + psi(n,m+e)] + (V(n) - V(m)) psi(n,m) + W(n,m) psi(n,m) + u 1_{n=m} psi(n,m).   (1)

Write G = H_0 (that is u = 0, W included), Pi = projection on the diagonal {n = m}, Q = 1 - Pi, G_Q = QGQ as an operator on ran Q.
h = Delta + V on l^2(Z^d).

**Theorem 1.** (V, W arbitrary bounded.)

(i) *Conserved quantity.* For psi in l^1(Z^d x Z^d) put ell(psi) = sum_n eps(n) psi(n,n). Then ell(e^{-itH_u} psi) = e^{-iut} ell(psi).

(ii) *The exceptional set is countable.* Let E(V,W) be the set of all u in R such that u is an eigenvalue of H_u (with an l^2
eigenfunction). Then E(V,W) is countable, and it is contained in [min sigma(G_Q), max sigma(G_Q)] c [-||G||, ||G||]. If W = 0 then
||G|| = max sigma(h) - min sigma(h).

(iii) *Dynamical delocalization at energy u.* Let u not in E(V,W), let k in Z^d and let g in C_c^infty(R) with g(u) = 1; g = 1 (no
cutoff) is also allowed. Put psi_t = e^{-itH_u} g(H_u) delta_{(k,k)}. Then for every rho > 0

    liminf_{T->infinity} (1/T) int_0^T  sum_{|n|>rho} |psi_t(n,n)|  dt  >= 1,                                                  (2)

and for every p > d

    lim_{T->infinity} (1/T) int_0^T  sum_{n} |n|^p |psi_t(n,n)|^2  dt  = infinity.                                             (3)

(iv) If u is in E(V,W) but u is an eigenvalue of H_u of *finite* multiplicity, then (3) holds for all k in Z^d outside a finite set.

**Theorem 2** (quantitative version for strong interaction, d = 1). Let d = 1 and suppose u > max sigma(G_Q) or u < min sigma(G_Q)
(for W = 0 it is enough that |u| > max sigma(h) - min sigma(h)). Then there are c, T_0 > 0 and c_p > 0 (p > 1) that depend only on
||V||, ||W||, u and dist(u, sigma(G_Q)), such that for all k in Z and T >= T_0, with psi_t = e^{-itH_u} delta_{(k,k)},

    (1/T) int_0^T sum_{|n-k| >= c T^{1/2}} |psi_t(n,n)| dt >= 1/2,      (1/T) int_0^T sum_n |n-k|^p |psi_t(n,n)|^2 dt >= c_p T^{(p-1)/2}.

No assumption on V is made; V may be quasi-periodic, random or periodic.

**Application to the two-particle model.** Let v be a real continuous 1-periodic function with v(theta+1/2) = -v(theta) ("Type II
symmetry" of Bourgain-Kachkovskiy; for example v = cos 2 pi theta), let omega, lambda, theta_1 be real, let f : Z -> R be
bounded, U(n_1,n_2) = f(n_1 - n_2), and let j in Z. On the line

    theta_2 = theta_1 + 1/2 + j omega                                                                                         (4)

the unitary map (S psi)(n,m) = psi(n, m-j) turns H(theta_1,theta_2) into the operator (1) with d = 1, V(n) = lambda v(n omega + theta_1),
u = f(j) and W(n,m) = f(n-m+j) - f(j) 1_{n=m}. So every value U_j = f(j) of the interaction, which is an excluded energy of
Theorem 2.3 of Bourgain-Kachkovskiy, has its own line of phases on which Theorem 1 applies at the energy E = U_j.

**Corollary 3** (almost Mathieu, Hubbard interaction). Let v = 2 cos 2 pi theta, U = u delta_{n_1 n_2}, lambda > 1, omega Diophantine. Write
H_u(theta_1) = H(theta_1, theta_1+1/2).

(a) (Known input: Jitomirskaya-Krueger.) For a.e. theta_1 the non-interacting operator H_0(theta_1) is dynamically localized: for all k, l and p
sup_t sum_x |x|^p |<delta_x, e^{-itH_0(theta_1)} delta_{(k,l)}>|^2 < infinity.

(b) There is a countable set E_* c [-4-4 lambda, 4+4 lambda] (depending on lambda and omega) such that for every u not in E_* and a.e. theta_1:
for every k, every p > 1 and every g in C_c^infty(R) with g(u) = 1,

    sup_t sum_x |x|^p |<delta_x, e^{-itH_u(theta_1)} g(H_u(theta_1)) delta_{(k,k)}>|^2 = infinity.

So an *arbitrarily small* contact interaction destroys dynamical localization for a.e. theta_1 on the line theta_2 = theta_1 + 1/2, and it does so
in every energy window that contains u; for small u the energy u lies inside the non-interacting spectrum.

(c) For |u| > 4 + 4 lambda the conclusion of (b) holds for *every* theta_1 and *every* real omega and lambda, with the lower bound of Theorem 2.

**Corollary 4** (no uniform localization near the line). In the setting of (1) with d = 1 let H^{(s)} be a family of bounded self-adjoint operators on
l^2(Z^2) of the form (1) plus a bounded multiplication operator X_s, with ||X_s|| -> 0 as s -> 0 (for example theta_2 = theta_1 + 1/2 + s). If u is not in
E(V,W), then for every p > 1 and g as above, sup_t sum_x |x|^p |<delta_x, e^{-itH^{(s)}} g(H^{(s)}) delta_{(k,k)}>|^2 -> infinity as s -> 0. In particular no
dynamical localization bound that is uniform in the phases (theta_1,theta_2) can hold for energies near U_j = f(j), for any lambda and omega
(as soon as f(j) avoids a countable set).

## 3. Proofs

### 3.1 The commutator form

Let (J psi)(n,m) = eps(m) psi(n,m). We regard A = J psi as the matrix of a Hilbert-Schmidt operator on l^2(Z^d); J is unitary from l^2(Z^{2d}) onto the
space S_2 of Hilbert-Schmidt operators. For A = J psi:
eps(m) sum_e psi(n+e,m) = (Delta A)_{nm}, and eps(m) sum_e psi(n,m+e) = - sum_e eps(m+e) psi(n,m+e) = -(A Delta)_{nm}. Hence

    J H_u J^* A = [h, A] + W o A + u Pi A,       (W o A)_{nm} = W(n,m) A_{nm},   (Pi A)_{nm} = 1_{n=m} A_{nm}.                    (5)

From now on H_u, G, Pi, Q denote the operators in this form. For a *diagonal* matrix D we have W o D = 0 and [V,D] = 0, so

    G D = [Delta, D],   (GD)_{n,n+e} = D_{n+e} - D_n,   and all other entries of GD vanish; in particular Pi G D = 0.              (6)

If W = 0, G is the operator h(x)1 - 1(x)h^T, whose spectrum is the closure of sigma(h) - sigma(h). Hence ||G|| = max sigma(h) - min sigma(h).

### 3.2 Proof of (i)

H_u is bounded on l^1(Z^{2d}), with norm at most 4d + 2||V|| + ||W|| + |u|, so t -> e^{-itH_u} psi is a C^1 function with values in l^1 for psi in l^1. In the form (5),
ell(psi) = sum_n A_{nn} = tr A. For A with sum |A_{nm}| < infinity we have tr [h,A] = 0 (both double sums converge absolutely), tr(W o A) = 0 and
tr(u Pi A) = u tr A. So d/dt ell(psi_t) = -iu ell(psi_t).

### 3.3 Proof of (ii)

Let u be in E(V,W): there is A in S_2, A != 0, with H_u A = uA, that is

    G A = u Q A.                                                                                                                   (7)

Write D = Pi A and R = QA.

*R != 0.* If R = 0 then A = D is diagonal and GD = 0, so D_{n+e} = D_n for all n, e by (6); D is constant and in l^2, so D = 0 and A = 0.

*Orthogonality.* Let u != u' be in E(V,W) with solutions A, A' of (7). Since G is self-adjoint and Q is a projection,
u <R',R> = u <A',QA> = <A',GA> = <GA',A> = u' <QA',A> = u' <R',R>. So <R',R> = 0.

Thus every u in E(V,W) gives a non-zero vector R_u of the separable Hilbert space S_2, and these vectors are pairwise orthogonal. So E(V,W) is countable.

*Location.* Let u > max sigma(G_Q) or u < min sigma(G_Q), and let A satisfy (7). Then u - G_Q is a definite invertible operator on ran Q.
The Q-component of (7) is GD + G_Q R = uR (recall that GD has zero diagonal), so R = (u - G_Q)^{-1} GD. The Pi-component of (7) is Pi G D + Pi G R = 0, and
Pi G D = 0, so Pi G R = 0. Therefore 0 = <D, GR> = <GD, R> = <GD, (u - G_Q)^{-1} GD>. The operator is definite, so GD = 0, hence D = 0 as above, R = 0, A = 0.
So u is not in E(V,W). Finally sigma(G_Q) c [-||G||,||G||].

### 3.4 A propagation bound

Let H = H_u, a = |t| ||H||. The matrix entry (H^i)(x,y) vanishes for i < |x-y|, so for r = |x-y| > e a

    |e^{-itH}(x,y)| <= sum_{i >= r} a^i / i! <= sum_{i>=r} (ea/r)^i = (ea/r)^r / (1 - ea/r),

in particular |e^{-itH}(x,y)| <= 2 * 2^{-|x-y|} if |x-y| >= 2 e a (and |x-y| >= 1). There are at most C(1+a)^{2d} points y with |x-y| < 2ea, so by
Cauchy-Schwarz

    || e^{-itH} delta_x ||_{l^1} <= C (1+|t|)^{d},     C = C(d,||H||).                                                              (8)

*Consequence.* Let g be in C_c^infty(R) and phi = g(H) delta_{(k,k)}. Then g(H) = (2 pi)^{-1/2} int hat g(s) e^{isH} ds with rapidly decreasing hat g, the integral
int hat g(s) e^{isH} delta_{(k,k)} ds converges absolutely in l^1 by (8), and by (i)

    phi in l^1,     ell(phi) = (2 pi)^{-1/2} int hat g(s) e^{isu} ds eps(k) = g(u) eps(k).                                          (9)

### 3.5 Proof of (iii)

Let phi = g(H_u) delta_{(k,k)} (or phi = delta_{(k,k)}), psi_t = e^{-itH_u} phi and B_T = (1/T) int_0^T e^{iut} psi_t dt, a Bochner integral in l^1 and in l^2.
By (i) and (9), ell(B_T) = eps(k) for all T. By the mean ergodic theorem B_T -> P phi in l^2 as T -> infinity, where P is the projection on the eigenspace
ker(H_u - u). By assumption P = 0, so ||B_T||_2 -> 0. For rho > 0 let N(rho) be the number of n in Z^d with |n| <= rho. Then

    | sum_{|n|<=rho} eps(n) B_T(n,n) | <= N(rho)^{1/2} ||B_T||_2 -> 0,

hence |sum_{|n|>rho} eps(n) B_T(n,n)| -> 1. The left side of the last relation is at most (1/T) int_0^T sum_{|n|>rho} |psi_t(n,n)| dt. This is (2).
Let p > d and c(rho) = sum_{|n|>rho} |n|^{-p}, which is finite and tends to 0 as rho -> infinity. By Cauchy-Schwarz in n and then in t,

    (1/T) int_0^T sum_n |n|^p |psi_t(n,n)|^2 dt >= c(rho)^{-1} (1/T) int_0^T ( sum_{|n|>rho} |psi_t(n,n)| )^2 dt
                                               >= c(rho)^{-1} ( (1/T) int_0^T sum_{|n|>rho} |psi_t(n,n)| dt )^2.                     (10)

So the liminf of the left side is at least 1/c(rho) for every rho. This gives (3).

### 3.6 Proof of (iv)

Let P be the projection on ker(H_u - u), rank P < infinity. Suppose that (3) fails for all k in an infinite set K. So for k in K there are M and T_i -> infinity with
(1/T_i) int_0^{T_i} sum_n |n|^p |psi_t(n,n)|^2 dt <= M. By the computation in (10), sum_{|n|>rho} |B_{T_i}(n,n)| <= (M c(rho))^{1/2} for all i and rho.
Since B_{T_i} -> P phi_k in l^2 (phi_k = g(H_u) delta_{(k,k)}, P phi_k = g(u) P delta_{(k,k)} = P delta_{(k,k)}), the diagonal of P delta_{(k,k)} is summable and

    ell(P delta_{(k,k)}) = lim_i ell(B_{T_i}) = eps(k),       k in K.

Let L_0 be the linear span of P delta_{(k,k)}, k in K. It is finite-dimensional and consists of vectors with summable diagonal, so the linear functional ell is bounded on
L_0 for the l^2 norm: |ell(phi)| <= C ||phi||_2. So ||P delta_{(k,k)}|| >= 1/C for all k in K. But sum_{k in K} ||P delta_{(k,k)}||^2 <= Tr P < infinity, and K is infinite.
Contradiction.

### 3.7 Proof of Theorem 2

Replacing H_u by -H_u, conjugated by eps(n)eps(m) (this changes (V,W,u) into (-V,-W,-u)), we may assume u > s_+ := max sigma(G_Q). Let s_- = min sigma(G_Q) and let mu be the
spectral measure of delta_{(k,k)} for H_u.

*Claim:* mu([u-eta, u+eta]) <= C eta^{1/2} for 0 < eta <= 1.
Let P be the spectral projection of H_u for [u-eta,u+eta]; suppose P delta_{(k,k)} != 0 and let A = P delta_{(k,k)} / ||P delta_{(k,k)}||, D = Pi A, R = QA, and
F = (H_u - u)A, so ||A|| = 1 and ||F|| <= eta. As in 3.3 the components are Pi F = Pi G R and Q F = GD + G_Q R - uR. So R = (u - G_Q)^{-1}(GD - QF) and

    <D, Pi F> = <D, GR> = <GD, R> = <GD,(u-G_Q)^{-1} GD> - <GD,(u-G_Q)^{-1} QF>.

Since (u - s_-)^{-1} <= (u-G_Q)^{-1} <= (u - s_+)^{-1}, we get ||GD||^2/(u-s_-) <= eta + eta ||GD|| /(u - s_+), so ||GD||^2 <= C eta. By (6), ||GD||^2 = 2 sum_n |D_{n+1}-D_n|^2.
For a sequence D in l^2(Z), |D_k|^2 <= ||D|| (sum_n |D_{n+1}-D_n|^2)^{1/2} (telescope |D|^2 from both sides). Hence |D_k|^2 <= C eta^{1/2}. Now
||P delta_{(k,k)}|| = |<A, delta_{(k,k)}>| = |D_k|, so mu([u-eta,u+eta]) = ||P delta_{(k,k)}||^2 <= C eta^{1/2}.

*Time averages.* With B_T as in 3.5, ||B_T||^2 = int |sinc(T(E-u)/2)|^2 dmu(E), sinc(x) = sin(x)/x. Split the integral in |E-u| <= 1/T, the dyadic shells
2^i/T < |E-u| <= 2^{i+1}/T <= 1, on which the integrand is at most 4 * 4^{-i}, and the rest, on which it is at most 16/T^2. The claim gives ||B_T||^2 <= C T^{-1/2} for T >= 1.
So for rho = c T^{1/2}

    |sum_{|n-k|<rho} eps(n) B_T(n,n)| <= (2 rho+1)^{1/2} C T^{-1/4} = C (2c + T^{-1/2})^{1/2} <= 1/2

if c is small and T >= T_0; we also take T_0 so large that c T_0^{1/2} >= 1. Since ell(B_T) = eps(k), the first inequality of Theorem 2 follows as in 3.5. The second one follows from
the first by (10), with |n| and rho replaced by |n-k| and c T^{1/2}, because sum_{|n| >= rho} |n|^{-p} <= C_p rho^{1-p} for rho >= 1.

### 3.8 Proof of Corollaries 3 and 4

*Normal form (4).* (S psi)(n,m) = psi(n,m-j). In the variable m the second particle is at m' = m - j, and lambda v(m' omega + theta_2) = lambda v(m omega + theta_1 + 1/2) = -V(m);
the interaction is f(n-m') = f(n-m+j). This is (1).

*Corollary 3 (a).* h_{theta} = Delta + 2 lambda cos 2 pi(n omega + theta). Corollary 1.2 of Jitomirskaya-Krueger gives
int_0^1 sup_t |<delta_l, e^{-ith_theta} delta_k>| d theta <= C e^{-gamma|k-l|}. So for a.e. theta, all k: sum_l e^{gamma|k-l|/2} sup_t |<delta_l,e^{-ith_theta}delta_k>| < infinity.
Since h_{theta+1/2} = -eps h_theta eps, we have |<delta_m, e^{-ith_{theta+1/2}} delta_l>| = |<delta_m, e^{ith_theta} delta_l>|, and
e^{-itH_0(theta_1)} = e^{-ith_{theta_1}} (x) e^{-ith_{theta_1+1/2}}. This gives (a).

*Corollary 3 (b).* Let E(theta_1) be the exceptional set of Theorem 1 (ii) for V = V_{theta_1}, W = 0, and let E_* be the set of all u such that {theta_1 : u in E(theta_1)} has
positive Lebesgue measure. (Measurability: the projection P_u(theta_1) on ker(H_u(theta_1)-u) is the strong limit of (1/T) int_0^T e^{iut} e^{-itH_u(theta_1)} dt, so it is weakly measurable.)
E_* is countable: let Lambda_u(theta_1) be the closure of Q ran P_u(theta_1), and let q_x(u,theta_1) be the squared norm of the projection of the basis vector e_x onto Lambda_u(theta_1) (measurable in theta_1,
because the projection onto the closure of the range of M = Q P_u is the strong limit of (M M^*)^{1/i}, i -> infinity). By the orthogonality in 3.3, sum_{u in F} q_x(u,theta_1) <= 1 for
every finite set F and every theta_1; so sum_{u in F} int q_x(u,theta_1) d theta_1 <= 1, and for every x only countably many u satisfy int q_x(u,.) > 0. If u is in E_*, then
Lambda_u(theta_1) != 0 on a set of positive measure (3.3: R != 0), so int q_x(u,.) > 0 for at least one of the countably many x. So E_* is countable.
It is contained in [-4-4 lambda, 4+4 lambda] by Theorem 1 (ii), as sigma(h) c [-2-2 lambda, 2+2 lambda].
For u not in E_* and a.e. theta_1 Theorem 1 (iii) applies, and a divergent time average implies an infinite supremum.

*Corollary 3 (c)* is Theorem 1 (ii), (iii) and Theorem 2.

*Corollary 4.* Fix t. As s -> 0, H^{(s)} -> H_u in norm, so e^{-itH^{(s)}} g(H^{(s)}) delta_{(k,k)} -> e^{-itH_u} g(H_u) delta_{(k,k)} in l^2. By Fatou's lemma for the sum over x,
liminf_{s->0} sup_{t'} sum_x |x|^p |<delta_x, e^{-it'H^{(s)}} g(H^{(s)}) delta_{(k,k)}>|^2 >= sum_x |x|^p |<delta_x, e^{-itH_u} g(H_u) delta_{(k,k)}>|^2 for every t, and the supremum over t of the
right side is infinite by (3). QED

## 4. What was known, what is new

* The algebra (the state sum_n (-1)^n |n,n> is an exact eigenstate of energy u when the two species see opposite potentials) is the eta-pairing of C. N. Yang (1989; not read, cited through the next paper). For the many-body Hubbard
  chain with *spin disorder* h_i S^z_i it was used by X. Yu, D. Luo, B. K. Clark, *Beyond many-body localized states in a spin-disordered Hubbard model*, Phys. Rev. B 98, 115106 (2018),
  arXiv:1803.02838 (read: Sections I, II, equations (1)-(5)): there [H, eta_+] = U eta_+ and the states eta_+^N |ref> have logarithmic entanglement; no statement on two-particle transport, no quasi-periodic
  potential, numerics plus symmetry arguments.
* Bourgain-Kachkovskiy (refereed, GAFA) note the bounded solution at U = 0, E = 0 (Remark 2.4 (5)), without a dynamical statement.
* For large u and theta_1 - theta_2 near the symmetric value, absolutely continuous spectrum in the separated band near u was *announced* by Bourgain, Jitomirskaya and Kachkovskiy ("[BJK], in preparation" in the source; AMS abstract 1137-47-103, 2018,
  "Preliminary report"). The paper is listed under "preprints in final stages" in S. Jitomirskaya's CV and I found no public version (search of 22 December 2026).
* New here, as far as I could find: the conservation law turned into a *proof* of dynamical delocalization for arbitrary bounded V, for all u outside a countable set (the orthogonality argument), also when E = u lies
  inside the non-interacting spectrum, where nothing was known; the t^{1/2} lower bound without any assumption on V; the observation that every excluded energy U_j = f(j) has its own line (4).

## 5. What this does and does not settle

* **P413.** Settles one natural reading: for *dynamical* localization the exclusion of the energies near U_j in Theorem 2.3 is necessary, also when U_j lies in the non-interacting spectrum, for v = cos and for every v
  with v(theta+1/2) = -v(theta) (with f(j) outside a countable set). It does **not** decide the spectral type at these energies when U_j lies inside the non-interacting spectrum: pure point spectrum with badly localized
  eigenfunctions is not excluded by the argument. It concerns only the lines (4), which have measure zero in the phases; by Corollary 4 bounds uniform in the phases are excluded.
* **P411.** Shows that the "decoupling" statement, if localization is understood dynamically and if all phases (theta_1,theta_2) are allowed, is false for v = cos: on the line theta_2 = theta_1 + 1/2 it fails for arbitrarily small u,
  although the non-interacting system is dynamically localized for a.e. theta_1. It does not say anything for generic phases, for equal phases theta_1 = theta_2 (the physical case), or for v without symmetry.
* **P412.** Gives a rigorous instance of delocalization that is created by the interaction in the localized regime lambda > 1 of the almost Mathieu model. The numerical work of Frahm-Shepelyansky is for two particles in
  the *same* potential (theta_1 = theta_2); that case is not touched.
* For p <= 1 no statement is made about moments.

## 6. Sanity checks

* `dyn_check.py` (floating point, 91 x 91 sites, lambda = 1.5, golden mean, theta_1 = 0.1234): for u = 1 and theta_2-theta_1 = 1/2 the quantity |ell(psi_t)| equals 1 to 6 digits, and the second moment grows (26.6, 39.9, 47.7, 52.3, 63.6, 70.4, 72.3, 84.1 at
  t = 50, 100, ..., 400); for theta_2-theta_1 = 0.37 it stays between 12 and 17; for u = 0 it stays below 9 in both cases.
* `exceptional_check.py`: in finite volume N = 7 there are 30 values u != 0 with a second eigenvector at energy u, all in [-5.572, 5.572] with diam sigma(h) = 5.824, and the vectors R for different u are orthogonal to 4e-15.
  So exceptional values are not an artefact of the proof; in infinite volume one should expect a dense countable set in the bulk.
* V = 0: H_u = u-Hubbard dimer; E = u is the end point of the bound state band sign(u)(u^2 + 16 cos^2(K/2))^{1/2} (total quasi-momentum K = pi), in agreement with 3.3.

## 7. Sources read

1. arXiv:1811.09692 (TeX), Sections 1, 2, Lemma 3.1. Refereed (GAFA 2019).
2. S. Jitomirskaya, H. Krueger, *Exponential dynamical localization for the almost Mathieu operator*, CMP 322 (2013) 877-882, arXiv:1208.2674: Theorem 1.1, Corollary 1.2 and the introduction. Refereed.
3. arXiv:1803.02838 (Yu-Luo-Clark), Sections I and II. Refereed (PRB).
4. K. Frahm, D. Shepelyansky, *Freed by interaction kinetic states in the Harper model*, EPJB 88 (2015), arXiv:1509.02788: abstract, introduction, equations (1)-(5). Refereed; numerical.
5. AMS abstract 1137-47-103 (January 2018), Bourgain-Jitomirskaya-Kachkovskiy, "Preliminary report". Not refereed.

## Corrections after the audit (22 December 2026)

These points come from Section 6 of AUDIT.md. No proof changes. Here v = 2 cos 2 pi theta; in Bourgain-Kachkovskiy v = cos 2 pi theta, so
their coupling is twice the lambda of this file.

1. Meaning for P413. Theorem 2.3 of Bourgain-Kachkovskiy is about Anderson localization (pure point spectrum with exponentially decaying
   eigenfunctions) and contains no dynamical statement. The result says only this: a version of that theorem for dynamical localization, if
   there is one, has to exclude the energies near U_j. About Theorem 2.3 itself nothing follows. Anderson localization in the spectral sense
   near these energies is not excluded: the conservation law is compatible with a complete set of finitely supported eigenfunctions (AUDIT.md, S11).
2. Lines. For the contact interaction u delta_{n_1 n_2} only the line j = 0, theta_2 = theta_1 + 1/2, is proved. For j != 0 one has f(j) = 0,
   and it is not shown that 0 is not exceptional. For general f the condition is that f(j) avoids the countable set E(V,W).
3. Quantifiers. In Corollary 3 (b) omega is fixed and the statement holds for a.e. theta_1; this fits the remark on line segments in
   Bourgain-Kachkovskiy (arXiv source, l. 1258-1260). For the comparison with Theorem 2.3, where the phases are fixed and a small set of omega
   is removed, the following variant is needed. *For every theta_1 there is a countable set of u outside of which the conclusion of (b) holds
   for a.e. omega.* The proof is the same, with d omega in place of d theta_1 (omega -> H_u is strongly continuous); checked by the auditor.
4. Corollary 4 and "uniform in the phases": for U = 0 and lambda > 1 bounds uniform in the phase fail already, because h_theta has purely
   singular continuous spectrum for a dense G_delta of theta (Jitomirskaya-Simon, CMP 165 (1994) 201-205). New is only the limit
   theta_2 -> theta_1 + 1/2 at a fixed typical theta_1, near E = u.
5. "Arbitrarily small u" always means: for all u outside a countable set. For |u| <= ||G|| no single admissible pair (u, theta_1) is exhibited.
6. Small u inside the non-interacting spectrum: |sigma(h)| = 4 |1 - |lambda|| (Jitomirskaya-Krasovsky, Math. Res. Lett. 9 (2002),
   arXiv:math/0107061, Theorem 2), so sigma(h) - sigma(h) contains a neighbourhood of 0. For lambda > 3 it contains all |u| < 4 lambda - 12.
7. In Corollary 3 (c) the condition is |u| > 4 + 4 |lambda|, and the bounds of Theorem 2 are for g = 1.
8. (2) and Theorem 2 are statements on the l^1 mass of the diagonal, not on probability. They do not say that a positive part of the wave packet
   leaves every ball, they do not give continuous spectrum, and for p = 2 the bound T^{1/2} is not diffusion.
9. Theorem 1 holds for every bounded V, so also for two particles in opposite random potentials. The cause is the sign symmetry between the two
   potentials, not quasi-periodicity. The known random decoupling theorem (Aizenman-Warzel, CMP 290 (2009)) is about particles in the same
   potential, and that case is not touched.
10. Credits to add: Germinet-Jitomirskaya, Rev. Math. Phys. 13 (2001) 755-765, for Corollary 3 (a); Froehlich-Schenker, J. Math. Phys. 57 (2016)
   023305 (dephasing: formally u imaginary); Damanik-Tcheremchantsev, CMP 236 (2003) 513-534, Corollary 1.1 (one energy forces growth of moments); Yu-Luo-Clark
   already say in words that opposite potentials lead to delocalized pairs. The phases in Remark 2.4 (5) of Bourgain-Kachkovskiy are a misprint:
   for v(theta+1/2) = -v(theta) one needs theta_2 = theta_1 + 1/2.
