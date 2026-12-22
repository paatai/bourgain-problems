# P257: total curvature of nodal lines on real-analytic surfaces, a polynomial bound

Curated by Paata Ivanisvili

**Status: PARTIAL-CLAIM (proved bound).** Scope: for every compact connected real-analytic Riemannian surface (M,g) without boundary and
every real eigenfunction phi, Delta phi + E phi = 0, E >= 1:

    K_phi <= C_M E int_M N(x)^2 dA(x) <= C'_M E^{3/2},      N(x) = 1 + log( sup_{B(x,r)} |phi| / sup_{B(x,r/8)} |phi| ),   r = eps_M E^{-1/2},

for the integral of the absolute geodesic curvature over the regular part of the nodal set, and also for the polygonal version of Bourgain and
Rudnick, whatever convention is used at the singular points. This is an explicit polynomial bound, so it answers the "more modest" form of their
question and replaces the bound exp(C_M sqrt(E)) of this repository. **The estimate K_phi << E itself is not proved here.**

An independent reconstruction of the bound K_phi <= C_M E^{3/2} from the bare statement exists (BLIND.md in this folder, verdict RECONSTRUCTED); this text is not audited yet.
Written by an AI worker (Grok Build). The numerical part is evidence only and is not used in the proof. Date: 22 December 2026.

Contents: 1 the question; 2 the theorem; 3 notation and scaling; 4 the local theorem; 5 geodesic curvature and singular points; 6 summation over discs
and the two global inputs; 7 examples and numerics; 8 what this does and does not settle; 9 credit; 10 literature check; 11 reasons to doubt;
12 log and list of files. Section 6 uses the curvature estimates of Sections 4 and 5 only through the two inequalities (21) and (22), so a
better local bound can be inserted there without other changes.

In formulas C denotes absolute constants and C_M constants that depend only on (M,g) (including a choice of coordinate charts); both can change from
line to line.

---

## 1. The question at the source

Source: J. Bourgain, Z. Rudnick, "On the geometry of the nodal lines of eigenfunctions of the two-dimensional torus", Ann. Henri Poincare 12
(2011), 1027-1053, arXiv:1012.3843. Read in the arXiv version (TeX file and PDF; the equation numbers are those of the PDF).

**The eigenfunctions.** On the torus R^2/Z^2 the eigenvalues are 4 pi^2 E, E = n_1^2 + n_2^2; the authors "abuse notation and refer to E as the eigenvalue" (page 1). phi is a real eigenfunction and
N_phi = {phi = 0} is its nodal set (formula (1.2)). For a general surface we write Delta phi + E phi = 0; this only changes constants.

**Structure of the nodal set** (Introduction): "For any two-dimensional surface, it is known [Ch] that the nodal lines are a union of
C^2-immersed circles, with at most finitely many singular points and the nodal lines through a singular point form an equiangular system".

**Definition of the total curvature** (Section 1.2 "Total curvature"):

- For a C^2 curve with arc length parametrisation gamma: [0,l] -> C, "the total curvature is (1.13) K(C) = int_0^l ||gamma''(s)|| ds."
- "When one varies the curve C, the formula (1.13) is clearly continuous in the C^2 topology and hence can be used to define the total curvature of
  any continuous curve as the limit of the total curvature of its smooth perturbations. However, there is definition of total curvature which makes
  sense for any continuous curve, which starts with defining the total curvature of a polygon as the sum of the angles subtended by the prolongation
  of any of its sides and the next one, and then for any continuous curve C setting (1.14) K(C) = sup_P K(P) where the supremum is over all polygons
  P inscribed in C. One can show that for C^2 curves this definition coincides with (1.13) (see [M])."
- Footnote: "Alternatively one can take (1.15) K(C) = lim_P K(P), where the limit is over all polygons P inscribed in C for which the maximal
  distance between adjacent vertices tends to zero; this definition works for curves in arbitrary Riemannian manifolds [CL]."

**The torus bound:** "We claim that the total curvature K_phi of the nodal set for an eigenfunction phi with eigenvalue E is bounded by
(1.16) K_phi << E." The proof reduces to smooth nodal sets by a small perturbation inside the eigenspace and "invokes continuity of the total
curvature in the C^2-topology"; it then uses that the nodal set is semi-algebraic.

**The question** (Section 1.3, Remark (3)): "One can easily obtain the analogue of (1.16) for the total curvature of the nodal sets on the sphere
using similar arguments to those on the torus. At the time of this writing, it is not clear to us if there is an estimate of the type (1.16) for
general real-analytic surfaces, or even, more modestly, any explicit bound K_phi < K(E) for the total curvature."

**Singular points.** The source does not say separately how the finitely many singular points are treated. We therefore cover every reading.
Put Z = {phi = 0}, Sing = {phi = 0, d phi = 0} (a finite set, see 4.9), and let k_p >= 2 be the order of vanishing of phi at p in Sing. Near p the
set Z consists of 2 k_p smooth arcs that leave p with equal angles pi/k_p.

