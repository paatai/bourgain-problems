# CHANGES to CONSTRUCTOR.md (random-wave-count, P318)

Version 1 of CONSTRUCTOR.md (12:04 UTC, 22 December 2026, sha256 d3b237e3117492f391d6ff666f580526a748b4aa07957016015b58180c30a87d) is the audited text; it is kept as
audit/CONSTRUCTOR.audited.md. On request of the coordinator the fixes F1 to F6 of the audit were entered into CONSTRUCTOR.md and NOTE.md at 12:57 UTC (Change 2). Changes 1 and 3 are additions; they stand
only here (also the insertions proposed in 1a and 1b were not made in CONSTRUCTOR.md) and are **not** covered by the audit of version 1.

---

## Change 1 (12:17 UTC): a full proof of the base case 4 pi c_LS <= 1/(sqrt2 pi)

**Why.** Section 1 of CONSTRUCTOR.md quotes the bound 0.2251 from the literature. BMM (arXiv:1807.10209) give only a sketch after Proposition 1.15 and refer to
Swerling 1962; Rudnick and Wigman (arXiv:1802.09603) call Swerling's computation "non-rigorous" (Section 1.3) and write that his argument relies "on several
assumptions, some implicit" (Section 3). So the comparison "before: 0.2251" should be proved.

**Status in version 1.** The base case is already proved there, by total curvature: Theorem 1(a) with phi = 0, Lemma 2 and Section 6.2 give
2 pi c_LS <= <|k|> <= p(0) E[ |D^2 f(tau,tau)| | f(0) = 0 ] = (2 pi)^{-1/2} (4 pi)^{-1/2} = 1/(2 sqrt2 pi), that is 4 pi c_LS <= 1/(sqrt2 pi). It is only not
stated as a separate result. The new section below gives a second proof, independent of Theorem 1, by the original method (points with a given tangent).

**No statement, number or proof of version 1 changes.**

**1a. New section, to be inserted after Section 6.2 as Section 6.2a** (it uses only Lemma 1(i),(ii) and Lemma 3):

