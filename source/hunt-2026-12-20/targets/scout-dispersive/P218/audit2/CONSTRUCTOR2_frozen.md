# P218, second note: quantitative non-resonance for the eigenvalues of the Anderson model (a Wegner estimate for m-tuples; Diophantine bounds that are polynomial in the localization centres)

scout-dispersive, 22 December 2026. AI-generated, not yet audited. Independent of the first note (CONSTRUCTOR.md) except where this is said. Self-contained up to textbook theorems and the localization theorems quoted in Section 0.

## 0. Question and results

Bourgain and Wang (J. Eur. Math. Soc. 10 (2008) 1-45, arXiv:0805.4632, Section 1) on H = eps Delta + V with random V: "no Diophantine property of the eigenvalues seems to be known at present", and "In order to construct almost-periodic solutions, we will need more
informations on the spectrum of the linear operator H". Fishman, Krivolapov and Soffer (Nonlinearity 25 (2012) R53, Section 5.1, open problem (iv)): for f = c_1E_1+...+c_lE_l, E_i eigenvalues of the Anderson Hamiltonian, c_i integers, "In this theory it is difficult to control
denominators of the form f [...] one would like to prove that <1/|f|^s> < infinity for 0 < s < 1". Aizenman and Warzel (J. Phys. A 42 (2009) 045201, Section 2) ask for bounds on "the probabilities of multi-level resonances". CONSTRUCTOR.md gives the qualitative answer (almost surely no
m-tuple of distinct eigenvalues lies in a given null set). This note gives quantitative bounds, with power laws.

SETTING. d >= 1, eps real, eps != 0, (Delta u)(x) = sum_{|y-x|_1=1} u(y). V = (V_x), x in Z^d, are independent real random variables (the laws may differ); V_x has a density rho_x with 0 <= rho_x <= rho and support in [-W,W], W >= 1. H = eps Delta + V on l^2(Z^d). For a non-empty set Lam in Z^d
let H_Lam be the restriction of H to l^2(Lam) (matrix elements with both sites in Lam). W_1 = W+2d|eps|, so ||H_Lam|| <= W_1. |x| is the sup norm on Z^d, |k| the sup norm on R^m, |B| the Lebesgue measure. C, c > 0 are constants that depend only on m, d, eps, W, rho (and mu, C_L below), and may change from
line to line. Exponents called beta, beta_i, s, tau_* depend only on m and d. Eigenfunctions are normalized in l^2. For the sake of brevity P means outer probability; every bound is proved by inclusion in a measurable set.
A set Lam is called L_0-regular if every point of Lam lies in a cube of side L_0 (a translate of {1,...,L_0}^d) that is contained in Lam. (All cubes of side N >= L_0, and Z^d.)

THEOREM A (finite volume; every d, every eps != 0, no localization is assumed). For every m >= 1 there are L_0, beta >= 1 and s in (0,1), depending only on m and d, and C such that for every finite L_0-regular set Lam:
 (i) for every u in (0,1] there is an event G_u, P(G_u) <= C|Lam|^beta u, such that for all Borel sets B in R^m
        P( { (E_1,...,E_m) in B for some m-tuple of distinct eigenvalues of H_Lam } \ G_u ) <= C |Lam|^beta u^{-beta} |B|;
 (ii) P( (E_1,...,E_m) in B for some m-tuple of distinct eigenvalues of H_Lam ) <= C |Lam|^beta |B|^s for all Borel sets B in R^m;
 (iii) for c in R^m with |c| >= 1, c_0 in R and eta > 0:  P( |c_1E_1+...+c_mE_m - c_0| <= eta for some m-tuple of distinct eigenvalues of H_Lam ) <= C |Lam|^beta eta^s;
 (iv) for tau > m-1 and gamma in (0,1]:  P( |k_1E_1+...+k_mE_m| < gamma |k|^{-tau} for some k in Z^m \ {0} and some m-tuple of distinct eigenvalues of H_Lam ) <= C(tau) |Lam|^beta gamma^s.
Every order of the eigenvalues in the tuples is allowed. In (ii) B may be any thin set, for example {|f(E)| <= eta} for a non-constant polynomial f. (For products B = I_1 x ... x I_m the bound is weaker than the usual Wegner estimate; the content is in sets like (iii).)

In infinite volume the eigenvalues are dense in intervals, and lower bounds must depend on where the eigenfunctions live. We need localization, in the following standard form:
 (L) almost surely H has pure point spectrum with simple eigenvalues E_n and real normalized eigenfunctions psi_n, and Q(x,y) = sum_n |psi_n(x)||psi_n(y)| satisfies E Q(x,y) <= C_L e^{-mu|x-y|} for all x, y in Z^d, with some mu > 0.
(L) is known for independent, identically distributed V_x with bounded density of compact support in these cases: d = 1 and every eps != 0 (Kunz-Souillard); d >= 2 and |eps| <= eps_0(d,rho_0) (Aizenman-Molchanov, Aizenman). See Section 7 for the places. (Q(x,y) is the total variation of the spectral measure
mu_{x,y}, because the spectrum is simple and pure point.)

THEOREM B (infinite volume). Assume (L). For every m >= 1 there are beta >= 1, s in (0,1), tau_* > 0, depending only on m and d, and C such that:
 (i) for all x_1,...,x_m in Z^d, h in (0,1] and all Borel sets B in R^m
        P( there are distinct eigenvalues E_1,...,E_m of H with (E_1,...,E_m) in B and normalized eigenfunctions with |psi_j(x_j)|^2 >= h, 1 <= j <= m ) <= C h^{-beta} |B|^s;
 (ii) let 0 < s' < s, c in R^m, |c| >= 1, c_0 in R. With the supremum over all m-tuples of distinct eigenvalues such that |psi_j(x_j)|^2 >= h for all j (sup of the empty set = 0),
        E sup |c_1E_1+...+c_mE_m - c_0|^{-s'} <= C(s') h^{-beta};
      and for q > m+beta:  E sum* prod_j |psi_j(x_j)|^{2q} |c_1E_1+...+c_mE_m-c_0|^{-s'} <= C(s',q), the sum over all m-tuples of distinct eigenvalues of H. All bounds are uniform in x_1,...,x_m, c and c_0;
 (iii) almost surely, for every m >= 1 and every tau > m-1 there is gamma > 0 (depending on V, m, tau) such that
        |k_1E_1+...+k_mE_m| >= gamma |k|^{-tau} (1+max_j|x_j|)^{-tau_*}      for ALL k in Z^m \ {0} and ALL m-tuples of distinct eigenvalues of H,
      where x_j is any centre of psi_j. Here x is called a centre of an eigenfunction psi if |psi(x)|^2 >= c_d (1+|x|)^{-d-1}, c_d = 1/sum_x (1+|x|)^{-d-1}. Every normalized eigenfunction has a centre (otherwise sum |psi|^2 < 1);
 (iv) (Melnikov conditions for all finite sets of tangential frequencies at once) almost surely, for every b >= 1 and tau > b-1 there is gamma > 0 such that for all distinct eigenvalues E_1,...,E_b,E_n,E_{n'} with centres x_1,...,x_b,x_n,x_{n'} and all (k,s_1,s_2) in Z^b x {-1,0,1}^2, not all zero,
        |k_1E_1+...+k_bE_b + s_1E_n + s_2E_{n'}| >= gamma (1+|k|)^{-tau} (1+max(|x_1|,...,|x_b|,|x_n|,|x_{n'}|))^{-tau_*(b+2)}.