- *Regular part.* K_phi := int_{Z \ Sing} |k_g| ds_g, k_g = geodesic curvature. If one follows Z as a union of immersed circles that pass straight
  through the singular points, as in the quotation above ([Ch] is Cheng's theorem), this is exactly formula (1.13) for these circles.
- *Polygonal version, or any other way to run through Z.* Write Z as a union of closed curves in any way (each regular point is passed once).
  At p there are k_p passages, each from one of the 2 k_p arcs to another one. The exterior angle of a passage is between 0 (straight) and
  pi - pi/k_p (adjacent arcs). For a piecewise C^2 curve the total curvature (1.14)/(1.15) is the integral of |k_g| over the C^2 pieces plus the sum
  of the exterior angles. So for every choice

      K_phi <= K_phi^{poly} <= K_phi + sum_{p in Sing} k_p (pi - pi/k_p) = K_phi + pi sum_{p in Sing} (k_p - 1).                      (1)

  The right end is also what one gets from smooth perturbations: the level lines {phi = +-eta} near p connect adjacent arcs.

So all versions are controlled by the two quantities K_phi and S_phi := sum_{p in Sing} (k_p - 1).

---

## 2. The theorem

Distances, balls B(x,r), the area dA and the arc length ds_g are those of g. For a real eigenfunction phi put

    r = eps_M E^{-1/2},      N(x) = 1 + log( sup_{B(x,r)} |phi| / sup_{B(x,r/8)} |phi| ) >= 1.                                      (2)

**Theorem 1.** Let (M,g) be a compact connected real-analytic Riemannian surface without boundary. There are eps_M in (0,1) and C_M, C'_M,
depending only on (M,g), such that for every real eigenfunction phi, Delta phi + E phi = 0, with E >= 1:

    (a)  K_phi = int_{Z \ Sing} |k_g| ds_g  <=  C_M E int_M N(x)^2 dA(x)  <=  C'_M E^{3/2},
    (b)  S_phi = sum_{p in Sing} (k_p - 1)  <=  C_M E int_M N(x) dA(x)  <=  C'_M E.

By (1), every version of the total curvature of Bourgain and Rudnick is <= C_M E int_M N^2 dA <= C'_M E^{3/2}.

**Corollary.** K_phi <= C E along every sequence of eigenfunctions for which int_M N^2 dA stays bounded (C depends on M and on this bound).

The first inequalities in (a) and (b) come from a local theorem in discs of radius about E^{-1/2} (Sections 4 and 5) and an average over the centres (6.1). The second ones use two
known facts, N <= C_M sqrt(E) (Donnelly and Fefferman; 6.2) and int_M N dA <= C_M (Donnelly-Fefferman and Roy-Fortin; 6.3).

The proof has a local part, which is a statement about solutions of Delta f + q f = 0 in the unit disc.

**Theorem 2 (local theorem).** There are absolute constants eps_0 in (0, 1/100] and C with the following property. Let q satisfy

    (H)   q is holomorphic in {zeta in C^2 : |zeta| < 10}, |q| <= eps_0 there, and q is real on R^2,

let f be a real C^2 solution of Delta f + q f = 0 in a neighbourhood of the closed unit disc of R^2, M_0 = max_{|z| <= 1} |f| > 0, let N >= 1 and
assume that |f(z_1)| >= e^{1-N} M_0 for some z_1 with |z_1| <= 1/4. Put Gamma = {z : |z| < 1/2, f(z) = 0, grad f(z) != 0} and let k_0 be the
Euclidean curvature of Gamma. Then

    (i)    H^1(Gamma) <= C N,
    (ii)   int_Gamma |k_0| ds <= C N^2,
    (iii)  sum_{|p| < 1/2, f(p) = 0} (ord_p f - 1) <= C N.

---

## 3. Notation, charts and scaling

C is identified with R^2, D(z,rho) = {|zeta - z| < rho}, D_rho = D(0,rho). For zeta in C^2 write zeta = x + i y with x, y in R^2 and
|zeta|^2 = |x|^2 + |y|^2.

**3.1 Isothermal analytic charts.** Every point x_0 of M has a neighbourhood with real-analytic isothermal coordinates. *Proof.* Choose an analytic
curve through x_0 and solve Delta_g u = 0 with analytic Cauchy data (Cauchy-Kovalevskaya; Delta_g is elliptic, so no curve is characteristic), with
d u(x_0) != 0. The form *du is closed and analytic, so *du = d v locally, |du| = |dv| and du is orthogonal to dv; (u,v) are analytic isothermal
coordinates near x_0. QED. Translations and dilations of isothermal coordinates are isothermal. By compactness there are finitely many analytic
isothermal charts kappa_a : U_a -> R^2, a <= A, with kappa_a(U_a) containing the closed disc of radius 4 about 0 and with
M = union of the sets kappa_a^{-1}(D_1). Write g = rho_a |dx|^2 in the chart, rho_a > 0 analytic.

The function rho_a extends to a holomorphic function near the closed disc of radius 3 in C^2 (the local power series at real centres agree on
overlaps: if two complex balls with real centres meet, then their intersection is convex and contains the real part of each of its points, so it
contains an open set of R^2). By compactness there are delta_0 in (0,1/2) and C_0 >= 1 such that for all a

    rho_a is holomorphic and |rho_a| <= C_0 in {zeta in C^2 : dist(zeta, closed D_3) < delta_0},   rho_a >= 1/C_0 on the closed real disc D_3.   (3)

**3.2 Scaling.** Let x in M, choose a chart a with x^ := kappa_a(x) in D_1, and put

    t = 0.7 r rho_a(x^)^{-1/2},    iota(z) = kappa_a^{-1}(x^ + t z),    f(z) = phi(iota(z)),    q(z) = t^2 E rho_a(x^ + t z).                (4)

Since Delta_g = rho_a^{-1} Delta in the chart, Delta f + q f = 0. We have t <= 0.7 eps_M C_0^{1/2}. If eps_M is small, depending on C_0, delta_0,
eps_0 only, then for |zeta| < 10 the point x^ + t zeta is in the set of (3), so q is holomorphic there, |q| <= 0.49 eps_M^2 C_0^2 <= eps_0, and q is
real on R^2. So **(H) holds**.

**3.3 Metric balls and discs.** The Cauchy estimates and (3) give |log rho_a(x^ + t z) - log rho_a(x^)| <= C_M t <= 0.02 for |z| <= 10 if eps_M is
small. Hence iota is a diffeomorphism of D_10 onto an open set and

    e^{-0.01} (0.7 r) |dz| <= ds_g <= e^{0.01} (0.7 r) |dz|     on D_10.                                                             (5)

For 0 < s <= 5 this gives iota(D_s) in B(x, 0.7 e^{0.01} r s) (use the straight segment from 0), and B(x, 0.7 e^{-0.01} r s) in iota(D_s) (a path
from x that leaves iota(D_s) has length at least 0.7 e^{-0.01} r s before it leaves). Because 0.7 e^{0.01} < 1, e^{0.01}/(0.7*8) = 0.1804 < 1/4
and e^{0.01}/(0.7*4) = 0.3608 < 1/2:

    iota(D_1) in B(x,r),      B(x,r/8) in iota(D_{1/4}),      B(x,r/4) in iota(D_{1/2}).                                            (6)

**3.4 The growth hypothesis.** Let M_0 = max over the closed unit disc of |f|. phi is analytic and not identically zero on the connected surface M, so
M_0 > 0. By (6), sup_{D_{1/4}} |f| >= sup_{B(x,r/8)} |phi| = e^{1-N(x)} sup_{B(x,r)} |phi| >= e^{1-N(x)} M_0. So there is z_1 with |z_1| <= 1/4 and

    |f(z_1)| >= e^{1-N} M_0,       N = N(x).                                                                                      (7)

Hence for every x in M the function f of (4) satisfies all hypotheses of Theorem 2 with N = N(x).

---

## 4. Proof of Theorem 2

Throughout Section 4 the hypotheses of Theorem 2 hold. eps_0 is an absolute constant, eps_0 <= 1/100. dm = d theta/(2 pi) on the unit circle T.

### 4.1 Null coordinates and holomorphic extension of f

For zeta = (zeta_1, zeta_2) in C^2 put w = zeta_1 + i zeta_2, w' = zeta_1 - i zeta_2. Then |zeta|^2 = (|w|^2 + |w'|^2)/2, the real points are the
points with w' = conj(w), and d^2/dzeta_1^2 + d^2/dzeta_2^2 = 4 d_w d_{w'}. Put P_s = {|w| < s, |w'| < s} and m = max(|w|,|w'|). By (H),
Q(w,w') := q(zeta) is holomorphic on P_2 with |Q| <= eps_0. If zeta = x + i y with x, y in R^2, then |w|, |w'| <= |x| + |y|, so

    {x + i y : |x| + |y| < s} is contained in P_s.                                                                                  (8)

If u(w,w') is holomorphic and 4 u_{ww'} + Q u = 0, then z -> u(z, conj z) solves Delta f + q f = 0. For u holomorphic in P_s put

    (Ku)(w,w') = -(1/4) int_0^w int_0^{w'} Q(sigma,sigma') u(sigma,sigma') d sigma' d sigma,       so that 4 (Ku)_{ww'} = -Q u,

and u^#(w,w') = conj( u(conj w', conj w) ). Q^# = Q, because both sides are holomorphic and agree for w' = conj(w) (q is real on R^2).
Substituting sigma -> conj sigma' and sigma' -> conj sigma gives (Ku)^# = K(u^#). If u = u^#, then u is real at the real points.