> **6.2a The base case by points with a given tangent.** Let u be a unit vector, u* a unit vector orthogonal to u, and write f_u, f_{u*}, f_uu for the
> derivatives in these directions.
>
> **Proposition 0** (idea: Swerling 1962; statement for isotropic fields: BMM, Proposition 1.15). Assume (A1), (A2) and let l in R. Let p be the value at (l,0)
> of the density of (f(0), f_u(0)) and put q_u(l) = p E[ |f_{u*}(0) f_uu(0)| | f(0) = l, f_u(0) = 0 ]. Then E N_R <= (1/2) R^2 q_u(l) for all R > 0, hence
>
>     c_LS(l) <= (1/2) q_u(l) .
>
> For the random plane wave and l = 0 one has q_u(0) = 1/(2 sqrt2 pi^2), so c_LS <= sqrt2/(8 pi^2) = 0.01791... and 4 pi c_LS <= 1/(sqrt2 pi) = 0.22507... .
>
> *Proof.* Let F = (f, f_u): R^2 -> R^2, a map of class C^1. Fix R, put Q = (0,R)^2, and take f in the event of probability 1 of Lemma 1.
>
> *Step 1: 2 N_R <= liminf_{v -> (l,0)} #{x in Q: F(x) = v}.* A loop of Z that is contained in [0,R]^2 lies in Q, because at a common point with a side it would be
> tangent to the side. Let gamma be such a loop. Let x^+ and x^- be points of gamma where the function <x,u> has its maximum and its minimum on gamma. The normal nu
> = grad f/|grad f| is along gamma either always the outer normal or always the inner normal. The outer normal is u at x^+ and -u at x^-. So
> f_u = |grad f| <nu,u> is not 0 at x^+ and x^-, and it has opposite signs there. The flow of the C^1 vector field grad f/|grad f|^2, defined near gamma, carries
> gamma in the time t - l into a closed curve gamma_t in {f = t}, for |t - l| small, and gamma_t -> gamma uniformly for t -> l. So there is e > 0 such that for
> |t - l| < e the function f_u takes on gamma_t a value > e and a value < -e. If |w| < e, then f_u takes the value w at least twice on the closed curve gamma_t. So
> the equation F(x) = (t,w) has at least two solutions on gamma_t. Only finitely many loops of Z meet [0,R]^2 (Z is a closed C^2 submanifold), so for (t,w) close to
> (l,0) the curves gamma_t that belong to different loops are disjoint and lie in Q. This proves the claim.
>
> *Step 2: E #{x in Q: F(x) = v} = R^2 q(v) for almost every v,* where q(v) = p_F(v) E[ |det DF(0)| | F(0) = v ] and p_F is the density of F(0). Indeed, by the area formula
> int h(v) #{x in Q: F(x) = v} dv = int_Q h(F(x)) |det DF(x)| dx for every continuous h >= 0 with compact support; take expectations and use stationarity. F(0) is
> nondegenerate: f(0) and grad f(0) are independent, f(0) is not constant, and f_u(0) is not constant by (A2). The conditional law of DF(0) given F(0) = v is Gaussian, its mean is
> affine in v and its covariance does not depend on v. So q is continuous. In the basis (u,u*) one has det DF = f_u f_{uu*} - f_{u*} f_uu, so q(l,0) = q_u(l).
>
> *Step 3.* Choose v_j -> (l,0) outside the null set of Step 2. By Step 1 and Fatou's lemma, 2 E N_R <= liminf_j R^2 q(v_j) = R^2 q_u(l). Divide by R^2, let R -> infinity
> and use Lemma 3.
>
> *The random plane wave, l = 0.* With Section 6.2: Var f = 1, Var f_u = 1/2, Cov(f,f_u) = 0, so p = 1/(2 pi sqrt(1/2)) = 1/(sqrt2 pi). f_{u*}(0) ~ N(0,1/2) is independent of
> (f, f_u, f_uu)(0) (the correlation with f_u is 0 by symmetry, the other two have a different parity of the order), and E|f_{u*}| = 1/sqrt(pi). f_uu(0) is independent of f_u(0), and given
> f(0) = 0 it has the law N(0, 3/8 - 1/4) = N(0,1/8), so E|f_uu| = 1/(2 sqrt(pi)). The product is q_u(0) = (1/(sqrt2 pi)) (1/sqrt(pi)) (1/(2 sqrt(pi))) = 1/(2 sqrt2 pi^2). QED
>
> *Check.* BMM, Proposition 1.15, with lambda^2 = 2, eta^2 = 8, l = 0 gives (2/(8 pi)) (2 pi)^{-1/2} sqrt2 (2 pi)^{-1/2} = sqrt2/(8 pi^2), the same number. The computation in the literature note
> lit/refs/X2/notes/c7.md, entry P318 ("Check at l = 0"), is correct; the proof above adds what is needed for a level that is fixed in advance (no nondegeneracy of the points f = f_u = 0
> is assumed, only the inequality is proved).

**1b. Section 1.** After the sentence that ends with "Beliaev, McAuley, Muirhead (BMM), arXiv:1807.10209, Proposition 1.15." insert: "BMM sketch the argument and refer to Swerling; Rudnick and Wigman
(arXiv:1802.09603, Section 1.3) call Swerling's computation non-rigorous. Complete proofs of this base case are given here twice: Theorem 1(a) with phi = 0, and Proposition 0 in Section 6.2a. Bourgain
(arXiv:1303.2881, introduction) attributes the same number to an unpublished note of Krishnapur (horizontal tangencies) and remarks that the total curvature gives it as well."

**1c. NOTE.md.** The constant printed in arXiv:2208.04208 (0.0225) is misprinted. The constant in arXiv:2005.07179, (1.3), is correct. CONSTRUCTOR.md does not use them. The two lines of the table in NOTE.md that mentioned
them were changed ("misprinted, not used").

---

## Change 2 (12:51 and 12:57 UTC): earlier work by L. Eriksson; fixes F1 to F6 of the audit

**Entered** into CONSTRUCTOR.md (list in Section 14 there) and NOTE.md (Section 6 there); CONSTRUCTOR.md with these fixes is version 1.1.