(The range tau > m-1 in (iii) cannot be extended to tau = m-1 if m >= 2: Theorem of Khinchin-Groshev and CONSTRUCTOR.md, Theorem 1(c).)

(ii) is the bound (66) that Fishman, Krivolapov and Soffer ask for, with small exponents s' instead of all s' < 1, in the localized regime, for eigenvalues that are assigned to given sites. (iii) is a Diophantine property of the whole point spectrum with polynomial loss in the localization centres.

REMARK (what is easy). Let the rho_x have bounded variation, Lam finite, and let sum c_j != 0. Then (iii) of Theorem A holds with s = 1: for the ordered eigenvalues lam_i(V) and f = sum_j c_j lam_{i_j}, sum_x d f/dV_x = sum c_j because lam_i(V+t) = lam_i(V)+t; integration by parts gives
|sum c_j| E phi'(f) <= ||phi||_infty sum_x Var(rho_x), hence P(|f-c_0| <= eta) <= 2 eta |Lam| max Var(rho_x)/|sum c_j|; then take the union over the at most |Lam|^m choices of i_1,...,i_m. The combinations with sum c_j = 0, for example E_1+E_2-E_3-E_4, are invariant under this shift. They are exactly the denominators in the gauge-invariant non-linear Schroedinger equation, and
for them one has to know that the profiles |psi_j|^2 are quantitatively different. This is the content of Sections 2 to 4.

Plan. If the determinant D = det(|psi_j(y_k)|^2) of m eigenfunctions at m sites is not small, then (E_1,...,E_m) as a function of (V_{y_1},...,V_{y_m}) is a local diffeomorphism with Jacobian D, and the probability that (E_1,...,E_m) lies in B is at most C|B|/|D| (Section 1; Aizenman-Warzel in finite volume). So we need sites
near x_1,...,x_m where D is bounded below by a power of the parameters, with high probability. Section 2: an eigenfunction is not small at the neighbours of a site where it is large. Section 3: a linear combination of m squares cannot be small on a cube of fixed size; the probability is smaller than any power, because the potential in the cube has L_0^d
degrees of freedom and the solutions have only O(L_0^{d-1}) parameters. Section 4 combines these.

## 1. Joint spectral averaging

For sites y_1,...,y_m in Lam let mu_y be the spectral measure of H_Lam for the vector delta_y, and
  D_{y_1...y_m} = sum_{pi in S_m} sgn(pi) mu_{y_pi(1)}(dE_1) x ... x mu_{y_pi(m)}(dE_m),
a finite signed measure on R^m with total variation measure |D_{y_1...y_m}|, of mass <= m!. If E_1,...,E_m are distinct simple eigenvalues with normalized eigenfunctions psi_j, then mu_y({E_j}) = |psi_j(y)|^2, so
  (1.1)   D_{y_1...y_m}( {(E_1,...,E_m)} ) = det( |psi_j(y_k)|^2 )_{j,k=1..m}.

LEMMA 1. Let Lam be finite or Lam = Z^d, and let y_1,...,y_m in Lam be distinct. For every Borel function G : R^m -> [0,infinity]
  (1.2)   E int G d|D_{y_1...y_m}| <= m^m rho^m int_{R^m} G(E) dE.
In particular (m = 1): if y is a site and S in R is a Borel set that depends measurably on (V_x), x != y, then E mu_y(S) <= rho E|S|.

Proof for finite Lam. Put n = |Lam|, y = (y_1,...,y_m), t = (V_{y_1},...,V_{y_m}), and fix V_x for x in Lam not in y. The discriminant of the characteristic polynomial of H_Lam is a polynomial in V, not identically zero (take V = sV_0 with different entries, s -> infinity). So for almost every choice of the fixed values it is a non-zero polynomial
in t; we assume this. Let T be the open set of t in R^m where the n eigenvalues lam_1(t) < ... < lam_n(t) are simple; R^m \ T is a null set. On T the lam_i are real-analytic, and d lam_i/dt_k = |psi_i(y_k)|^2. For an ordered m-tuple I = (i_1,...,i_m) of different indices let F_I = (lam_{i_1},...,lam_{i_m}) : T -> R^m; its Jacobian is
J_I(t) = det(|psi_{i_j}(y_k)|^2). For t in T, |D_y| is the sum over I of |J_I(t)| times the unit mass at F_I(t) (tuples with two equal eigenvalues do not contribute, because two rows of the determinant are equal). By the area formula and Sard's theorem
  int_T sum_I G(F_I(t))|J_I(t)| dt = int_{R^m} G(E)N(E)dE,   N(E) = sum_I #{t in T : F_I(t) = E, J_I(t) != 0}   (for almost every E).
Let E have pairwise different coordinates. For each t at most one I contributes to N(E). So N(E) is the number of t in T such that E_1,...,E_m are eigenvalues of H_t, E_j = lam_{i_j}(t), and J_I(t) != 0. Let p_j(t) = det(H_t-E_j). This is a polynomial in t of degree <= m, because each t_k occurs in one row only. At the points t that are
counted p_j(t) = 0, and near such a point p_j = prod_i(lam_i-E_j), so dp_j/dt_k = g_j |psi_{i_j}(y_k)|^2 with g_j = prod_{i != i_j}(lam_i(t)-E_j) != 0. Hence the Jacobian determinant of (p_1,...,p_m) at t is g_1...g_m J_I(t) != 0. So t is a non-degenerate common zero of m polynomials of degree <= m in m variables, and by Bezout's theorem there are at most
m^m of them: N(E) <= m^m. Since the density of t is at most rho^m, the conditional expectation of int G d|D_y| is at most m^m rho^m int G. Integrate over the other V_x.
Proof for Lam = Z^d. Let Lam_N = {|x| <= N} and H_N = H_{Lam_N} + 0 on l^2(Lam_N) + l^2(Z^d \ Lam_N). H_N -> H strongly and ||H_N|| <= W_1. So the spectral measures mu^N_y converge weakly to mu_y, and the signed measures D^N_y converge weakly to D_y. For an open set O, |D_y|(O) = sup{int f dD_y : f in C_c(O), |f| <= 1} <= liminf_N |D^N_y|(O). By
Fatou's lemma and the finite volume case nu(O) := E|D_y|(O) <= m^m rho^m|O|. (Measurability: V -> D_y is continuous from [-W,W]^{Z^d} with the product topology to the weak topology, again by strong convergence, so V -> |D_y|(O) is lower semicontinuous, and V -> |D_y|(B) is measurable for Borel sets B by the monotone class theorem.) nu is a finite Borel measure on
R^m, so it is outer regular, and nu(B) <= m^m rho^m|B| for all Borel sets B. This gives (1.2). The last statement follows by conditioning on (V_x), x != y: the proof for m = 1 used only the randomness of V_y. (In infinite volume it is the well-known identity int mu_y^{(V_y = v)}(S) dv = |S|, which can also be proved by the same limit.) QED