**Lemma 1.** f is the restriction to |z| < 1 of a function f_C(zeta) = u(w,w') that is holomorphic in P_1, and

    |f_C| <= 12 M_0 (1 - m)^{-1/2}  in P_1.     In particular |f_C(x + i y)| <= C_1 M_0 for |x| + |y| <= 31/32, C_1 = 68,              (9)

and |grad f| <= C M_0 on the disc D_{15/16}.

*Proof.* *Step 1 (solutions with given g).* Let X be the real Hilbert space of all g(w) = sum_{n>=0} g_n w^n in the Hardy space H^2 of the unit
disc with g_0 real, ||g||^2 = sum |g_n|^2. Put g*(w') = conj(g(conj w')) and u_0(w,w') = g(w) + g*(w') - g(0). We solve u = u_0 + K u in the
Banach space of holomorphic functions on P_1 with norm |||u||| = sup |u| (1 - m)^{1/2} < infinity. Since |g(w)| <= ||g|| (1-|w|^2)^{-1/2}, we have
|||u_0||| <= 3 ||g||. Integrating along radii,

    |Ku| <= (eps_0/4) |||u||| int_0^1 int_0^1 (1 - max(s,s'))^{-1/2} ds ds' = (eps_0/4) |||u||| int_0^1 2m (1-m)^{-1/2} dm = (2 eps_0/3) |||u|||.

So K is a contraction with |||K||| <= 2 eps_0/3 < 1/100, there is a unique solution u = u_g, it depends real-linearly on g, and
|||u_g||| <= 6 ||g||, sup |K u_g| <= 4 eps_0 ||g||. As u_0^# = u_0, uniqueness gives u_g^# = u_g. Hence R[g](z) := u_g(z, conj z) is a real solution
of Delta R + q R = 0 in the unit disc, and

    R[g](z) = 2 Re g(z) - g(0) + k_g(z),    |k_g| <= 4 eps_0 ||g||.                                                                (10)

k_g is continuous on the closed unit disc: write K u_g(w,w') = -(1/4) w w' int_0^1 int_0^1 (Q u_g)(tau w, tau' w') d tau d tau'; the integrand is
dominated by C (1 - max(tau,tau'))^{-1/2}, which is integrable, so dominated convergence applies up to the boundary.

*Step 2 (all boundary values occur).* L_0 g := 2 Re g - g(0) on T equals g_0 + sum_{n>=1} (g_n e^{i n theta} + conj(g_n) e^{-i n theta}). So L_0 is a
bijection from X onto real L^2(T,dm), and ||L_0 g||^2 = g_0^2 + 2 sum_{n>=1} |g_n|^2 >= ||g||^2. The map L g := L_0 g + k_g|_T satisfies
||(L - L_0) g|| <= 4 eps_0 ||g||, so L is invertible with ||L^{-1}|| <= 1/(1 - 4 eps_0) <= 2. Take g := L^{-1}(f|_T), so ||g|| <= 2 M_0.

*Step 3 (R[g] = f).* Let d = R[g] - f, a real C^2 solution of Delta d + q d = 0 in D_1. d is in L^2(D_1), since g is in H^2 and k_g, f are bounded.
On the circles |z| = rho, rho -> 1, we have d(rho e^{i theta}) -> L g - f = 0 in L^2(T). Let W(z) = int_{D_1} G(z,zeta) q(zeta) d(zeta) dA(zeta)
with the Green function G(z,zeta) = (1/2pi) log|(1 - z conj zeta)/(z - zeta)|. Then -Delta W = q d, and W(z) -> 0 uniformly as |z| -> 1 because
||G(z,.)||_{L^2(D_1)} -> 0. So d - W is harmonic, its L^2 means on circles increase with rho and tend to 0, hence d = W. Since
int_{D_1} G(z,zeta) dA(zeta) = (1 - |z|^2)/4 <= 1/4, Schur's test gives ||d||_{L^2(D_1)} = ||W||_{L^2(D_1)} <= (eps_0/4) ||d||_{L^2(D_1)}, so d = 0.

So f_C = u_g extends f, and |u_g| <= 6 ||g|| (1-m)^{-1/2} <= 12 M_0 (1-m)^{-1/2}. With (8) this gives (9) (12 * 32^{1/2} < 68). The gradient bound
follows from Cauchy's estimate on complex discs of radius 1/64 in the coordinate directions around the points of D_{15/16}. QED.

### 4.2 A positive solution and the equation for psi

**Lemma 2.** There is a real solution f_0 of Delta f_0 + q f_0 = 0 in D_2 with |f_0 - 1| <= 2 eps_0 there, and a := d_z log f_0 satisfies
2|a| <= 1 and |grad a| <= C on the closed disc D_1. (d_z = (d_x - i d_y)/2.)

*Proof.* On P_2 put u = sum_{j>=0} K^j 1. By induction |K^j 1| <= (eps_0/4)^j (|w||w'|)^j/(j!)^2 <= eps_0^j/(j!)^2. So the series converges,
u = 1 + K u, |u - 1| <= 2 eps_0, and u^# = u. Put f_0(z) = u(z, conj z). Cauchy's estimates for u - 1 on polydiscs of radius 1 bound all first and
second derivatives by 4 eps_0 on P_1 (closed). Since d_z f_0 = u_w and |f_0| >= 1 - 2 eps_0, we get |a| <= 5 eps_0 and |grad a| <= C eps_0. QED.
(This is a version of Lemma 3.3 of Nazarov, Polterovich and Sodin, Amer. J. Math. 127 (2005), 879-910, with derivatives.)

Put **psi = f/f_0** and **v = 2 d_z psi = psi_x - i psi_y** on D_1. From 0 = Delta f + q f = psi (Delta f_0 + q f_0) + f_0 Delta psi + 2 grad f_0 . grad psi
we get f_0 Delta psi + 2 grad f_0 . grad psi = 0. With grad log f_0 = (2 Re a, -2 Im a) and grad psi = (Re v, -Im v):

    d_zbar v = (1/2) Delta psi = - grad log f_0 . grad psi = - (conj(a) v + a conj(v)).                                            (11)

At a zero of f we have grad f = f_0 grad psi. So Gamma = {z in D_{1/2} : psi = 0, v != 0}.

### 4.3 One complex variable

**Lemma 3.** Let I be a closed interval in R of length |I| <= 2, S = {tau in C : dist(tau,I) < 1/64}, G holomorphic in S with |G| <= 1, t_0 in I
and G(t_0) != 0. Put Lambda = log(1/|G(t_0)|). Then, with an absolute constant C,

    (a)  the number of zeros of G in I, with multiplicity, is at most C Lambda;       (b)  int_I log(1/|G(t)|) dt <= C Lambda.

*Proof.* Choose eta in (1/128, 1/64) such that G has no zero on the boundary of S' = {dist(tau,I) < eta}. Let a_1,...,a_n be the zeros of G in S',
let g(tau,sigma) be the Green function of S' (g = -log|tau - sigma| + harmonic, zero boundary values, symmetric), and u = -log|G| >= 0. Then
h := u - sum_j g(.,a_j) is harmonic in S', and h = u >= 0 on the boundary, so h >= 0. In particular

    sum_j g(t_0,a_j) + h(t_0) = Lambda,    all terms >= 0.                                                                        (12)

*Claim 1: g(b,t) >= c_2 > 0 for all t in I and all b with dist(b,I) <= eta/2.* The disc D(t,eta) is in S', so g(b,t) >= log(eta/|b-t|) >= log 2 if
|b - t| <= eta/2. If |b - t| > eta/2, let b' be the point of I nearest to b and follow the path from t to b' in I and then the segment from b' to b.
Its length is at most 3. Let c_0 be the last point of the path at distance eta/2 from t; g(c_0,t) >= log 2. For every later point c of the path the disc
D(c,eta/2) lies in S' and does not contain t, so g(.,t) is positive and harmonic in it, and by Harnack's inequality it changes at most by a factor 3 on
D(c,eta/4). At most 12/eta + 1 such steps lead from c_0 to b. So g(b,t) >= 3^{-12/eta - 1} log 2.

*(a)* By (12) and Claim 1 the number of the a_j in I is at most Lambda/c_2.

*Claim 2: V(b) := int_I g(b,t) dt <= C g(b,t_0) for all b in S'.* Since S' is in D(t,3) for t in I, V(b) <= int_I log(3/|b-t|) dt <= 2(1 + log 3).
On the set {dist(b,I) <= eta/2} we have g(b,t_0) >= c_2, so V <= C g(.,t_0) there. In the rest of S' both functions are harmonic, and both vanish on the
boundary of S', so the maximum principle gives V <= C g(.,t_0) there too.

*(b)* By Harnack's inequality (at most 2/(eta/2) + 1 discs with centres in I), h(t) <= C h(t_0) for t in I. With Claim 2, the symmetry of g and (12),
int_I u dt = sum_j V(a_j) + int_I h dt <= C sum_j g(t_0,a_j) + C h(t_0) <= C Lambda. QED.

### 4.4 The L^1 bound for log(M_0/|f|)

Put A(z) = log( C_1 M_0/|f(z)| ) for |z| <= 31/32. Then A >= 0, and A(z_1) <= log C_1 + N - 1 <= 5N by (7).

**How the lemma is applied.** Let b be a point of the plane, |theta| <= pi, and let I be an interval of length at most 2 with b + t e^{i theta} in the closed disc D_{15/16}
for t in I. Then G(tau) = f_C(b + tau (cos theta, sin theta))/(C_1 M_0) is holomorphic in S, and |G| <= 1: the real part of the argument has norm
at most 15/16 + 1/64 and the imaginary part at most 1/64, and the sum is at most 31/32, so (9) applies. We call this *Lemma 3 on the segment* b + I e^{i theta};
there -log|G(t)| = A(b + t e^{i theta}).

**Lemma 4.** int_{D_{15/16}} A dA <= C N.

*Proof.* Use polar coordinates at z_1. Let l(theta) <= 15/16 + 1/4 be the length of the segment from z_1 to the circle |z| = 15/16 in direction theta. By
Lemma 3(b) on this segment with t_0 = 0, int_0^{l(theta)} A(z_1 + t e^{i theta}) dt <= C A(z_1) <= C N. Multiply by t <= 2 and integrate over theta. QED.

### 4.5 Intersections with rays

**Lemma 5.** For every z in the closed disc D_{3/4}: int_0^{2pi} #{t > 0 : z + t e^{i theta} in D_{1/2}, f(z + t e^{i theta}) = 0} d theta <= C N.

*Proof.* Let I_theta = {t >= 0 : z + t e^{i theta} in closed D_{15/16}} = [0,l(theta)], where 3/16 <= l(theta) <= 27/16. By Lemma 3(a), for every
t_0 in [1/16,3/16] the number in the integrand is at most C A(z + t_0 e^{i theta}). Average over t_0 in [1/16,3/16]; since 1 <= 16 t there, the number is
at most 128 C int_{1/16}^{3/16} A(z + t e^{i theta}) t dt. Integrate over theta and use Lemma 4. (For the null set of theta for which A = infinity on the whole
segment there is nothing to prove.) QED.

### 4.6 Length in small discs

**Lemma 6.** For every z in the closed disc D_{3/4} and 0 < rho <= 1/16: H^1({f = 0} cap D_{1/2} cap D(z,rho)) <= C N rho. Also
H^1({f = 0} cap D_{1/2}) <= C N. This proves (i).

*Proof.* {f = 0} cap D_{1/2} is the union of Gamma and a finite set (see 4.9; finitely many or countably many points do not matter). By the Cauchy-Crofton formula

    H^1(Gamma') = (1/4) int_0^{2pi} int_R #(Gamma' cap {z + (t + i s) e^{i theta} : t in R}) ds d theta,    Gamma' = Gamma cap D(z,rho).

Only |s| < rho <= 1/16 and |t| < rho <= 1/16 matter. For such s and t in I = [-1/16,1/8] we have |z + (t+is) e^{i theta}| <= 3/4 + (1/64 + 1/256)^{1/2}
< 15/16. By Lemma 3(a) on this segment the number of zeros with |t| <= 1/16 is at most C A(z + (t_0 + i s) e^{i theta}) for every t_0 in [1/16,1/8].
Average over t_0 and integrate first over theta. With a(tau) := int_0^{2pi} A(z + tau e^{i theta}) d theta,

    H^1(Gamma') <= C int_{-rho}^{rho} int_{1/16}^{1/8} a( (t^2 + s^2)^{1/2} ) dt ds.

For fixed s substitute tau = (t^2+s^2)^{1/2}, dt = tau d tau/t <= 16 tau d tau, 1/16 <= tau <= 3/16. The inner integral is at most
16 int_{1/16}^{3/16} a(tau) tau d tau <= 16 int_{D_{15/16}} A dA <= C N. So H^1(Gamma') <= C N rho. For the last claim cover D_{1/2} by boundedly many discs of
radius 1/16 with centres in D_{1/2}. QED.

### 4.7 The similarity principle v = e^s F

If f has no zero in D_{1/2} there is nothing to prove in Theorem 2. **From now on there is z_0 in D_{1/2} with f(z_0) = 0.**

On D_{15/16} put h = -( conj(a) + a conj(v)/v ) where v != 0 and h = 0 where v = 0. By (11), d_zbar v = h v everywhere on D_{15/16}, and |h| <= 2|a| <= 1. Let

    s(z) = (1/pi) int_{D_{15/16}} h(zeta)/(z - zeta) dA(zeta),        F = e^{-s} v   on D_{15/16}.                                 (13)

**Lemma 7.** (a) |s| <= 2, and |s(z) - s(z')| <= C |z - z'|^{1/2} for z, z' in D_{15/16}. (b) F is holomorphic in D_{15/16}. (c) |F| <= C M_0 in D_{15/16}, and
|F(z_2)| >= e^{-2-N} M_0 for some z_2 in D_{1/2}. (d) If f(p) = 0, |p| < 15/16 and k = ord_p f >= 1, then F vanishes at p exactly to order k - 1.

*Proof.* (a) int_{D_{15/16}} dA(zeta)/|z - zeta| is largest for z = 0, where it is 2 pi (15/16). With delta = |z - z'|,

    |s(z) - s(z')| <= (1/pi) int_{D(z,2 delta)} (1/|z-zeta| + 1/|z'-zeta|) dA + (1/pi) int_{2 delta <= |zeta-z| <= 2} 2 delta/|zeta - z|^2 dA
                   <= C delta (1 + log^+(1/delta)) <= C delta^{1/2}.

(b) s is continuous, d_zbar s = h in the sense of distributions, and s is in W^{1,2}_loc (the d_z-derivative is the Beurling transform of a bounded function
with compact support). v is C^1. So the product rule gives d_zbar F = e^{-s}(d_zbar v - h v) = 0 in the sense of distributions, and F is holomorphic by
Weyl's lemma. (Second proof: near a point where v != 0 the function h is smooth, so s is smooth there and d_zbar F = 0 classically; F is continuous and
vanishes where v = 0; so F is holomorphic by Rado's theorem.)

(c) |v| = |grad psi| <= |grad f|/f_0 + |f| |grad f_0|/f_0^2 <= C M_0 on D_{15/16} by Lemmas 1 and 2, and |e^{-s}| <= e^2. For the lower bound, psi(z_0) = 0 and
|psi(z_1)| = |f(z_1)|/f_0(z_1) >= e^{1-N} M_0/2 by (7), since f_0 <= 2. As |z_0 - z_1| <= 3/4, the mean value theorem on the segment [z_0,z_1], which lies in D_{1/2},
gives z_2 with |v(z_2)| = |grad psi(z_2)| >= (4/3)(e/2) e^{-N} M_0 >= e^{-N} M_0. Finally |e^{-s}| >= e^{-2}.

(d) psi is real-analytic and vanishes at p to order k (f_0 > 0). Let P_k be its leading homogeneous part. Comparing the terms of degree k-2 in
Delta psi = -2 grad log f_0 . grad psi gives Delta P_k = 0, so P_k = Re(c (z-p)^k) with c != 0, and v = 2 d_z psi = k c (z-p)^{k-1} + O(|z-p|^k). So |F| is
comparable to |z-p|^{k-1} near p. QED.

### 4.8 Zeros and logarithmic derivative of F

**Lemma 8.** Let b_1,...,b_m be the zeros of F in the closed disc D_{3/4}, repeated by multiplicity. Then m <= C N, and

    F'/F = sum_{j=1}^m 1/(z - b_j) + R(z),     |R| <= C N on D_{5/8}.                                                              (14)

*Proof.* Let R_1 = 7/8 and let b_1,...,b_n (n >= m) be the zeros in the open disc D_{R_1} (finitely many). Put B_j(z) = R_1 (z - b_j)/(R_1^2 - conj(b_j) z) and
F = G B_1 ... B_n. Then |B_j| = 1 for |z| = R_1, G has no zeros in D_{R_1}, and |G| <= C_2 M_0 there by the maximum principle, where |F| <= C_2 M_0. So
U := log(C_2 M_0/|G|) is harmonic and >= 0 in D_{R_1}, and by Lemma 7(c)

    U(z_2) + sum_{j<=n} log(1/|B_j(z_2)|) = log( C_2 M_0/|F(z_2)| ) <= log C_2 + 2 + N <= C N.                                      (15)

From 1 - |B_j(z)|^2 = (R_1^2 - |z|^2)(R_1^2 - |b_j|^2)/|R_1^2 - conj(b_j) z|^2 and |z_2| < 1/2 we get log(1/|B_j(z_2)|) >= c (R_1 - |b_j|). Hence

    sum_{j<=n} (R_1 - |b_j|) <= C N,     and m <= C N, because R_1 - |b_j| >= 1/8 for j <= m.                                       (16)

Now F'/F = G'/G + sum_{j<=n} [ 1/(z-b_j) + conj(b_j)/(R_1^2 - conj(b_j) z) ]. Let |z| <= 5/8; then |R_1^2 - conj(b_j) z| >= 49/64 - 35/64 = 14/64.
For j <= m the second term in the bracket is at most 4, in total at most 4m <= CN. For j > m we have |b_j| > 3/4, |z - b_j| >= 1/8, and the bracket equals
(R_1^2 - |b_j|^2)/((z - b_j)(R_1^2 - conj(b_j) z)), which is at most C (R_1 - |b_j|); by (16) the sum is at most CN. Finally |G'/G| = |grad U|, and by Harnack's
inequality U <= C U(z_2) <= CN on D_{3/4}, so |grad U| <= CN on D_{5/8}. QED.

### 4.9 Proof of (iii); singular points

By Lemma 7(d) and Lemma 8, sum_{|p|<1/2, f(p)=0} (ord_p f - 1) <= (number of zeros of F in D_{1/2}, with multiplicity) <= m <= C N. This is (iii). It also shows
that the points of D_{1/2} with f = 0, grad f = 0 are finite in number. Near such a point p, f = f_0(p) Re(c(z-p)^k) + O(|z-p|^{k+1}), and by the implicit
function theorem in polar coordinates {f = 0} consists of 2k smooth arcs that leave p with angles pi/k.

### 4.10 Proof of (ii): the curvature

Gamma is an embedded real-analytic curve (possibly with many components) on which v != 0. On an arc of Gamma where v = |v| e^{i alpha}, the unit normal is
nu = grad psi/|grad psi| = conj(v)/|v| = e^{-i alpha}, so |k_0| ds = |d alpha| = |d arg v|. Near each point of Gamma the functions h and s are smooth
(there v != 0), and v = e^s F. So along Gamma

    d arg v = Im ds + Im( (F'/F) dz ) = Im ds + sum_{j<=m} d arg(z - b_j) + Im(R dz).                                              (17)

Note that b_j is not in Gamma, since v(b_j) = 0. With |grad s| := |d_z s| + |d_zbar s| we get from Lemma 8 and (i)

    int_Gamma |k_0| ds <= int_Gamma |grad s| ds + sum_{j<=m} int_Gamma |d arg(z - b_j)| + C N H^1(Gamma).                            (18)

*Third term:* at most C N^2.

*Second term:* by the area formula for the C^1 map z -> arg(z - b_j) from Gamma to R/2piZ (Banach indicatrix),

    int_Gamma |d arg(z - b_j)| = int_0^{2pi} #(Gamma cap {b_j + t e^{i theta} : t > 0}) d theta <= C N      by Lemma 5 (|b_j| <= 3/4),

so the second term is at most m C N <= C N^2.

*First term:* **Lemma 9.** int_Gamma |grad s| ds <= C N (1 + log N).

*Proof.* Let y in Gamma and d_y = min(1/8, min_{j<=m} |y - b_j|) > 0. We first show

    |grad s(y)| <= C (1 + log N + log(1/d_y)).                                                                                    (19)

D(y,d_y) is contained in D_{5/8} and contains no zero of F. On D(y,d_y/2), Lemma 8 gives |F'/F| <= 2m/d_y + CN <= CN/d_y. There v != 0 and
conj(v)/v = e^{-2i Im s} conj(F)/F = exp(-2i Im s - 2i arg F). With Lemma 7(a) and |grad a| <= C we get for zeta in D(y,d_y/2)

    |h(zeta) - h(y)| <= 2|a(zeta) - a(y)| + |a(y)| | (conj(v)/v)(zeta) - (conj(v)/v)(y) | <= C( |zeta - y|^{1/2} + N |zeta - y|/d_y ).

Since h is smooth near y, d_zbar s(y) = h(y) and d_z s(y) = -(1/pi) p.v. int_{D_{15/16}} h(zeta)/(zeta - y)^2 dA(zeta). The principal value integral of
(zeta - y)^{-2} over discs centred at y is 0. So for delta = d_y/(2N) <= d_y/2,

    |d_z s(y)| <= (1/pi) int_{D(y,delta)} |h(zeta) - h(y)| |zeta - y|^{-2} dA + (1/pi) int_{delta <= |zeta - y| <= 2} |zeta - y|^{-2} dA
              <= C( delta^{1/2} + N delta/d_y ) + 2 log(2/delta) <= C + 2 log(4N/d_y),

which is (19). Next, log(1/d_y) <= log 16 + log^+( (1/16)/min_j |y - b_j| ), and by Lemma 6 (with z = b_j) and (i)

    H^1{ y in Gamma : min_j |y - b_j| < rho } <= min( C N, m C N rho ) <= min( C N, C N^2 rho ),     0 < rho <= 1/16.

Hence, writing log^+((1/16)/mu) = int_0^{1/16} 1_{mu < rho} d rho/rho,

    int_Gamma log^+( (1/16)/min_j |y - b_j| ) ds <= int_0^{1/16} min( C N, C N^2 rho ) d rho/rho <= C N (1 + log N)

(split at rho = 1/N). Integrate (19) over Gamma and use H^1(Gamma) <= C N. QED.

By (18) and Lemma 9, int_Gamma |k_0| ds <= C N (1 + log N) + C N^2 <= C N^2. This is (ii), and **Theorem 2 is proved.**

**Remark (where the square comes from).** All N^2 comes from int_Gamma |Im((F'/F) dz)|: CN zeros times CN crossings of each ray, plus the remainder R. The part of
the curvature that comes from the potential q (the function s) is only C N log N.

---

## 5. Geodesic curvature and singular points

**5.1 From Euclidean to geodesic curvature.** In the coordinate z of (4) the metric is e^{2 sigma(z)} |dz|^2 with e^{2 sigma(z)} = t^2 rho_a(x^ + t z). For
g = e^{2 sigma} |dz|^2 and a curve with Euclidean unit tangent T, Euclidean unit normal nu and D_T T = k_0 nu, the Levi-Civita connection is
nabla_X Y = D_X Y + X(sigma) Y + Y(sigma) X - <X,Y> grad sigma. So the normal part of nabla_T T is (k_0 - d_nu sigma) nu, and after normalisation
k_g = e^{-sigma} (k_0 - d_nu sigma). As ds_g = e^{sigma} ds,

    |k_g| ds_g <= (|k_0| + |grad sigma|) ds,        |grad sigma| = (t/2) |grad rho_a/rho_a| <= C_M t <= 1 on D_1 if eps_M is small.               (20)

**5.2 Local bound for the curvature.** Let x in M. By 3.4, Theorem 2 applies to f with N = N(x), and by (6) B(x,r/4) is contained in iota(D_{1/2}). The map iota takes Gamma
onto (Z \ Sing) cap iota(D_{1/2}) and preserves the order of vanishing. By (20) and Theorem 2 (i), (ii),

    int_{(Z \ Sing) cap B(x,r/4)} |k_g| ds_g  <=  int_Gamma |k_0| ds + H^1(Gamma)  <=  L(N(x)),       L(N) := C N^2.                              (21)

**5.3 Singular points.** By Theorem 2 (iii), for every x in M

    sum_{p in Sing cap B(x,r/4)} (k_p - 1)  <=  C N(x).                                                                             (22)

In particular Sing is finite (cover M by finitely many balls B(x,r/4)), and by 4.9 the set Z looks near p in Sing like 2 k_p arcs with angles pi/k_p between neighbours, since iota is
conformal. This was used in (1).

(21) and (22) are all that is used from Sections 4 and 5 in the next section. If Theorem 2 (ii) holds with another increasing function L(N) >= N instead of C N^2, then the first inequality
in Theorem 1 (a) holds with C L(N(x)) instead of N(x)^2.

---

## 6. Summation over discs and the two global inputs

### 6.1 Averaging over the centres

N is a continuous function on M. Indeed phi is uniformly continuous, and if dist(x,x') = delta, then every point of B(x',r) has distance at most delta from the closed ball B(x,r) (go
along a minimal geodesic from x); so sup_{B(x,r)} |phi| depends continuously on x, and the same holds for the denominator, which is positive.

**Lemma 10.** Let L be a continuous increasing function for which (21) holds for all x in M. Then

    K_phi <= C_M E int_M L(N(x)) dA(x),          S_phi <= C_M E int_M N(x) dA(x)          for all E >= 1.                                  (23)

*Proof.* By Tonelli's theorem and the symmetry of the distance,

    int_M ( int_{(Z \ Sing) cap B(x,r/4)} |k_g| ds_g ) dA(x) = int_{Z \ Sing} |k_g|(y) Area(B(y,r/4)) ds_g(y) >= c_M r^2 K_phi,

because Area(B(y,s)) >= c_M s^2 for 0 < s <= 1 and all y in M. By (21) the left side is at most int_M L(N) dA, and r^{-2} = eps_M^{-2} E. The second inequality follows in the same way
from (22). QED.

With L(N) = C N^2 this gives the first inequalities in Theorem 1 (a) and (b).

### 6.2 First input: N <= C_M sqrt(E)

Source: H. Donnelly, C. Fefferman, "Nodal sets of eigenfunctions on Riemannian manifolds", Invent. Math. 93 (1988), 161-183. Read as a scan of the
journal pages (Goettingen digitisation centre, volume PPN356556735_0093).

Setting there: M^n is a compact connected manifold with C^infinity metric, F a real eigenfunction, Delta F = -lambda F (Section 1); C_1 is an upper bound for the
absolute values of the sectional curvatures and h = b_1 C_1^{-1/2} with a constant b_1 (Section 4, page 173).

> **Theorem 4.2** (page 174). For any x in M, one has for delta < a_6 h,
> (i) max_{B(x,delta)} |F| >= (C_6 delta)^{C_7 sqrt(lambda) + C_8} max_{B(x,h/5) - B(x,h/10)} |F|,
> (ii) max_{B(x,delta)} |F| >= e^{-C_9 sqrt(lambda) - C_10} max_{B(x,2 delta)} |F|.
> The constants appearing depend only upon an upper bound for i) the absolute values of the sectional curvatures on M and ii) the diameter of M.

*Check of the hypotheses.* B(x,delta) are the balls of the Riemannian distance (page 173: "If x in M, let B(x,h) denote a ball of radius h centered at x"). F is any real
eigenfunction; it is normalised by max |F| = 1, which does not change the quotients. There is no lower bound on delta or lambda, so (ii) can be used at the wavelength scale. We need
r/2 < a_6 h, which holds if eps_M is small. Apply (ii) with delta = r/2, r/4, r/8:

    N(x) = 1 + log( sup_{B(x,r)} |phi|/sup_{B(x,r/8)} |phi| ) <= 1 + 3 (C_9 sqrt(E) + C_10) <= C_M sqrt(E)      for all x in M, E >= 1.          (24)

(The same follows from Theorem 4.1 of F. Nazarov, L. Polterovich, M. Sodin, "Sign and area in nodal geometry of Laplace eigenfunctions", Amer. J. Math. 127 (2005), 879-910,
arXiv:math/0402412, read there: "For any metric disc D in S, beta(D,f_lambda) <= a_1 sqrt(lambda)", where beta(D,f) = log(max_D |f|/max_{D/2} |f|) and S is a compact connected surface
with C^infinity metric. It has a short complete proof for surfaces.)

### 6.3 Second input: int_M N dA <= C_M

**Proposition 3.** int_M N dA <= C_M (1 + E^{-1/2} H^1(Z)) for all E >= 1. Hence int_M N dA <= C_M.

The second statement follows from the first one and from the upper bound in

> **Theorem 1.2** (Donnelly and Fefferman, page 161; M is "a real analytic manifold with real analytic metric", compact and connected).
> c_1 sqrt(lambda) <= H^{n-1}(N) <= c_2 sqrt(lambda).      [Here N is the nodal set of F; c_1, c_2 do not depend on lambda or F.]

(Their Section 7 says "We may assume lambda is sufficiently large". For 1 <= E <= E_0 the upper bound also follows from Theorem 2 (i) and (24): every ball B(x,r/4) contains nodal length at most
C r N(x) <= C_M, and C_M r^{-2} <= C_M E_0 balls cover M.)

*Published source for the first statement.* It is one half of a theorem of G. Roy-Fortin, "Nodal sets and growth exponents of Laplace eigenfunctions on surfaces", Anal. PDE 8 (2015), 223-255,
arXiv:1408.7101 (read in the arXiv version), which was announced with a sketch of proof in Nazarov-Polterovich-Sodin, Section 7.3, formula (7.1):

> **Theorem 1.** Let (M,g) be a smooth, closed Riemannian manifold of dimension two. There exist positive constants c_1, c_2 such that
> c_1 lambda^{1/2} A(lambda) <= H^1(Z_lambda) <= c_2 lambda^{1/2} (A(lambda) + 1).     (1.3.1)

Here A(lambda) = Vol(M)^{-1} int_M beta_p(lambda) dV_g(p), beta_p(lambda) = log( sup_{B_p} |phi_lambda|/sup_{alpha_0 B_p} |phi_lambda| ), B_p is the metric disc with centre p and radius
k_0 lambda^{-1/2}, "k_0 is a suitably small, positive constant", alpha_0 = q_-/(5 q^+), where q_- < q_i < q^+ bound the conformal factors q_i of a finite atlas. He adds (page 4): "since the conjecture is
true in the analytic case, we immediately have that A(lambda) = O(1) in such a setting."

*Check of the hypotheses.* The growth exponent is a logarithm of a quotient of suprema over concentric metric discs of wavelength size, as here; q_- may be decreased so that alpha_0 <= 1/8, and then
N(x) - 1 <= beta_x(lambda) if eps_M = k_0. The constants depend on the geometry of M only. In the proof of the left inequality there are two small slips, which do no harm: formula (3.3.4) counts on the circle
around p in G_i only the points of (Z \ Sing) cap G_i, but the circle can leave G_i (take all points of Z in the chart U_i; the sum over i then costs the number of charts); and Lemma 3.2.1 needs an extra constant
factor when the harmonic function has no sign change on the circle. To have everything in one place we give a complete proof of Proposition 3, which uses neither quasiconformal maps nor the paper of Roy-Fortin.
It is taken from the independent reconstruction BLIND.md (Lemma 7 and Proposition 8 there), checked line by line and adapted to the present normalisation.

**Lemma 11.** Let Phi be holomorphic in D_1 and continuous on the closed disc, Phi not identically 0. Suppose that Re Phi has finitely many zeros on T and changes sign at exactly 2p of them. Then for 0 < alpha < beta < 1

    max_{|z| <= beta} |Phi| <= ( 2/(1-beta) + 2p ) (4/alpha)^p (1-beta)^{-2p} max_{|z| <= alpha} |Phi|.

*Proof.* Let e^{i theta_j}, j <= 2p, be the points of sign change and Q(z) = c z^{-p} prod_j (z - e^{i theta_j}), |c| = 1. For z = e^{i theta} we have z - e^{i theta_j} = 2i e^{i(theta + theta_j)/2} sin((theta - theta_j)/2). So for a suitable c
the function Q is real on T and Q Re Phi >= 0 on T. Write Psi = Q Phi = sum_{k >= -p} d_k z^k, R(z) = sum_{k=1}^p d_{-k} z^{-k}, and Psi_1(z) = Psi(z) - R(z) + conj( R(1/conj z) ). Then Psi_1 is holomorphic in D_1, continuous up to T, and
Psi_1(0) = d_0. On T the added terms -R + conj(R) are imaginary, so Re Psi_1 = Q Re Phi >= 0 on T and hence in D_1. The Herglotz (Caratheodory) inequality gives

    |Psi_1(z)| <= |Im d_0| + Re d_0 (1+|z|)/(1-|z|) <= 2 |d_0|/(1-|z|).

Let mu = max_{|z| = alpha} |Psi|. By Cauchy's estimates |d_0| <= mu and |d_{-k}| <= alpha^k mu. So for |z| = beta,

    |Psi(z)| <= |Psi_1(z)| + sum_{k=1}^p |d_{-k}| (beta^{-k} + beta^k) <= mu ( 2/(1-beta) + 2p ).

Finally |Q| <= alpha^{-p} 2^{2p} for |z| = alpha and |Q| >= (1-beta)^{2p} for |z| = beta. Use the maximum principle for Phi. QED.

**Lemma 12.** Let q satisfy (H), let f be a real solution of Delta f + q f = 0 in a neighbourhood of the closed unit disc, f not identically 0, with n < infinity zeros on T. Then for 0 < rho <= 1/4

    log( max_{|z| <= 1/2} |f| / max_{|z| <= rho} |f| ) <= C (1 + n) log(1/rho).

*Proof.* Let f_0, a and psi = f/f_0 be as in 4.2 (they are defined near the closed unit disc). Multiplying the equation f_0 Delta psi + 2 grad f_0 . grad psi = 0 by f_0 we get div(f_0^2 grad psi) = 0. So on a slightly larger disc there is a real function
omega with omega_x = - f_0^2 psi_y, omega_y = f_0^2 psi_x, omega(0) = 0; then d_zbar omega = i f_0^2 d_zbar psi. Put

    f~ = f_0 psi + (i/f_0) omega = f + (i/f_0) omega.

With d_zbar log f_0 = conj(a):   d_zbar f~ = psi d_zbar f_0 + f_0 d_zbar psi + (i/f_0)(i f_0^2 d_zbar psi) - (i omega/f_0^2) d_zbar f_0 = conj(a) ( f_0 psi - (i/f_0) omega ) = conj(a) conj(f~).

Let q_1 = conj(a) conj(f~)/f~ where f~ != 0, q_1 = 0 where f~ = 0. So d_zbar f~ = q_1 f~ and |q_1| <= |a| <= 1/2 on D_1. Let

    Y(z) = (1/pi) int_{D_1} q_1(xi)/(z - xi) dA(xi),        S(z) = Y(z) + conj( Y(1/conj z) )      (|z| < 1).

Y is continuous and |Y| <= 1 on C, Y is holomorphic for |z| > 1 and tends to 0 at infinity. So the second term of S is holomorphic in D_1 and continuous up to T, d_zbar S = q_1 in D_1, |S| <= 2, and S = 2 Re Y is real on T. As in Lemma 7 (b),
Phi := e^{-S} f~ is holomorphic in D_1; it is continuous up to T, and Re Phi = e^{-S} f on T, because S is real there. Phi is not identically 0, since Re f~ = f. So Re Phi has on T the same zeros and sign changes as f, and Lemma 11 applies
with 2p <= n, alpha = rho/2, beta = 1/2:

    max_{|z|<=1/2} |f| <= max_{|z|<=1/2} |f~| <= e^2 max_{|z|<=1/2} |Phi| <= e^2 (4 + 2p)(8/rho)^p 4^p max_{|z|<=rho/2} |Phi| <= e^4 (4 + 2p)(32/rho)^p max_{|z|<=rho/2} |f~|.

For |z| <= rho/2 Lemma 1, applied to zeta -> f(z + rho zeta/2), whose potential (rho/2)^2 q(z + rho zeta/2) satisfies (H), gives |grad f(z)| <= (C/rho) max_{|z| <= rho} |f|, and the same bound holds for grad psi. Since omega(0) = 0,
|omega(z)| <= |z| max_{|z|<=rho/2} f_0^2 |grad psi| <= C max_{|z|<=rho} |f|. So |f~| <= C max_{|z| <= rho} |f| on |z| <= rho/2. Take logarithms. QED.

*Proof of Proposition 3.* Fix a chart a and x with x^ = kappa_a(x) in D_1; C_0 is the constant of (3). Put

    tau = 2 C_0^{1/2} r,       rho = 1/(16 C_0),       f(z) = phi(kappa_a^{-1}(x^ + tau z)),       q(z) = tau^2 E rho_a(x^ + tau z).

As in 3.2, q satisfies (H) and Delta f + q f = 0 near the closed unit disc if eps_M is small (|q| <= 4 C_0^2 eps_M^2 and 10 tau <= 20 C_0^{1/2} eps_M). In the chart C_0^{-1/2} |dx| <= ds_g <= C_0^{1/2} |dx|, so B(x,r) is contained in
kappa_a^{-1}(D(x^, C_0^{1/2} r)) = kappa_a^{-1}(D(x^, tau/2)), and B(x,r/8) contains kappa_a^{-1}(D(x^, C_0^{-1/2} r/8)) = kappa_a^{-1}(D(x^, tau rho)). By Lemma 12, whenever the number on the right is finite,

    N(x) <= C_M ( 1 + #( kappa_a(Z) cap {y : |y - x^| = tau} ) ).                                                                   (25)

For a C^1 curve Z' in the plane, int_{R^2} #(Z' cap {y : |y - x| = tau}) dx = 4 tau H^1(Z') (parametrise x = gamma(l) - tau e^{i alpha}; the Jacobian is tau |<gamma'(l), e^{i alpha}>|, and the integral of |cos| over the circle is 4). The finite
set Sing meets the circle only for x^ in a null set. Integrating (25) over x^ in D_1, and using dA <= C_0 dx,

    int_{kappa_a^{-1}(D_1)} N dA <= C_0 int_{D_1} N(kappa_a^{-1}(x^)) dx^ <= C_M ( 1 + tau H^1(kappa_a(Z) cap D_2) ) <= C_M ( 1 + E^{-1/2} H^1(Z) ).

(H^1(Z) is finite, so the number in (25) is finite for almost all x^.) Sum over the finitely many charts. QED.

### 6.4 End of the proof of Theorem 1

eps_M is chosen so small that 3.2, 3.3, (20), 6.2 and the proof of Proposition 3 work; it depends on M only. By Lemma 10 with L(N) = C N^2, (24) and Proposition 3,

    K_phi <= C_M E int_M N^2 dA <= C_M E (sup_M N) int_M N dA <= C_M E * C_M sqrt(E) * C_M = C'_M E^{3/2},
    S_phi <= C_M E int_M N dA <= C'_M E.

This proves Theorem 1. The Corollary is the first inequality in (a). For the other versions of the total curvature use (1). QED.

**Remark (another proof of S_phi <= C_M E).** The bound for S_phi is also a consequence of Courant's nodal domain theorem, Euler's formula and Weyl's law, on every compact C^infinity surface: M. Hofmann, M. Taeufer, "Graph structure of the nodal set and
bounds on the number of critical points of eigenfunctions on Riemannian manifolds", arXiv:2409.11800 (preprint, read), Theorem 3.4 and Corollaries 3.6, 3.7. In short: chi(M) = (sum of the Euler characteristics of the nodal domains) - S_phi, because
the graph Z has Euler characteristic sum_{p in Sing} (1 - k_p); each nodal domain is a proper open subset of M and has Euler characteristic at most 1, so S_phi <= (number of nodal domains) - chi(M).

---

## 7. Examples and numerics

Everything in this section is evidence only. Nothing here is used in the proof. Scripts and outputs are in scripts/.

**Method.** contour_tv.py finds the zero set by marching squares on a fine grid, refines each crossing point on the grid edges by bisection, computes the unit normal there from the exact derivatives and adds up the angles
between consecutive normals. In the plane this converges to int |k| ds. On the round sphere the normal nu is taken as a vector of R^3; there |d nu| = |k_g| ds, because nu, T, x is an orthonormal frame and <d nu, x> = - <nu, dx> = 0. All runs
were made on two meshes; the values agree within 0.3 percent (one local run: 0.6 percent), and the value on the finer mesh is reported. In this section N is computed with r = E^{-1/2} (that is eps_M = 1, for simplicity), and sup over balls is replaced by a maximum over sample points.

**Checks of the code against exact values.**

- sin nx + d sin ny on R^2/(2 pi Z)^2, d -> 1: the limit is a grid of lines with 2 n^2 right-angle crossings, each contributing pi, so K_phi -> 2 pi n^2 = 6.2832 E. Computed for d = 0.9999: 6.283 E.
- Zonal harmonic P_8: K_phi = 2 pi sum_j |x_j| = 30.99, x_j the zeros of the Legendre polynomial. Computed: 30.99.
- z^80 + 0.45^80 in the half disc: less than pi (80 - 1) = 248.19 (the value for the whole plane). Computed: 248.15.
- Random spherical harmonics (Gaussian measure on the eigenspace of degree l). The Kac-Rice formula and Bochner's identity give the exact mean

      mean of K_phi = sqrt(2) sqrt( (l-1) l (l+1) (l+2) ) = sqrt(2) sqrt( E(E-2) ).

  (On phi = 0 the Hessian is traceless and independent of the gradient, its entries have variance E(E-2)/8 if phi(x) has variance 1, and |k_g| |grad phi| = |Hess phi(T,T)|; so the mean curvature per unit area is sqrt(E(E-2)/8)/pi.)
  Computed means: l = 3: 15.39 +- 0.24 (exact 15.49); l = 6: 59.0 +- 0.8 (exact 57.97); l = 10: 154.0 +- 1.8 (exact 154.14). So K_phi is of order E for typical spherical harmonics.

**Global examples** (K = K_phi; two random samples for each E where two values are given).

| surface, eigenfunction | E | K/E | int N dA | int N^2 dA | max N | K/(E int N^2) |
|---|---|---|---|---|---|---|
| torus (2 pi)^2, random | 5 | 5.07, 4.19 | 66.5, 64.0 | 123, 113 | 3.7, 3.3 | 0.041, 0.037 |
| torus, random | 65 | 4.25, 3.45 | 65.0, 63.5 | 117, 111 | 3.9, 4.2 | 0.036, 0.031 |
| torus, random | 325 | 4.85, 4.51 | 66.3, 65.7 | 122, 120 | 4.5, 4.2 | 0.040, 0.038 |
| torus, random | 1105 | 4.58, 4.57 | 65.9, 65.9 | 120, 120 | 4.3, 4.1 | 0.038, 0.038 |
| torus, sin 20x | 400 | 0 | 56.2 | 89.1 | 2.9 | 0 |
| torus, sin 20x + 0.5 sin 20y | 400 | 3.71 | 64.3 | 113.5 | 3.2 | 0.033 |
| torus, sin 20x + 0.9999 sin 20y | 400 | 6.28 | 71.5 | 143.9 | 5.0 | 0.044 |
| sphere, random, l = 8 | 72 | 1.48, 1.59 | 21.1, 21.2 | 38.8, 39.1 | 3.9, 4.3 | 0.038, 0.041 |
| sphere, random, l = 16 | 272 | 1.32, 1.30 | 20.8, 20.7 | 37.4, 37.1 | 3.7, 3.7 | 0.035, 0.035 |
| sphere, random, l = 32 | 1056 | 1.45, 1.40 | 21.0, 20.8 | 38.4, 37.8 | 4.6, 3.9 | 0.038, 0.037 |
| sphere, zonal, l = 8, 16, 32 | 72, 272, 1056 | 0.43, 0.23, 0.12 | 18.2, 18.0, 18.0 | 29.3, 28.6, 28.6 | 3.2, 3.2, 3.1 | 0.015, 0.008, 0.004 |
| sphere, Re (x+iy)^l, l = 8, 16, 32, 64 | 72, 272, 1056, 4160 | 0 | 25.0, 25.9, 26.6, 27.0 | 59.8, 67.3, 75.1, 80.6 | 14.8, 24.7, 39.4, 47.8 | 0 |
| sphere, Re (x+iy)^l + 0.001 random, l = 8, 16, 32 | 72, 272, 1056 | 0.61, 0.69, 0.79 | 22.4, 21.4, 20.6 | 43.2, 39.2, 36.6 | 4.0, 3.8, 3.8 | 0.014, 0.018, 0.022 |

The eigenfunctions Re (x+iy)^l show why int N^2 is not bounded in general. At distance t from a pole, |phi| is about t^l, so N(x) is about 1 + C/t for 1/l < t < 1 and about l for t < 1/l. Hence int N dA = O(1), int N^2 dA is comparable to log l,
and sup N is comparable to l, that is to sqrt(E). (The sampled max N in the table is lower than the true supremum, because few sample points fall near the poles.) The nodal set consists of l great circles, so K_phi = 0; the inequality of Theorem 1 is far from sharp here. The singular points are the two poles, with k_p = l, and S_phi = 2(l-1).

**Local examples** (q = 0, f = Re P harmonic, N = 1 + log(max_{D_1}|f|/max_{D_{1/4}}|f|), K = total curvature of the zero set in |z| < 1/2).

| family | N | K | K/N^2 | K/N |
|---|---|---|---|---|
| random polynomials sum g_k 2^k z^k, degree 10, 20, 40, 80, 160 | 7.8, 15.0, 29.3, 56.6, 112.0 | 12.0, 25.8, 60.7, 113.9, 253.6 | 0.200, 0.115, 0.071, 0.036, 0.020 | 1.6, 1.7, 2.1, 2.0, 2.3 |
| random polynomials sum g_k 4^k z^k, degree 40, 80, 160 | 53.8, 108.5, 219.4 | 135.7, 290.3, 572.0 | 0.047, 0.025, 0.012 | 2.5, 2.7, 2.6 |
| sum g_k L^k z^k/sqrt(k!), L = 3, 5, 7, 10, 14 | 5.9, 13.0, 24.7, 48.6, 92.9 | 4.1, 18.6, 32.6, 85.1, 199.6 | 0.118, 0.110, 0.053, 0.036, 0.023 | 0.7, 1.4, 1.3, 1.8, 2.1 |
| z^n + 0.45^n, n = 5, 10, 20, 40, 80 | 5.0, 9.0, 17.0, 32.9, 64.9 | 7.5, 21.9, 55.1, 121.4, 248.2 | 0.306, 0.271, 0.191, 0.112, 0.059 | 1.5, 2.4, 3.2, 3.7, 3.8 |
| 1 + exp(Lz), L = 10, 20, 40, 80, 160 | 8.4, 16.0, 31.0, 61.0, 121.0 | 6.0, 10.6, 18.9, 39.2, 81.4 | 0.085, 0.041, 0.020, 0.011, 0.006 | 0.7, 0.7, 0.6, 0.6, 0.7 |
| P(0) = 0, P' with n random zeros in the half disc, n = 10, 20, 40, 80, 120 | 11.9, 20.1, 42.3, 77.5, 124.1 | 26.1, 67.2, 155.2, 325.8, 504.6 | 0.185, 0.167, 0.087, 0.054, 0.033 | 2.2, 3.3, 3.7, 4.2, 4.1 |

So the local inequality K <= C N^2 (Theorem 2 (ii)) holds in all these examples with C = 0.31, and it is not sharp in them: K/N^2 decreases along every family, while K/N stays below 4.3. These families were not optimised, so this is weak evidence about the true exponent.

---

## 8. What this does and does not settle

**Settled (if the proof is correct).** The "more modest" form of the question of Bourgain and Rudnick: for every compact real-analytic Riemannian surface without boundary there is an explicit bound K_phi < K(E), namely K(E) = C_M E^{3/2}, with C_M depending
on the surface only. It improves the bound exp(C_M sqrt(E)) of this repository. The singular points contribute at most C_M E to the polygonal version of the total curvature, and this order is attained: sin nx + sin ny has 2 n^2 double points.

**Not settled.**

- The estimate K_phi << E for all eigenfunctions on all real-analytic surfaces, which is the first form of the question. No counterexample is known to us and none is suggested.
- The inequality K_phi <= C_M E int_M N^2 dA alone cannot give K_phi << E, since int_M N^2 dA is comparable to log l for Re (x+iy)^l on the round sphere. For a family of eigenfunctions with int_M N^2 dA = O(1), for instance with bounded growth
  exponents N, it does give K_phi << E.
- The loss is in two places: the square in Theorem 2 (ii) (see the remark at the end of Section 4), and the estimate int N^2 <= sup N * int N. If int |k| ds <= C N were true in Theorem 2 (ii), Lemma 10 and Proposition 3 would give K_phi <= C_M E at once. We do
  not know whether it is true.
- Metrics that are only C^infinity and surfaces with boundary are not covered. The proof uses real-analyticity in Lemma 1 (extension of f to complex points) and in Theorem 1.2 of Donnelly and Fefferman.
- The constants C_M are not computed. They depend on the analytic norms of the metric in a fixed atlas and on the constants of the two quoted theorems; no uniformity over families of surfaces is claimed.
- No lower bound for K_phi is given (there is none in general: K_phi = 0 for sin nx and for Re (x+iy)^l).

---

## 9. Credit

- The question: J. Bourgain and Z. Rudnick (2011), who proved K_phi << E on the flat torus and noted the same for the sphere.
- The idea of the proof was found by a reader of this hunt (an AI worker): source/hunt-2026-12-20/lit/X2.md, entry P257, and lit/refs/X2/notes/c7.md, entry P257. It contains the plan: scaling, positive solution, similarity principle, zeros of F, counting on rays,
  averaging, and the two global inputs. The present text supplies the complete proofs. Differences from the plan: one full holomorphic extension of f (Lemma 1) replaces the chain of complex discs; the estimate of grad s is done with a logarithm of the distance
  to the zeros (Lemma 9); singular points and the polygonal version are treated; the bound int_M N dA <= C_M is proved here in full.
- Lemmas 11 and 12 and the proof of Proposition 3 follow the independent blind reconstruction (BLIND.md in this folder, AI worker), which starts from the bare statement. Its proof of the local theorem has the same main lines as Section 4
  (division by a positive solution, similarity principle, Crofton counts) with a different treatment of the details.
- External theorems used: H. Donnelly and C. Fefferman, Theorems 1.2 and 4.2 (Invent. Math. 93 (1988), 161-183). As second sources: F. Nazarov, L. Polterovich, M. Sodin, "Sign and area in nodal geometry of Laplace eigenfunctions", Amer. J. Math. 127 (2005),
  879-910, arXiv:math/0402412; G. Roy-Fortin, Anal. PDE 8 (2015), 223-255, arXiv:1408.7101. That the average growth exponent controls the length of the nodal set, and conversely, is due to them (7.1 in the first paper, Theorem 1 in the second).
- Classical tools: the positive solution on discs of wavelength size and the division by it; the similarity principle for d_zbar v = A v + B conj(v) (Carleman, Bers, Vekua); Jensen's formula and Harnack's inequality; the Cauchy-Crofton formula.
- The text was written by an AI worker (Grok Build). It has not been read by a specialist.

## 10. Literature check

The question is whether an explicit bound for K_phi on general real-analytic surfaces was published before. Only sources from before 19 December 2026 count. Result: none found. This is a short check, not a proof of novelty.

- arXiv metadata (all records up to 2022): the only record whose title or abstract contains both "total curvature" and "nodal" is arXiv:1012.3843 itself. arXiv metadata from 1 November to 21 December 2026 (30675 records): no relevant record. The years between
  were covered only by web searches.
- Web searches (22 December 2026) for total curvature, integral curvature, tangent directions and tangencies of nodal lines on real-analytic surfaces: no explicit bound for general surfaces. One AI-generated page on nodal length of smooth surfaces was
  seen; it is unrefereed, not relevant to K_phi, and not used.
- S. Zelditch, "Eigenfunctions of the Laplacian of Riemannian manifolds" (book manuscript, version "Updated: August 15, 2017"; the beginning of Chapter 13 and Sections 13.1, 13.2 read), page 307: among the problems is "other local properties such as the
  integral curvature of components of the nodal set. These problems are analogues of well-studied problems for real algebraic varieties but are difficult to study by PDE methods alone." Section 13.2 computes the curvature of the nodal set as a normal derivative of (1/2) log |grad phi|^2 and says of the resulting integral (Remark 13.2): "It would be interesting to bound the right hand side above
  or below." So no bound was known to him then.
- S. Zelditch, survey arXiv:1808.03342 (TeX file searched): total curvature occurs only in a commented-out line, as a question.
- S. Eswarathasan, I. Wigman, "Direction distribution for nodal components of random band-limited functions on surfaces", arXiv:1910.10784, Section 2.2.1: for the related number of tangencies of the nodal set to a vector field, bounds of order E on a
  general surface are known only for the torus and for spherical harmonics (both by Bezout's theorem), otherwise "this problem is entirely open, at least to our knowledge".
- Pointwise curvature bounds for zero sets of harmonic functions in a disc: S. Steinerberger, arXiv:1307.2069; Jin Sun, arXiv:2304.09022. They concern the curvature at the centre for zero sets with few components and give no bound for the integral in
  terms of the growth.
- Singular points: M. Hofmann, M. Taeufer, arXiv:2409.11800 (preprint). The sum of the vanishing orders at the critical points in the nodal set is O(E) on every compact C^infinity surface (Corollary 3.7). So the bound S_phi <= C_M E in part (b) of Theorem 1 is
  not new.

## 11. Reasons to doubt

1. **The two theorems of Donnelly and Fefferman.** They are quoted, not reproved. Theorem 4.2 is used for discs of radius comparable to E^{-1/2}, with constants independent of E and of the centre; Theorem 1.2 is used for all E >= 1. We checked the statements
   and definitions at the source, not their proofs. Theorem 4.1 of Nazarov, Polterovich and Sodin gives a second source for the first one. If only the first one is used, the result is K_phi <= C_M E * E = C_M E^2, still a polynomial bound.
2. **Lemma 1** (extension of f to complex points in a domain that does not depend on f). Everything about line counts depends on it. The proof by a Goursat problem is short; a mistake in the domain would change only constants.
3. **Lemma 9** (grad s on the nodal set). The coefficient h of the similarity principle is bounded, but it has no limit at the zeros of v; so grad s is not bounded, and (19) has a logarithm of the distance to these zeros. The proof needs the
   integrability of this logarithm along the nodal set, hence Lemma 6 for all small radii. This is the least standard step inside the local proof.
4. **The question looks easy in hindsight.** All tools were available by 2015. It is possible that a specialist has noted such a bound in a place that we did not find.
5. **Numerics test little.** The local examples have q = 0, and the global ones live on two surfaces of constant curvature, where K_phi << E is known anyway (Bourgain and Rudnick). They would detect a wrong formula in the definitions, not a gap in the proof.

## 12. Log and list of files

- 22 December 2026, 06:14 UTC: start; sources read; local proof written and checked; numerics; first complete version 07:25 UTC. After the blind reconstruction (07:25 UTC) the text was arranged in the present sections and the proof of Proposition 3 was replaced
  by the shorter one. All steps were then read once more line by line. Final version: 08:29 UTC.
- CONSTRUCTOR.md: this file. BLIND.md: the independent reconstruction (by another worker, not changed here).
- scripts/contour_tv.py (total curvature of a zero set), torus.py, sphere.py, localtest.py, kacrice.py; outputs torus_out.txt, sphere_out.txt, localtest_out.txt, kacrice_out.txt.
- refs/: arXiv papers 1012.3843, math/0402412, 1408.7101, 1307.2069, 2304.09022, 2409.11800, 1910.10784, 1808.03342 (TeX); DF88/ (Donnelly-Fefferman, scan and OCR text); ZelditchCBMS/ (excerpt of Sections 13.1, 13.2).