**What was wrong.** My search (NOTE.md) missed L. Eriksson, "Two-sided bounds for the random plane wave nodal count and a sharp circle criterion", AIRR.SCIENCE, ARR-2026-5EYKERMBNP98WVZJ, version 1,
15 December 2026 (abbreviated ER; working paper, AI-assisted, "no AIRR acceptance or peer review is claimed"). The auditor found it (AUDIT.md, Section 5); I have read the copy in audit/refs/. Theorem 1 there:
0.02628 < lim N/n < 0.18856 for the random plane wave. The upper bound (Section 4, display (7)) adds the derivative along the nodal line of a polynomial in the third derivatives of f to the curvature before
absolute values are taken. This is the idea of Theorem 1(a) of CONSTRUCTOR.md. So the inequality with an exact term phi' for the random plane wave and a rigorous number below 0.2251 are not new; priority for
both is Eriksson's. I did not know the paper before I saw it in the auditor's folder (about 12:40 UTC today). The idea of the exact term was given to me in the task description of the coordinator.

**The optional remarks O1 to O4** of AUDIT.md are correct, too. They are not entered in the text: O1, before "So P^(A) = <1_A>/<1>": "(if <1> = 0 there is nothing to prove)"; O2, in the proof of (4.1): choose for k^
the upper limit of the averages, which is constant on every component; O3, at the Corollary: the same argument with ER's bound gives 0.18856; O4, in Section 1: every bounded nodal domain has exactly one
outer boundary loop and every loop is the outer boundary of exactly one domain, so loops and domains have the same density.

---

## Change 3 (13:03 UTC): Theorem 3b, a bound with a function of the full 3-jet (for the audit of scripts/cert4d.py)

**What it is and what it is not.** The device is that of ER, Section 4, and of Theorem 1(a). Compared with ER only the constant is better (0.1738 instead of 0.18856). It is not a new method and it does not change
the label. No further work on constants is planned.

### 3.1 Statement

Random plane wave, level 0, notation of CONSTRUCTOR.md, Section 6.1: g = |grad f|, a = f_{tau tau}, b = f_{tau nu}, c = f_{tau tau tau}, d = f_{tau tau nu}, e = f_{tau tau tau tau}, and in addition
h = f_{tau tau tau nu}. Put

    Q = 3 (g + 2d)^2 + 3 d^2 + 36 a^2 + 4 b^2 + 48 c^2 ,          phi_2 = 2 ( 5 (a b + c d) - c sqrt(Q) ) / Q .

> **Theorem 3b.** phi_2 is admissible, and   4 pi c_LS <= 2 <|k + phi_2'|> <= 0.1737947 ,   c_LS <= 0.01383015 .

By Section 8 of CONSTRUCTOR.md the same number bounds lim N/n for random spherical harmonics and for the toral eigenfunctions of arXiv:1303.2881. (The number 0.1743024 of an earlier, coarser run with the same function
and the same program is enough for "below 0.18856"; see 3.6.)

### 3.2 Admissibility and reduction to one point

Along a level line, with k = -a/g, tau' = k nu, nu' = -k tau and Delta f = -f (so f_{nu nu} = -f - a and, on the line, f_{tau nu nu} = -f_tau - c = -c):

    g' = b,   a' = c + 2kb,   b' = d - 2ka - kf,   c' = e + 3kd,   d' = h - 3kc ;          f = 0 on Z.

The form 3(g+2d)^2 + 3d^2 is positive definite in (g,d), so Q >= c_0 (g^2+a^2+b^2+c^2+d^2) with c_0 > 0. Hence phi_2 is a real-analytic function of the jet where grad f != 0, it is admissible, homogeneous of degree 0, and its gradient is
at most C/|(g,a,b,c,d)|. With the formulas for the derivatives,

    g |k + phi_2'| <= C ( |f| + g + |a| + |b| + |c| + |d| + |e| + |h| ) .

So W = |k + phi_2'|, as a function of the 4-jet, satisfies the assumptions of Lemma 2 with m = 4: it is continuous where grad f != 0, and G is finite, and continuous by dominated convergence, because the conditional law of
the 4-jet given f(0) = t is Gaussian with a mean that is affine in t and a covariance that does not depend on t. Theorem 1(a) and Lemma 2 give, as in (6.4), (6.5),

    4 pi c_LS <= 2 <|k + phi_2'|> <= 2 (2 pi)^{-1/2} E[ g |k + phi_2'|  | f(0) = 0 ] .                                                     (S.0)