(In finite volume (1.2) is Lemma 3.2 with (3.12) of Aizenman-Warzel, with m! instead of m^m. For Lam = Z^d we did not find it in the literature.)

## 2. An eigenfunction is not small next to a site where it is large

LEMMA 2. Let a = min(4^{-d}, 1/(8d+4)). Let Lam be any non-empty subset of Z^d, x, y in Lam, |x-y|_1 = 1, and 0 < theta <= h <= 1. Then
  P( H_Lam has a normalized eigenfunction psi with |psi(y)|^2 >= h and |psi(x)|^2 <= theta ) <= C h^{-1} (theta/h)^a.

Proof. Put theta_1 = (theta/h)^{1/2}/(2W_1). We may assume that theta_1 is smaller than a constant that depends only on d, eps, W, because otherwise the claim is trivial. In particular theta_1 <= 1.
Step 1. Let K_0 = 3W_1 and let A be the operator H_Lam with V_y replaced by K_0. A does not depend on V_y. Let g(z) = <delta_x,(A-z)^{-1}delta_y>, Im z > 0. Let N_1 be the set of all real E that are eigenvalues of A or for which the limit g(E+i0) does not exist in C. N_1 is a null set (Fatou's theorem on boundary values, and an operator in a separable
space has at most countably many eigenvalues), and N_1 depends only on V off y. By Lemma 1 (m = 1), almost surely mu_y(N_1) = 0, so no eigenfunction psi with psi(y) != 0 has its eigenvalue in N_1. Let H_Lam psi = E psi, |psi(y)|^2 >= h, E not in N_1. Then (A-E)psi = (K_0-V_y)psi(y)delta_y. Apply (A-E-i eta)^{-1}: the left side becomes
psi + i eta (A-E-i eta)^{-1}psi, and this converges to psi for eta -> 0+, because E is not an eigenvalue of A. So psi(x) = (K_0-V_y)psi(y)g(E+i0). As K_0-V_y >= 2W_1, |psi(x)|^2 <= theta implies |g(E+i0)| <= theta_1. Hence E belongs to S = {E in [-W_1,W_1] \ N_1 : |g(E+i0)| <= theta_1}, and mu_y(S) >= |psi(y)|^2 >= h. S depends only on V off y.
By Chebyshev's inequality and Lemma 1 the probability in question is at most P(mu_y(S) >= h) <= h^{-1} rho E|S|.
Step 2 (Schur complement). Let w_1,...,w_p be the neighbours of x in Lam different from y, 0 <= p <= 2d-1, and U = {x,y,w_1,...,w_p}. Two neighbours of x are never adjacent. Let B' be A restricted to l^2(Lam \ U). For Im z > 0 the U x U block of (A-z)^{-1} is M(z)^{-1}, where M(z) = A_{UU} - z - eps^2 Gam(z) and
Gam_{vv'}(z) = <f_v,(B'-z)^{-1}f_{v'}>, f_v = sum of delta_u over the neighbours u of v in Lam \ U. All neighbours of x in Lam are in U, so f_x = 0 and Gam_{xv} = Gam_{vx} = 0. Gam does not depend on V_v, v in U. By Cramer's rule
  (2.1)   g(z) det M(z) = +- det M'(z),   where M' is M without the row of y and without the column of x.
M' has the rows x, w_1,...,w_p and the columns y, w_1,...,w_p. The row x is (eps,...,eps). The entry in row w_i and column w_j is (V_{w_i}-z)delta_{ij} - eps^2 Gam_{w_iw_j}, and in row w_i and column y it is -eps^2 Gam_{w_iy}. So det M' is a polynomial in V_{w_1},...,V_{w_p}, of degree at most 1 in each variable, the coefficient of V_{w_1}...V_{w_p} is eps, and
all coefficients are functions of z and Gam(z).
Step 3 (size of Gam). For lam >= 1 let Ex_lam be the set of E in [-W_1,W_1] for which some boundary value Gam_{vv'}(E+i0) does not exist or has modulus > lam. Then |Ex_lam| <= C/lam. Proof: B' is a real symmetric operator and f_v is real, so by polarization Gam_{vv'} = (F_+-F_-)/4, where F_+ and F_- are of the form F(z) = int dnu(r)/(r-z) with positive measures nu of mass
||f_v +- f_{v'}||^2 <= 8d. For such F, |{E : |F(E+i0)| > lam}| <= 4nu(R)/lam: let w -> h(w) be the bounded harmonic function on the upper half plane with boundary values 1 on {|r| > lam} and 0 on (-lam,lam), that is h(w) = 1-(1/pi)arg((w-lam)/(w+lam)). For |w| >= lam the segment [-lam,lam] is seen from w under an angle <= pi/2, so h(w) >= 1/2 there. Near w = 0,
h(w) = (2/(pi lam))Im w + O(|w|^2). F maps the upper half plane into itself (if nu != 0), so h(F(z)) is a harmonic function with values in [0,1], and it is the Poisson integral of its boundary values. Since F(iY) = i nu(R)/Y + o(1/Y),
  (1/pi) int Y/(E^2+Y^2) (1/2) 1{|F(E+i0)| > lam} dE <= h(F(iY)) = (2 nu(R))/(pi lam Y) + o(1/Y);  multiply by pi Y and let Y -> infinity.
Step 4. Let E in [-W_1,W_1] \ Ex_lam, lam >= 1. All entries of M(E+i0) are at most C lam in modulus, so |det M(E+i0)| <= C_1 lam^{p+2}. If moreover E is in S, then (2.1) gives |det M'(E+i0)| <= C_1 lam^{p+2} theta_1 (almost every E). If p = 0 then det M' = eps. Let p >= 1.
Fix E and all V_v, v not in {w_1,...,w_p}. We use:
  (2.2) If R(v_1,...,v_p) is a polynomial with complex coefficients, of degree at most 1 in each variable, with coefficient c_1 != 0 of v_1...v_p, and if v_1,...,v_p are independent with densities <= rho, then P(|R| <= al) <= C (al/|c_1|)^{2^{-(p-1)}} for 0 < al <= |c_1|.
Proof of (2.2): for p = 1 the set {v real : |c_1v+c'| <= al} is contained in an interval of length 2al/|c_1|. For p >= 2 write R = v_pR_1+R_0; R_1 has the coefficient c_1 at v_1...v_{p-1}. For t = (al|c_1|)^{1/2}, P(|R| <= al) <= P(|R_1| <= t) + 2rho al/t <= C(t/|c_1|)^{2^{-(p-2)}} + 2rho(al/|c_1|)^{1/2}, and (t/|c_1|)^{2^{-(p-2)}} = (al/|c_1|)^{2^{-(p-1)}}.
So for every fixed E the probability that E is in S \ Ex_lam is at most C(lam^{p+2}theta_1)^{4^{-(d-1)}}, provided that C_1lam^{p+2}theta_1 <= |eps|. (p-1 <= 2d-2.) By Fubini's theorem E|S| <= C/lam + C(lam^{p+2}theta_1)^{4^{-(d-1)}}. Choose lam = theta_1^{-1/(2(p+2))} >= 1. Then lam^{p+2}theta_1 = theta_1^{1/2}, which is small, and since p+2 <= 2d+1,
  E|S| <= C theta_1^{1/(4d+2)} + C theta_1^{2 . 4^{-d}} <= C (theta/h)^a.
For p = 0 the same choice of lam makes S \ Ex_lam a null set, and the bound holds as well. With Step 1 the lemma follows. QED

## 3. Linear combinations of squares on a cube of fixed size

LEMMA 3. Let m >= 1, P_0 >= 1. There are an integer L_0 = L_0(m,d,P_0) and constants C, c > 0 (depending also on P_0) with the following property. Let Q be a cube of side L_0, Q+ the union of Q and of all neighbours of its points, kap_1, kap_2 in (0,1] and
  (3.1)   0 < del <= c (kap_1 kap_2^{m-1})^2.
Let Bad = Bad(kap_1,kap_2,del) be the set of all v in [-W,W]^Q for which there are E_1,...,E_m in [-W_1,W_1], sig_1,...,sig_m in [-1,1] and psi_1,...,psi_m : Q+ -> [-1,1] with
  (3.2)   eps sum_{|y-x|_1=1} psi_j(y) + v_xpsi_j(x) = E_jpsi_j(x)      for x in Q, 1 <= j <= m,
  (3.3)   |E_1-E_j| >= kap_2 for 2 <= j <= m,     |sig_1| psi_1(x)^2 >= kap_1 for x in Q,
  (3.4)   | sum_{j=1}^m sig_jpsi_j(x)^2 | <= del      for x in Q.
Then P( V|_Q in Bad ) <= C del^{P_0}.

Proof. Put r_0 = ceil((m+1)/2), r = 2r_0+1, L_0 = rS with an integer S that is chosen at the end. We may take Q = {1,...,L_0}^d. Let b_1,...,b_d be the unit vectors of Z^d, x = (x_1,x'), and e_j = E_j/eps. The set of points with first coordinate i is called layer i. (3.2) at x is
  (3.5)   psi_j(x+b_1) = (e_j - v_x/eps)psi_j(x) - psi_j(x-b_1) - sum_{i=2}^d ( psi_j(x+b_i)+psi_j(x-b_i) ).
Step 1 (parameters and a net). Let th consist of the numbers E_j, sig_j, of the values of psi_j on the points of Q+ in layer 0, on the points of Q in layer 1, and on the points of Q+ with 1 <= x_1 <= L_0 and x' not in {1,...,L_0}^{d-1}, for j = 1,...,m. These are q = m(2+2dL_0^{d-1}) numbers, and th lies in a compact box Th. By (3.5) psi_j(x), x in Q, is a polynomial
Psi_j(x;th,v) in th and in the v_y with y in Q, y_1 < x_1. Let Phi(x;th,v) = sum_j sig_jPsi_j(x;th,v)^2. On the compact set Th x [-W,W]^Q the functions Phi and sig_1Psi_1^2 are Lipschitz continuous in th with a constant K_1 >= 1 that depends only on m, d, eps, W, L_0. Let Net be a finite subset of Th with at most (C/del)^q elements such that every point of Th
has distance <= del/K_1 (sup norm) to Net. If v is in Bad and th belongs to the corresponding solution, choose th* in Net with |th-th*| <= del/K_1. By (3.1) with small c we get for th*
  (3.6)   |E*_1-E*_j| >= kap_2/2 (j >= 2);    |sig*_1|Psi_1(x;th*,v)^2 >= kap_1/2  and  |Phi(x;th*,v)| <= 2del  for all x in Q.
So Bad is contained in the union, over the th* in Net with |E*_1-E*_j| >= kap_2/2 for all j >= 2, of the sets Bad(th*) of all v in [-W,W]^Q that satisfy the last two conditions of (3.6). We fix th = th* and estimate P(V|_Q in Bad(th)).
Step 2 (independent trials). Divide Q into S^d disjoint cubes Q_i = a_i+{1,...,r}^d. Those with the same first coordinate of a_i form a slab; there are S slabs. Let z_i = a_i+(1,r_0+1,...,r_0+1), and let Bad_i be the set of v with
        |sig_1|Psi_1(z_i)^2 >= kap_1/2    and    |Phi(z_i+l b_1)| <= 2del for l = 1,...,r_0.
(z_i+l b_1 is in Q_i because r_0+1 <= r.) By (3.5), Psi_j(z_i+l b_1), l <= r_0, depends on v_y only for y in earlier slabs and for y = z_i+k b_1+(0,w) with 0 <= k < l, |w|_1 <= l-1-k <= r_0-1; these points are in Q_i. So Bad_i depends only on v in the earlier slabs and in Q_i. We show below:
  (3.7)   P( Bad_i | v in the earlier slabs ) <= C_2 del^{1/8}.
Given v in the earlier slabs, the S^{d-1} events Bad_i of one slab are independent. Going from the last slab to the first one we get P(V|_Q in Bad(th)) <= P(all Bad_i) <= (C_2del^{1/8})^{S^d}. Therefore P(V|_Q in Bad) <= (C/del)^q (C_2del^{1/8})^{S^d} = C' del^{S^d/8 - q}. As q = m(2+2d r^{d-1}S^{d-1}), we can choose S = S(m,d,P_0) with
S^d/8 - q >= P_0. This proves the lemma, up to (3.7).
Step 3 (dependence on two sites). Let z = z_i. Fix v in the earlier slabs and all v_y, y in Q_i, except v_z and v_{z+b_1}. Put p_1 = -v_z/eps, p_2 = -v_{z+b_1}/eps, c_j = Psi_j(z); c_j is fixed. Claim: for 1 <= l <= r_0
  (3.8)   Psi_j(z+l b_1) = al_{jl} + c_jA_l(e_j)p_1 + (al_{j1} + c_jp_1)B_l(e_j)p_2,
where al_{jl} is fixed (independent of p_1,p_2), A_l and B_l are polynomials in one variable that do not depend on j, p_1, p_2, with coefficients bounded by C; A_l is monic of degree l-1, B_1 = 0, and B_l is monic of degree l-2 for l >= 2.
Proof of the claim. Let Y^1 be the solution of (3.5) with e instead of e_j and with v_{z+b_1} replaced by 0, that is equal to delta_{z+b_1} on layer z_1+1 and to 0 on layer z_1; let Y^2 be the same with delta_{z+2b_1} on layer z_1+2 and 0 on layer z_1+1. By induction on i, (3.5) shows: Y^1(z+i b_1+(0,w)) is a polynomial in e of degree <= i-1-|w|_1 (zero if this is negative), and
for w = 0 it is monic of degree i-1. (The term e Y^1 raises the degree by one; the neighbours (0,w+-b_n) of (0,w) in the layer contribute degree <= i-1-(|w|_1-1) = i-|w|_1, and for w = 0 only degree <= i-2.) In the same way Y^2(z+i b_1) is monic of degree i-2, i >= 2. Put A_l(e) = Y^1(z+l b_1), B_l(e) = Y^2(z+l b_1). Let al_{jl} be the value of Psi_j(z+l b_1) if v_z and v_{z+b_1}
are replaced by 0. (3.5) is linear in psi_j; v_z adds the source c_jp_1 at z+b_1, and v_{z+b_1} adds the source p_2Psi_j(z+b_1) = p_2(al_{j1}+c_jp_1) at z+2b_1. By superposition (3.8) follows. (Only points in the cone of Step 2 matter.)
Step 4 (two small ball estimates). By (3.8), Phi(z+l b_1) is a polynomial of degree <= 2 in p_1, and the coefficient of p_1^2 is
  (3.9)   K_l(p_2) = sum_j sig_jc_j^2 (A_l(e_j)+B_l(e_j)p_2)^2 = k_{l0}+k_{l1}p_2+k_{l2}p_2^2,   k_{l0} = sum_j sig_jc_j^2A_l(e_j)^2,   k_{l1} = 2 sum_j sig_jc_j^2A_l(e_j)B_l(e_j).
The polynomials A_1^2, A_2B_2, A_2^2, A_3B_3, ..., A_{r_0}B_{r_0}, A_{r_0}^2 are monic of the degrees 0, 1, 2, 3, ..., 2r_0-3, 2r_0-2 and have coefficients bounded by C. So every polynomial of degree <= 2r_0-2 is a linear combination of them, with coefficients bounded by C times the largest coefficient of the polynomial. Since 2r_0-2 >= m-1 we may take
p(X) = prod_{j=2}^m (X-e_j). Then sum_j sig_jc_j^2p(e_j) = sig_1c_1^2 prod_{j >= 2}(e_1-e_j), and if the first condition in Bad_i holds, its modulus is at least (kap_1/2)(kap_2/(2|eps|))^{m-1}. So there are l <= r_0 and iota in {0,1} with |k_{l,iota}| >= kap_3 := c kap_1kap_2^{m-1}; l and iota depend only on the fixed quantities. We use:
  (3.10) If R is a real polynomial of degree <= 2 whose largest coefficient has modulus >= kap, and p is a random variable with density <= C and |p| <= C, then P(|R(p)| <= al) <= C(al/kap)^{1/2} for al > 0.
Proof of (3.10): let t be the measure of the closed set Z = {p : |p| <= C, |R(p)| <= al}, t > 0. Z contains three points with mutual distances >= t/3 (its smallest and its largest point, and a point of Z at distance >= t/3 from both). By Lagrange interpolation at these points the coefficients of R are at most C al/t^2. So kap <= C al/t^2.
By (3.10) for K_l, P(|K_l(p_2)| <= al) <= C(al/kap_3)^{1/2}. If |K_l(p_2)| > al, then (3.10) for Phi(z+l b_1) as a polynomial in p_1 gives a conditional probability <= C(del/al)^{1/2} for |Phi(z+l b_1)| <= 2del. With al = (del kap_3)^{1/2} the sum is C(del/kap_3)^{1/4}. By (3.1) del^{1/2} <= C kap_3, so del/kap_3 <= C del^{1/2}, and (3.7) follows. QED

## 4. The main estimate

In this section L_0 = L_0(m,d,1) from Lemma 3, and Lam is L_0-regular, finite or Z^d. For x in Lam choose a cube Q_x in Lam of side L_0 that contains x. Let x_1,...,x_m in Lam (repetitions are allowed) and Y = Q_{x_1} u ... u Q_{x_m}, |Y| <= mL_0^d.

LEMMA 4. There are beta_0 = beta_0(m,d) >= 1 and C, c > 0 such that for all h, kap, u in (0,1] there is an event G = G(x_1,...,x_m;h,kap,u) with P(G) <= C u and the following property. If V is not in G, and E_1,...,E_m are distinct eigenvalues of H_Lam with |E_i-E_j| >= kap for i != j and with normalized eigenfunctions such that |psi_j(x_j)|^2 >= h, then there are distinct sites
y_1,...,y_m in Y with |det(|psi_j(y_k)|^2)| >= c (h u kap)^{beta_0}.

Proof. We put the null set where H_Lam has a multiple eigenvalue into G. (For finite Lam see the proof of Lemma 1. For Z^d simplicity is well known; CONSTRUCTOR.md, Theorem 1(a), or Naboko-Nichols-Stolz, Theorem 1.) So eigenfunctions may be taken real.
Step 1. Let n_0 = d(L_0-1), h_0 = h, h_{i+1} = h_i (h_iu)^{1/a} for 0 <= i < n_0, a from Lemma 2. Let G_1 be the event that for some j, some neighbours x, y in Q_{x_j} and some i < n_0 there is a normalized eigenfunction with |psi(y)|^2 >= h_i and |psi(x)|^2 <= h_{i+1}. By Lemma 2 each case has probability <= C h_i^{-1}(h_{i+1}/h_i)^a = C u. So P(G_1) <= C u. Outside G_1 we follow a path of neighbours in Q_{x_j} from x_j to
any x in Q_{x_j}, with at most n_0 steps, and find |psi_j(x)|^2 >= h_* := h_{n_0} for all x in Q_{x_j}. By induction h_* >= (hu)^{beta_1} with beta_1 = beta_1(m,d).
Step 2. Let del_0 = c_2 (h_*kap^{m-1})^2 u with a small constant c_2, so that (3.1) holds for kap_1 = h_*, kap_2 = kap, del = del_0. For j_0 = 1,...,m let G_{2,j_0} be the event that V restricted to Q_{x_{j_0}} is in the set Bad(h_*,kap,del_0) of Lemma 3 with P_0 = 1. P(G_{2,j_0}) <= C del_0 <= C u. Let G be the union of G_1, of the G_{2,j_0} and of the null set.
Let V not in G and let E_j, psi_j be as in the lemma. Claim: for sig in R^m with max|sig_j| = 1 there is x in Y with |sum_j sig_jpsi_j(x)^2| > del_0. Let |sig_{j_0}| = 1. If the claim is wrong, then sum_j sig_jpsi_j(x)^2 has modulus <= del_0 on Q = Q_{x_{j_0}}, |sig_{j_0}|psi_{j_0}^2 >= h_* on Q, |E_{j_0}-E_j| >= kap for j != j_0, and the psi_j (extended by 0 outside Lam) satisfy (3.2)
on Q in Lam with values in [-1,1]. After renumbering, with j_0 as first index, V|_Q is in Bad(h_*,kap,del_0), a contradiction.
Let P be the m x |Y| matrix (psi_j(x)^2). By the claim |sig P| >= del_0 max|sig_j| >= del_0m^{-1/2}|sig|_2 for all sig (Euclidean norm on the left). So det(PP^T) >= (del_0^2/m)^m. By the Cauchy-Binet formula det(PP^T) is the sum of the squares of the at most |Y|^m minors of size m, so one minor is at least c del_0^m, and del_0^m >= c (h u kap)^{beta_0}. QED

PROPOSITION 5. With G from Lemma 4, for every Borel set B in R^m
  P( { there are distinct eigenvalues of H_Lam with (E_1,...,E_m) in B, |E_i-E_j| >= kap (i != j), |psi_j(x_j)|^2 >= h } \ G ) <= C (h u kap)^{-beta_0} |B|.
Proof. On this event, by Lemma 4 and (1.1), the sum of |D_{y_1...y_m}|(B) over all distinct y_1,...,y_m in Y is at least c(h u kap)^{beta_0}. By Lemma 1 its expectation is at most |Y|^m m^m rho^m|B|. Use Chebyshev's inequality. QED

(If |B| = 0, let u -> 0, then h, kap -> 0: almost surely no m-tuple of distinct eigenvalues of H lies in B. This is a second proof of Theorem 1(c) of CONSTRUCTOR.md, for bounded densities with bounded supports. It does not use (L).)

## 5. Proof of Theorem A

Two close eigenvalues. For a finite set D in Z^d and an interval I let X = Tr 1_I(H_D). Then
  (5.1)   P(X >= 2) <= E X(X-1)/2 <= (1/2)(rho|I||D|)^2          (Minami 1996).
Proof (Combes-Germinet-Klein 2009). For x in D and a real number t let H^{x,t} be H_D with V_x replaced by t. Rank one perturbations change X by at most 1, so X-1 <= Tr 1_I(H^{x,t}) for all t, and X(X-1) <= sum_x <delta_x,1_I(H_D)delta_x> Tr 1_I(H^{x,t}). The second factor does not depend on V_x. The expectation of the first factor with respect to V_x is <= rho|I| (Lemma 1, m = 1). Then
average over t with the uniform distribution on an interval of length 1/rho: E Tr 1_I(H^{x,t}) = sum_{y in D} E<delta_y,1_I(H^{x,t})delta_y> <= |D|rho|I|, again by Lemma 1 (t has density rho). QED
Covering [-W_1,W_1] by C/u intervals of length 2u such that any two points at distance < u lie in one of them, we get
  (5.2)   P( H_D has two distinct eigenvalues at distance < u ) <= C|D|^2u      for 0 < u <= 1.
(i) Let Lam be finite and L_0-regular. Every normalized eigenfunction psi of H_Lam has a site x with |psi(x)|^2 >= 1/|Lam|. Let G_u be the union of the events G(x_1,...,x_m;1/|Lam|,u,u), x_1,...,x_m in Lam, and of the event in (5.2) for D = Lam. P(G_u) <= C|Lam|^mu + C|Lam|^2u. If V is not in G_u and an m-tuple of distinct eigenvalues lies in B, then its gaps are >= u and
|psi_j(x_j)|^2 >= 1/|Lam| for some x_j. By Proposition 5 and a union over the x_j the probability is at most C|Lam|^{m+beta_0}u^{-2beta_0}|B|. This is (i) with beta = m+2+2beta_0.
(ii) If |B| >= 1 the claim is trivial. Otherwise take u = |B|^{1/(beta+1)} (if |B| = 0 let u -> 0) in (i). The result is (ii) with s = 1/(beta+1).
(iii) The set B of all E in [-W_1,W_1]^m with |c.E-c_0| <= eta has |B| <= 2eta(2W_1)^{m-1}, because |c| >= 1. Use (ii).
(iv) For k in Z^m \ {0} let B_k be the set of all E in [-W_1,W_1]^m with |k.E| < gamma|k|^{-tau}. |B_k| <= C gamma|k|^{-tau-1}, and sum_k|k|^{-tau-1} is finite because tau+1 > m. The event G_u does not depend on k. So (i) gives the bound C|Lam|^beta u + C(tau)|Lam|^beta u^{-beta}gamma. Take u = gamma^{1/(beta+1)}. QED

## 6. Proof of Theorem B

LEMMA 6. Assume (L). For x_1, x_2 in Z^d and h, kap in (0,1],
  P( there are eigenvalues E_1 != E_2 of H with |E_1-E_2| < kap and |psi_1(x_1)|^2 >= h, |psi_2(x_2)|^2 >= h ) <= C h^{-1/2}kap^{1/2}.
Proof. For R >= 1 let T_j = sum_{|y-x_j| > R}Q(x_j,y); E T_j <= C e^{-mu R/2}. Let D = {y : |y-x_1| <= R or |y-x_2| <= R}, phi_j = 1_Dpsi_j. Since |psi_j(x_j)||psi_j(y)| <= Q(x_j,y), ||psi_j-phi_j|| <= sum_{|y-x_j|>R}|psi_j(y)| <= h^{-1/2}T_j =: eta_j. Let eta = max(eta_1,eta_2), and suppose that eta <= c_0kap with a small c_0. On l^2(D) we have
H_Dphi_j = 1_DH(psi_j-1_{Z^d\D}psi_j) = E_jphi_j - 1_DH1_{Z^d\D}psi_j, so ||(H_D-E_j)phi_j|| <= W_1eta. Moreover | ||phi_j||^2-1 | <= eta^2 and |<phi_1,phi_2>| <= eta^2. So for a unit vector phi = al phi_1+al' phi_2 we have |al|^2+|al'|^2 <= (1-2eta^2)^{-1}, and ||(H_D-E_1)phi|| <= (|al|+|al'|)W_1eta+|al'|kap <= 2kap if c_0 is small. The vectors phi_1, phi_2 span a two-dimensional
space. If H_D had at most one eigenvalue (with multiplicity) in I' = [E_1-2kap,E_1+2kap], this space would contain a unit vector orthogonal to the spectral subspace of H_D for I', and then ||(H_D-E_1)phi|| > 2kap, a contradiction. So H_D has two eigenvalues in an interval of length 4kap with centre in [-W_1,W_1]. By (5.1) and a covering by C/kap intervals of length 8kap the probability of this is
<= C kap|D|^2 <= C kap R^{2d}. The probability of eta > c_0kap is <= C h^{-1/2}kap^{-1}e^{-mu R/2}. Take R = 1+(2/mu)log(1/(h^{1/2}kap^2)). The second probability is <= C kap, and the first is <= C kap(1+log(1/(h kap)))^{2d} <= C h^{-1/2}kap^{1/2}. QED

(i) By Proposition 5 with Lam = Z^d and Lemma 6 for the pairs, for u in (0,1] and kap = u^2:
  (6.1)   there is an event G' = G'(x_1,...,x_m;h,u), P(G') <= C h^{-1/2}u, such that P( {the event in (i)} \ G' ) <= C h^{-beta_0}u^{-3beta_0}|B| for all B.
(G' = the union of G(x_1,...,x_m;h,u^2,u) and of the events of Lemma 6 for the pairs x_i, x_j and kap = u^2.) If |B| < 1 take u = |B|^{1/(3beta_0+1)}. This gives (i) with beta = beta_0 and s = 1/(3beta_0+1).
(ii) Let f be the supremum. For t > 0, P(f > t) <= P(there is a tuple as in (i) with |c.E-c_0| < t^{-1/s'}) <= C h^{-beta}t^{-s/s'} by (i), because the set B of these E in [-W_1,W_1]^m has measure <= C t^{-1/s'}. Since s/s' > 1, E f <= C(s')h^{-beta}. For the sum: as sum_n|psi_n(x)|^2 = 1, there are at most 2^i eigenfunctions with |psi_n(x)|^2 >= 2^{-i}. So there are at most 2^{im} tuples with
min_j|psi_j(x_j)|^2 in (2^{-i},2^{1-i}], i >= 1, and for each of them the product of the |psi_j(x_j)|^{2q} is at most 2^{(1-i)q}. The expectation of the sum is at most sum_i 2^{(1-i)q}2^{im}C 2^{i beta} < infinity if q > m+beta. (Tuples with some psi_j(x_j) = 0 do not contribute.)
(iii) For L = 2^i, i >= 0, let h_L = c_d(1+L)^{-d-1} and u_L = L^{-A_1} with A_1 = dm+(d+1)/2+1. The union G'_L of the events G'(x_1,...,x_m;h_L,u_L) over all |x_1|,...,|x_m| <= L has probability <= C L^{dm}L^{(d+1)/2}u_L <= C/L. So almost surely only finitely many of the events G'_L occur. Let k in Z^m \ {0}, and let Viol(k,L) be the event that there are distinct eigenvalues E_1,...,E_m of H and sites
|x_j| <= L with |psi_j(x_j)|^2 >= h_L and |k.E| < |k|^{-tau}L^{-tau'}. The set of all E in [-W_1,W_1]^m with the last property has measure <= C|k|^{-tau-1}L^{-tau'}. By (6.1)
        P( Viol(k,L) \ G'_L ) <= C L^{dm}h_L^{-beta_0}u_L^{-3beta_0}|k|^{-tau-1}L^{-tau'} <= C L^{A_2-tau'}|k|^{-tau-1},     A_2 = dm+(d+1)beta_0+3beta_0A_1.
Take tau' = tau_* := A_2+1. The sum over k and over L = 2^i is finite because tau+1 > m. By the lemma of Borel and Cantelli almost surely only finitely many of the events Viol(k,L) \ G'_L occur. Together: almost surely there is L_1 such that for all L = 2^i >= L_1 no event Viol(k,L), k in Z^m \ {0}, occurs.
For the finitely many L = 2^i < L_1: the set {E in R^m : inf_k |k|^tau|k.E| = 0} is a null set (tau > m-1), so by the remark after Proposition 5 almost surely every m-tuple of distinct eigenvalues of H has inf_k |k|^tau|k.E| > 0. There are only finitely many m-tuples with |psi_j(x_j)|^2 >= h_L for some sites |x_j| <= L (at most 1/h_L eigenfunctions for each site).
So there is gamma_L > 0 with |k.E| >= gamma_L|k|^{-tau} for all these tuples and all k.
Now let E_1,...,E_m be distinct eigenvalues with centres x_1,...,x_m, and let L be the smallest power of 2 with L >= max(1,max|x_j|). Then L <= 2(1+max|x_j|), and |psi_j(x_j)|^2 >= c_d(1+|x_j|)^{-d-1} >= h_L. So |k.E| >= |k|^{-tau}L^{-tau_*} if L >= L_1, and |k.E| >= gamma_L|k|^{-tau} if L < L_1.
This gives (iii) with gamma = min(2^{-tau_*}, min_{L < L_1}gamma_L) for one tau; it is enough to consider tau = m-1+1/n, n = 1,2,..., because gamma(tau) works for all larger exponents.
(iv) The same proof with m = b+2 and with k replaced by the vectors (k,s_1,s_2) in Z^b x {-1,0,1}^2, not zero. The sum of |(k,s_1,s_2)|^{-tau-1} over these vectors converges for tau+1 > b. QED

## 7. Sources, what is new, what stays open

Read for this note (at the cited places):
- M. Aizenman, S. Warzel, J. Phys. A 42 (2009) 045201 (REFEREED), arXiv:0804.4231: Section 2 (the question on multi-level resonances; also: "It will be of interest to clarify how far can such a bound be extended"), Theorem 3.1, Lemma 3.2, (3.12). They prove the bound for m given intervals under the condition that the profiles of the eigenfunctions are "alpha-distinct"; they do not show the condition.
- S. Fishman, Y. Krivolapov, A. Soffer, Nonlinearity 25 (2012) R53 (REFEREED), arXiv:1108.2956, Section 5.1, open problem (iv), (66); Nonlinearity 22 (2009) (REFEREED), arXiv:0901.4951, Section 5: Conjecture 3 (bounded joint density of the assigned eigenvalues), Corollary 4 (the bound for all s < 1 under Conjecture 3). Their preprint arXiv:0809.0121 (unrefereed, d = 1) has a heuristic argument for such a bound.
- W. De Roeck, F. Huveneers, O. A. Prosniak, Comm. Math. Phys. 406 (2025) 155 (REFEREED), arXiv:2308.11243, Theorem 5 and Section 1.4: d = 1, interval I, m even, nu_k^2 the eigenvalues: P( min |+-nu_{k_1}+-...+-nu_{k_m}| <= eta ) <= C_m|I|^m eta^{1/(2m(m+1))}. For the square roots nu_k only; they write that the technique "relies crucially on the fact that the above denominator contains nu_k instead of nu_k^2",
  and that they know only one paper on such correlations, for two eigenvalues (Klopp). This is the closest known result. Theorem A applied to B = {E : |sum +- E_j^{1/2}| <= eta} gives a bound of this type in all dimensions and for all m, with worse exponents.
- F. Klopp, Comm. Math. Phys. 303 (2011) (REFEREED), arXiv:1004.1261: two eigenvalues near two different energies, decorrelation in the localized regime (d = 1, or |E-E'| > 2d).
- N. Minami, Comm. Math. Phys. 177 (1996) 709-725 (known to me through the papers listed here); J.-M. Combes, F. Germinet, A. Klein, J. Stat. Phys. 135 (2009) 201-216 (REFEREED), arXiv:0804.3202 (the proof of (5.1)); J. Bellissard, P. Hislop, G. Stolz, J. Stat. Phys. 129 (2007) (REFEREED), arXiv:math-ph/0703058.
- Localization (L): G. Stolz, An introduction to the mathematics of Anderson localization, Contemp. Math. 552 (2011) 71-108, arXiv:1104.2317: the fractional moment bound of Aizenman-Molchanov at large disorder (first theorem of Section 4, with the remark at the end of Section 4 on finite volume and real energies), the first proposition of Section 6 with formula E|mu_{x,y}|(I) <= liminf E Q_L(x,y;I),
  and the proposition at the end of Section 5 (pure point spectrum). D. Damanik, A short course on one-dimensional random Schroedinger operators, arXiv:1107.1094 (lecture notes, unrefereed), Section 4.1: the theorem of Kunz and Souillard, with the bound for the finite volume correlators uniformly in the volume; with Fatou's lemma as in Stolz's notes this gives (L) for d = 1.
  Simplicity of the point spectrum: S. Naboko, R. Nichols, G. Stolz, Ark. Mat. 51 (2013) (REFEREED), arXiv:1001.3440, Theorem 1.
- arXiv:2612.26818 (L. Mi, Y. Sun, P. Wang, J. Zhao, 16 December 2026, unrefereed preprint), end of the introduction: long-time localization for the non-linear equation with fixed hopping ("beyond the atomic limit") is called a more challenging open problem, and the method of De Roeck et al. "does not directly extend to the nonlinear Schroedinger equation". The missing input is a bound like Theorem B.
Searches (22 December 2026): Wegner estimates for several energies, joint distribution or resonances of m eigenvalues of the Anderson model, small denominators in non-linear Anderson localization, Melnikov conditions for random potentials. Nothing like Theorem A for m >= 3 (except the theorem of De Roeck et al. for square roots, d = 1) and nothing like Theorem B was found.

New, as far as we know: Theorems A and B, Lemma 1 in infinite volume, Lemmas 2 and 3 in the quantitative form.

What this settles. Quantitative Diophantine properties of the eigenvalues of the Anderson model, for all finite combinations, in finite volume without any assumption on localization, and in infinite volume in the localized regime with polynomial dependence on the localization centres. The question (66) of Fishman-Krivolapov-Soffer for small exponents.
What stays open. (1) (66) for all 0 < s < 1, and the bounded joint density of Conjecture 3 of the same authors. Our exponents s are very small, and they depend on m. (2) The dependence of the constants on m for m -> infinity (needed for infinitely many frequencies). (3) Almost-periodic solutions of the non-linear equation (P218 itself). An application of Theorem B to the long-time stability of localized solutions of the non-linear equation is written separately (CONSTRUCTOR3.md). (4) Singular laws. Correlated potentials with bounded conditional densities can be
treated in the same way; this is not written here.

## 8. Checks

- code/check2_cone.py (sympy, exact; output check2_cone.out): formula (3.8) with a general potential in the cone, the degrees and leading coefficients of A_l and B_l, their independence of p_1, p_2, and the coefficient (3.9); d = 1 (l <= 4), d = 2 (l <= 3), d = 3 (l <= 2).
- code/check2_averaging.py (Monte Carlo, illustration only; output check2_averaging.out): the left side of (1.2) divided by rho^m|B| for m = 2, 3 and thin sets B is between 0.05 and 0.6 in the examples, below m!. For paths and rectangles with 5 to 8 sites P(min|E_1+E_2-E_3-E_4| <= eta) is roughly proportional to eta for eta between 0.001 and 0.01.
- Lemma 2, sanity: d = 1, Lam = {x,y}: psi(x)/psi(y) = (E-V_y)/eps, so |psi(x)| <= theta^{1/2} forces |E-V_y| <= C theta^{1/2}; the equation at x gives |V_x-E| of order theta^{-1/2} unless eps psi(y) is small, so for small theta and h fixed the event is empty. For a site y with neighbours x and x' on a path, psi(x) can be small if V is tuned; codimension one, probability of order theta^{1/2}. The exponent a is not optimal.
- Lemma 3, m = 1: the claim is trivial for del < kap_1. For m = 2, sig = (1,-1), d = 1: the squares of psi_1 and psi_2 can agree at two consecutive sites (psi_2 = +-psi_1), but by the equation this fixes V up to finitely many values at each further site (CONSTRUCTOR.md, Section 6). This agrees with the loss of one power of del per few sites in (3.7).
- The gap condition in Lemma 3 is necessary: for E_1 = E_2, psi_1 = psi_2 the combination psi_1^2-psi_2^2 vanishes identically. This is why close pairs are treated separately with Minami's estimate.