**Angular variables.** Put

    X2 = 2a,   Y2 = 2b,   X3 = 4c,   Y3 = 4d + g,   X4 = 8(e + a),   Y4 = 8h + 4b .

On Z the formulas above become

    g' = Y2/2,   X2' = X3/2 - X2 Y2/g,   Y2' = (Y3 - g)/2 + X2^2/g,
    X3' = (X4 - X2)/2 - (3/2) X2 Y3/g,   Y3' = (Y4 - Y2)/2 + (3/2) X2 X3/g .                                                        (S.1)

*Law.* Given f(0) = 0, in the frame (tau,nu):  g has the density 2 g e^{-g^2}, and X2, Y2, X3, Y3, X4, Y4 are independent N(0,1/2) variables, independent of g.                       (S.2)
Proof: the map that sends the derivative of f at 0 with p indices 1 and q indices 2 to i^{p+q} cos^p t sin^q t is an isometry into L^2(dt/2pi). By it f, f_1, f_2 go to 1, i cos t, i sin t, and

    2f_11 -> -1 - cos 2t,    2f_12 -> -sin 2t,    4f_111 -> -3i cos t - i cos 3t,    4f_112 + f_2 -> -i sin 3t,    8(f_1111 + f_11) -> -1 + cos 4t,    8f_1112 + 4f_12 -> sin 4t .

After subtraction of the parts in 1 and i cos t (that is, given f = f_1 = 0) these are orthogonal, of square norm 1/2, and orthogonal to i sin t. By isotropy the frame (e_1,e_2) at a point with f = f_1 = 0, f_2 = g > 0 can be replaced
by (tau,nu), as in Section 6.2.

**k + phi'.** Let J = (g,X2,Y2,X3,Y3) and let phi = phi(J) be homogeneous of degree 0 and C^1 for g > 0. By (S.1) and k = -X2/(2g)

    k + phi' = ( M + P X4 + R Y4 )/(2g),     P = g dphi/dX3,   R = g dphi/dY3,   M = -X2 + D_v phi,                                     (S.3)
    v = ( g Y2,  g X3 - 2 X2 Y2,  g(Y3 - g) + 2 X2^2,  -X2 (g + 3 Y3),  3 X2 X3 - g Y2 ) ,

D_v = derivative in the direction v. M is homogeneous of degree 1 in J, P and R are of degree 0. By (S.0)

    4 pi c_LS <= (2 pi)^{-1/2} E | M + P X4 + R Y4 | .                                                                             (S.4)

(For phi = 0 the right side is (2 pi)^{-1/2} pi^{-1/2} = 1/(sqrt2 pi).)

**Radial integration.** For real m and t >= 0 let

    N(m,t) = int_{-pi/2}^{pi/2} cos^5 w |m cos w + t sin w| dw = 2|m| I(x) + (t/3) cos^6 x,    x = arctan(|m|/t),
    I(x) = int_0^x cos^6 = 5x/16 + 15 sin 2x/64 + 3 sin 4x/64 + sin 6x/192 .

Given J, P X4 + R Y4 has the law of T X, T = (P^2+R^2)^{1/2}, X ~ N(0,1/2). Write J = r cos w * omega, X = r sin w with omega in the half sphere S = {|omega| = 1, omega_g > 0} of R^5. The density of (J,X) is
2g pi^{-5/2} e^{-r^2}, the volume element r^5 cos^4 w dr dw d omega, and int_0^infinity r^7 e^{-r^2} dr = 3. So E|M + P X4 + R Y4| = 6 pi^{-5/2} int_S omega_g N(M,T) d omega, M and T taken at omega. With

    g = cos th,  (X2,Y2) = sin th cos ch (cos p1, sin p1),  (X3,Y3) = sin th sin ch (cos p2, sin p2),  d omega = sin^3 th sin ch cos ch d th d ch d p1 d p2 ,

w = cos th sin^3 th sin ch cos ch, and with the two symmetries below,

    4 pi c_LS <= (24/(sqrt2 pi^3)) int_{th, ch, p1 in [0,pi/2], p2 in [0,2 pi]} N( wM, w (P^2+R^2)^{1/2} ) .                                 (S.5)

Symmetries of phi_2: it is even under (X2,Y2) -> -(X2,Y2) and odd under (Y2,X3) -> -(Y2,X3). In the first case M changes its sign and P, R do not change; in the second case M and P do not change and R changes its sign (insert in (S.3)). So
N(M,T) is invariant under both, which reduces p1 to [0,pi/2] with the factor 4. (Test: phi = 0 gives (24/(sqrt2 pi^3)) (5 pi/16) (2 pi/15) = 1/(sqrt2 pi).)

### 3.3 The formulas for phi_2

In the angular variables, with q = 16 Q and s = sqrt(q),

    q = 12 (g+Y3)^2 + 3 (g-Y3)^2 + 144 X2^2 + 16 Y2^2 + 48 X3^2  >= 6 |J|^2 ,     B = 40 X2 Y2 + 10 X3 (Y3 - g),     phi_2 = (B - 2 X3 s)/q .            (S.6)

For every derivation D, with F = B/q - X3/s:      D phi_2 = ( DB - 2 s DX3 - F Dq )/q .                                                              (S.7)

Therefore, with v from (S.3),

    M = -X2 + ( D_vB - 2 s v_{X3} - F D_vq )/q,      P = g ( 10 (Y3 - g) - 2 s - 96 F X3 )/q,      R = g ( 10 X3 - F (18 g + 30 Y3) )/q,                          (S.8)
    D_vB = 40 (v_{X2} Y2 + X2 v_{Y2}) + 10 (v_{X3} (Y3 - g) + X3 (v_{Y3} - v_g)),
    D_vq = 24 (g+Y3)(v_g + v_{Y3}) + 6 (g-Y3)(v_g - v_{Y3}) + 288 X2 v_{X2} + 32 Y2 v_{Y2} + 96 X3 v_{X3} .

On the unit sphere q >= 6, so the vector function V = (wM, wP, wR) of the four angles is C^infinity on the closed domain of (S.5), and V = 0 for th or ch in {0, pi/2}.

### 3.4 Two lemmas

**Lemma 9.** n(m,p,r) = N(m, (p^2+r^2)^{1/2}) is a norm on R^3, and it is nondecreasing in |m|, |p| and |r|.

*Proof.* Let rho have a density proportional to rho^5 e^{-rho^2} on (0,infinity) and let X, X~ be independent N(0,1/2) variables, independent of rho. Polar coordinates in the plane of (rho,X) show that E|m rho + pX + rX~| is a constant times n(m,p,r).
So n is a norm. It is even in each variable; an even convex function of one variable is nondecreasing on [0,infinity). QED

**Lemma 10.** Let K be a closed box in R^4, divided into cells by a product grid with step h_i in the variable i, and let V: K -> R^3 be C^2. Let K also be divided into closed boxes b that are unions of cells. Then

    int_K n(V) <= (trapezoidal sum of n(V)) + sum_i (h_i^2/12) sum_b |b| sup_b n(d_i^2 V) .                                                       (S.9)

*Proof.* Let I_i be linear interpolation in the variable i between neighbouring grid points. V - I_1 I_2 I_3 I_4 V = sum_i I_1 ... I_{i-1} (1 - I_i) V. By Peano's formula (1 - I_i)V(x) = -int H(y) d_i^2 V(y) dy over the segment of the cell in the
direction i, H >= 0, int H = (1/2) z (h_i - z), z = distance of x to the lower end. Since n is a norm and I_1, ..., I_{i-1} form averages over points of the same closed cell with the same coordinate i,
n(I_1 ... I_{i-1} (1 - I_i) V)(x) <= (1/2) z (h_i - z) sup_cell n(d_i^2 V). The mean of (1/2) z (h_i - z) over a cell is h_i^2/12. Finally n(I_1 I_2 I_3 I_4 V) <= I_1 I_2 I_3 I_4 n(V), and the integral of the right side is the trapezoidal sum. QED

### 3.5 The program scripts/cert4d.py (about 100 lines)

It computes an upper bound of the right side of (S.9) for (S.5). There is no unproved quadrature error. Usage: `python3 cert4d.py n1 n2 n3 n4 b1 b2 b3 b4 [kappa]`; n_i = number of grid steps in th, ch, p1, p2; b_i = number of boxes, b_i divides
n_i; the function is kappa*phi_2 (kappa = 1 by default; kappa = 0 is a test with the known value 1/(sqrt2 pi)).

| In the program | Meaning |
|---|---|
| class `I` | intervals [lo,hi] of doubles; after every operation the ends are moved outwards by one unit (np.nextafter), which covers the rounding error of IEEE arithmetic |
| class `D` | value, first and second derivative with respect to one angle, with coefficients in `I`; `None` stands for 0 |
| `W` | the vector V = (wM, wP, wR) from (S.3), (S.6), (S.8); names: vg, vx2, vy2, vx3, vy3 = v; Q = q; S = s; dB = D_vB; dQ = D_vq |
| `N4`, `TAB`, `norm` | N(u,1-u) for u = j/4096, computed with Arb and rounded up. u -> N(u,1-u) is convex, so linear interpolation in the table is an upper bound; N(m,t) = (m+t) N(u,1-u), u = m/(m+t). The factor 1 + 1e-12 covers the rounding in the interpolation. By Lemma 9 upper bounds of \|m\|, \|p\|, \|r\| may be inserted |
| `trig` | cos and sin at the grid points, or on the boxes, from Arb with outward rounding |
| first double loop | trapezoidal sum. The terms with th or ch in {0, pi/2} vanish; p1 has the weights 1/2 at both ends; p2 is periodic |
| second part | for k = 1, ..., 4 the enclosure of d_k^2 V on every box, then n of the upper bounds of the absolute values of its components |
| last lines | constant 24/(sqrt2 pi^3), volume 4 (pi/2)^4, factors h_k^2/12. The factor 1 + 1e-9 covers the rounding errors of the sums of nonnegative numbers (relative error at most about 1e-11, since the sums are nested: at most 25000 terms inside, at most 17000 outside) |

### 3.6 Output (scripts/cert4d.out)

| Run | n, boxes | trapezoidal part | second derivatives (th, ch, p1, p2) | Result |
|---|---|---|---|---|
| test, kappa = 0 | 48 48 32 8, 24 24 16 8 | 0.224873 | 0.000329, 0.000208, 0.000063, 0 | 0.2254740 (exact value 0.2250791) |
| phi_2 | 96 96 64 192, 48 48 32 96 | 0.173469 | 0.000221, 0.000190, 0.000290, 0.000133 | N/n <= 0.1743024, c_LS <= 0.01387055 (about 5 minutes) |
| phi_2 | 128 128 96 256, 64 64 48 128 | 0.173482 | 0.000090, 0.000077, 0.000090, 0.000055 | **N/n <= 0.1737947, c_LS <= 0.01383015** (about 16 minutes) |

The third run had been started before the decision to stop the work on constants. The sha256 of the program is fe1a1ac715c3aff2ce757f5faea3a3834805bb030f9b50dc9af5c51025465f94.

### 3.7 Checks that are not part of the proof

- scripts/check_mean2.py evaluates the right side of (S.0) in the original variables, with the exact Gaussian law and with phi_2' by the chain rule (complex step), without (S.1) to (S.8): 0.173495 +- 0.000002 (standard error over 16 randomisations); phi = 0 gives 0.225079. So the
  certificate is about 0.2 % above the value.
- scripts/check_formulas2.py works with explicit sums of 60 or 300 plane waves, not with the Gaussian law: k + phi_2' from (S.3), (S.8) agrees with finite differences along a traced nodal line up to 4.4e-7; on 8 traced loops int (k + phi_2') ds = +-2 pi within
  the accuracy of the tracing (0.0003 x 2 pi); the length average of |k + phi_2'| gives 0.1736.
- scripts/check_change3.py tests the displayed formulas (S.1) to (S.8), the closed form of N and the two symmetries as they are printed here, typed in from this text: all agree up to rounding errors, and a quasi-Monte Carlo value of the
  integral (S.5) is 0.173497.
- The coefficients of phi_2 were found by a numerical search and rounded to integers. No optimality is claimed.

### 3.8 Reasons to doubt

- The certificate depends on IEEE double arithmetic, on numpy (nextafter, sqrt, interp, sum) and on Arb (cos, sin, atan2, pi).
- (S.1), (S.2), (S.8) were derived by hand and checked by the programs of 3.7, all written by me. Lemmas 9 and 10 were not checked by anybody else.
