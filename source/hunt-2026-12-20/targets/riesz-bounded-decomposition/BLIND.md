<!-- Blind reconstruction for P168. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-9c36c5d5-1b2d-502d-b324-ff7fc979cf21) that saw only
the statement, not our proof; final message of 13:02 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

RECONSTRUCTED - all four parts (1), (2), (3), (4) of the statement are TRUE; complete proofs follow.

## 0. The statement, copied word for word

Copied at: Tue Dec 22 12:24:37 PM UTC 2026 (output of date -u)

SETTING. d >= 2. R_j are the Riesz transforms on R^d with symbol i xi_j/|xi|. Functions F are taken in BMO(R^d) modulo constants. For bounded Y the function R_j Y is defined as an element of BMO modulo constants. Let Delta_j, j in Z, be the usual homogeneous Littlewood-Paley pieces, sum_j Delta_j F = F modulo constants. For 1 <= p < infinity, 0 < q <= infinity, 0 <= s <= d/p let B^s_{p,q} be the space of all F in BMO modulo constants with

||F|| = sup over balls B(x,r) of r^{s - d/p} ( sum_{j : 2^{-j} <= r} ( 2^{js} || Delta_j F ||_{L^p(B(x,r))} )^q )^{1/q} < infinity.

(For s = d/p this is the classical homogeneous Besov space of critical smoothness. For p = q = 2 and 0 < s < 1 it is the space Q_s(R^d).) A space X of such functions has the WEAK FORM if every F in X is F = sum_{j=1}^d R_j Y_j with Y_j in L^infinity. A Banach space X on which the Riesz transforms are bounded has the STRONG FORM if every F in X is F = sum_j R_j Y_j with Y_j in L^infinity and Y_j in X.

THE STATEMENT (it may be true or false; find out which).

(1) If s > 1/p, then B^s_{p,q} has the weak form for all 0 < q <= infinity. If s < 1/p, it does not have the weak form. If s = 1/p, it has the weak form if and only if q <= 1.

(2) If 1 < p < infinity, 1 <= q <= infinity and 1/p < s <= d/p, then B^s_{p,q} has the strong form.

(3) In particular, Q_alpha(R^d), 0 < alpha < 1, has the weak form if and only if alpha > 1/2, and then it has the strong form too.

(4) The weak form does not imply the strong form: there is a Banach space X that contains the homogeneous Sobolev space of all F with grad F in L^d and is contained in BMO, that is invariant under translations and dilations (with equal norms) and on which all Riesz transforms are bounded, such that X has the weak form and does not have the strong form.

## 1. Conventions and preliminary facts

C = constants depending only on d,p,q,s and on fixed auxiliary functions. hat h(xi) = int h(x)e^{-ix.xi}dx. phi in C_c^infty({1/2<|xi|<2}) is real, radial, sum_j phi(2^{-j}xi) = 1 for xi != 0; Delta_j = phi(2^{-j}D). For a function k: k_j(x) = 2^{jd}k(2^j x). N(x) = (1+|x|)^{-M} with M = 4d+4. S_0 = {h Schwartz : hat h in C_c^infty(R^d\{0})}. |D| has symbol |xi|.

BMO = (H^1)^*, S_0 is contained in H^1, and F in BMO is determined modulo constants by the numbers <F,h>, h in S_0 (if all vanish, hat F is supported at 0, so F is a polynomial in BMO, i.e. constant). R_iY is defined by <R_iY,h> = -<Y,R_ih>; R_i is bounded L^infty -> BMO and BMO -> BMO, and sum_i R_i^2 = -1. If hat k in C_c^infty(R^d\{0}), then k_j*F is a smooth function which does not see constants.

For a sequence g = (g_j) of functions put
[g]_{s,p,q} = sup_{B(x,r)} r^{s-d/p} || (2^{js}||g_j||_{L^p(B(x,r))})_{j: 2^{-j}<=r} ||_{l^q}; so ||F||_{B^s_{p,q}} = [(Delta_jF)_j]_{s,p,q}.

**Lemma 1.** Let 1<=p<infty, 0<q<=infty, 0<=s<=d/p, ||.|| the norm of B^s_{p,q}.
(a) If 2^{-j}<=r: || N_j*|g| ||_{L^p(B(x,r))} <= C sum_{m>=1} 2^{-m(M-d)} ||g||_{L^p(B(x,2^m r))}.
(b) If hat k in C_c^infty(R^d\{0}), then [(k_j*F)_j]_{s,p,q} <= C_k||F||, with C_k uniform if supp hat k stays in a fixed annulus and the Schwartz seminorms of k stay bounded. Hence the space does not depend on phi, and all R_i are bounded on it.
(c) ||Delta_jF||_infty <= C||F|| for all j.
(d) If s>0, then ||F||_BMO <= C||F||. If s>0 and q>=1, then B^s_{p,q} is a Banach space.
(e) If F_n -> F weak-* in L^infty, then ||F|| <= liminf||F_n|| and ||R_iF|| <= liminf||R_iF_n||.
(f) If s>1/p (any q), or s=1/p and q<=1, then ||F||_{B^{1/p}_{p,1}} <= C||F||_{B^s_{p,q}}.

Proof. (a) If y in B(x,r), z not in B(x,2^m r), m>=1, then |y-z|>=2^{m-1}r. So on B(x,r): N_j*|g| <= N_j*(|g|1_{B(x,2r)}) + sum_{m>=1}(N_j 1_{|.|>=2^{m-1}r})*(|g|1_{B(x,2^{m+1}r)}), and ||N_j1_{|.|>=2^{m-1}r}||_1 <= C(2^j2^{m-1}r)^{-(M-d)} <= C2^{-m(M-d)}. Use Young's inequality.
(b) Let supp hat k be in {2^{-a}<=|xi|<=2^a}. Then k_j*F = sum_{|l|<=a+1} k_j*Delta_{j+l}F, |k_j|<=CN_j. If 2^{-j}<=r, apply (a) in the ball B(x,2^{a+1}r): ||k_j*Delta_{j+l}F||_{L^p(B(x,r))} <= C sum_m 2^{-m(M-d)}||Delta_{j+l}F||_{L^p(B(x,2^{m+a+1}r))}, and 2^{-(j+l)}<=2^{a+1}r. Multiply by r^{s-d/p}2^{js} and take the l^q norm in j: the m-th term gives at most C2^{-m(M-d)}2^{m(d/p-s)}||F||, summable since M-d>d (for q<1 use the q-triangle inequality). For R_i take hat k = i xi_i phi/|xi|.
(c) Delta_jF = kappa_j*Delta_jF with a Schwartz kappa, so by Hoelder |Delta_jF|^p <= C N_j*|Delta_jF|^p and |Delta_jF(x)|^p <= C2^{jd} sum_{m>=0}2^{-mM}||Delta_jF||^p_{L^p(B(x,2^{m-j}))} <= C2^{jd}sum_m 2^{-mM}2^{-jsp}2^{(m-j)(d-sp)}||F||^p <= C||F||^p.
(d) Let B = B(x_0,r). By (c), |grad Delta_jF|<=C2^j||F||, so sum_{2^{-j}>r}|Delta_jF-Delta_jF(x_0)| <= C||F|| on B; and |B|^{-1}int_B sum_{2^{-j}<=r}|Delta_jF| <= C sum_{2^{-j}<=r} r^{-d/p}||Delta_jF||_{L^p(B)} <= C sum_{2^{-j}<=r}(2^jr)^{-s}||F|| <= C||F||. So sum_{|j|<=n}Delta_jF - c_n converges in L^1(B) to some F' with mean of |F'| at most C||F||. Testing with bounded h supported in B, int h = 0 (these are in H^1 and sum_{|j|<=n}Delta_jh -> h in H^1) gives F = F' + const on B. If (F_n) is Cauchy in B^s_{p,q}, it is Cauchy in BMO, F_n -> F in BMO, Delta_jF_n -> Delta_jF uniformly, and ||F-F_n|| <= liminf_m||F_m-F_n|| by Fatou.
(e) k_j*F_n -> k_j*F pointwise for Schwartz k; use Fatou.
(f) If s>1/p: r^{1/p-d/p}2^{j/p}||Delta_jF||_{L^p(B(x,r))} <= (2^jr)^{1/p-s}||F||_{B^s_{p,q}}; sum over 2^jr>=1. If s=1/p, q<=1: l^q is contained in l^1. QED

**Lemma 2 (duality).** Let F in BMO and |<F,|D|u>| <= A||grad u||_1 for all u in S_0. Then F = sum_i R_iY_i modulo constants with Y_i in L^infty.
Proof. On the subspace {grad u : u in S_0} of L^1(R^d;C^d) the functional grad u -> -<F,|D|u> is well defined and bounded by A. By Hahn-Banach it is given by some Y in L^infty: -<F,|D|u> = sum_i int Y_i d_iu. Since d_iu = R_i|D|u, this says <F,|D|u> = <sum_iR_iY_i,|D|u>. And |D|S_0 = S_0. QED

## 2. Part (1), positive half: B^{1/p}_{p,1} has the weak form, 1<=p<infty

By Lemma 1(f) this gives the weak form for s>1/p (all q) and for s=1/p, q<=1.

**Kernels.** Let theta_0>=0 be radial, C_c^infty, supported in B(0,1/4), int theta_0=1, and Phi = Laplacian of theta_0. Then supp Phi is in B(0,1), int Phi=0, hat Phi = -|xi|^2 hat theta_0, and hat theta_0(xi) = int theta_0 cos(x.xi)dx > 0 for |xi|<=2. So hat Psi := |xi|phi(xi)/hat Phi(xi) is in C_c^infty({1/2<|xi|<2}), Phi, Psi are real and radial, and |D|Delta_ju = 2^j Psi_j*Phi_j*u. For F in BMO, u in S_0 (finite sums; Psi is even):
(2.1) <F,|D|u> = sum_j <F,|D|Delta_ju> = sum_j 2^j int G_j (Phi_j*u) dx, G_j := Psi_j*F.
By Lemma 1(b), [(G_j)]_{1/p,p,1} <= C||F||_{B^{1/p}_{p,1}}.

**Proposition 3.** Let A = [(G_j)]_{1/p,p,1} < infty and let E have finite perimeter, mu = |D1_E|. Then sum_{j in Z} 2^j int |G_j||Phi_j*1_E|dx <= C A mu(R^d).

Proof. *Grids.* For tau in {0,1/3}^d let D^tau_i = {2^{-i}([0,1)^d+m+(-1)^i tau) : m in Z^d}, D^tau = union_i D^tau_i. These grids are nested: 2^{-i}(m+(-1)^i/3) = 2^{-i-1}(2m+(-1)^i - (-1)^i/3). Every ball B(x,2^{-j}) lies in a cube of D^tau_{j-3} for some tau: in each coordinate the endpoint sets 8*2^{-j}Z and 8*2^{-j}(Z+e/3), e=(-1)^{j-3}, have distance >= (8/3)2^{-j} > 2*2^{-j}, so an open interval of length 2*2^{-j} misses one of them.
*Local bound.* Let Q in D^tau_{j-3}, l(Q)=2^{3-j}, B(x,2^{-j}) in Q. Since int Phi=0, for c in {0,1}: |Phi_j*1_E(x)| <= C2^{jd} int_Q|1_E-c|. By the relative isoperimetric inequality min(|E cap Q|,|Q\E|) <= C mu(Q)^{d/(d-1)},
|Phi_j*1_E(x)| <= C min(1, theta(Q)^{d/(d-1)}), theta(Q) := mu(Q) l(Q)^{1-d}.
Hence the left side is at most C sum_tau sum_{Q in D^tau} alpha_Q min(1,theta(Q)^{d/(d-1)}), where alpha_Q := 2^j int_Q|G_j| for l(Q)=2^{3-j}.
*Level sets.* Fix tau, k in Z and let Lev_k = {Q in D^tau : 2^k<=theta(Q)<2^{k+1}}. Then l(Q)^{d-1}<=2^{-k}mu(R^d) on Lev_k, so every Q in Lev_k lies in a maximal one. The maximal cubes P are disjoint, so sum_P l(P)^{d-1} <= 2^{-k}sum_P mu(P) <= 2^{-k}mu(R^d). Fix P, l(P)=2^{3-j_0}. For j>=j_0 let U_j be the union of the Q in Lev_k with Q in P, l(Q)=2^{3-j}, and n_j their number. Then n_j 2^k l(Q)^{d-1} <= mu(P) <= 2^{k+1}l(P)^{d-1}, so |U_j| = n_j l(Q)^d <= 2*2^{3-j}l(P)^{d-1}. By Hoelder
sum_{Q in Lev_k, Q in P} alpha_Q = sum_{j>=j_0}2^j int_{U_j}|G_j| <= sum_{j>=j_0}2^j||G_j||_{L^p(P)}|U_j|^{1-1/p} <= C l(P)^{(d-1)(1-1/p)} sum_{j>=j_0}2^{j/p}||G_j||_{L^p(P)} <= C A l(P)^{d-1};
the last step is the definition of A for a ball of radius r = sqrt(d) l(P) containing P (2^{-j}<=l(P)/8<=r). Summing over P: sum_{Q in Lev_k}alpha_Q <= CA 2^{-k}mu(R^d). Finally sum_{k in Z}2^{-k}min(1,2^{(k+1)d/(d-1)}) < infty (for k<0 the terms are C2^{k/(d-1)}). QED

**Conclusion.** Let F in B^{1/p}_{p,1}, u in S_0 real (split into real and imaginary parts otherwise), E_t={u>t}. From u = int_0^infty 1_{E_t}dt - int_{-infty}^0(1-1_{E_t})dt and Phi_j*1=0 we get Phi_j*u = int_R Phi_j*1_{E_t}dt (absolutely convergent, since |Phi_j*1_{E_t}| <= |Phi_j|*1_{u>t} for t>0 and <= |Phi_j|*1_{u<=t} for t<0). By (2.1), Proposition 3 and the coarea formula int_R Per(E_t)dt = ||grad u||_1,
|<F,|D|u>| <= int_R sum_j2^j int|G_j||Phi_j*1_{E_t}|dx dt <= C||F||_{B^{1/p}_{p,1}}||grad u||_1.
Lemma 2 gives F = sum_iR_iY_i with ||Y||_infty <= C||F||. QED

## 3. Part (1), negative half: s<1/p (all q), and s=1/p with q>1

Let b be a real even Schwartz function on R with supp hat b in {1<=|t|<=2} and b(0)=1. H = Hilbert transform with symbol i sgn. h := Hb is an odd Schwartz function, h(0)=0, Hh=-b. Let a_j=1/j for j>=1, a_j=0 for j<=0, and
f(t) = sum_{j>=1}a_jh(2^jt), g(t) = sum_{j>=1}a_jb(2^jt), F(x)=f(x_d).
Since |h(t)|<=C min(|t|,1/|t|), f is bounded, so F is in BMO. The series of g converges in L^1(R). g is not essentially bounded: if b>=1/2 on [-e,e], then for 2^{-n-1}e<=|t|<=2^{-n}e we have g(t) >= (1/2)sum_{j<=n}1/j - sum_{j>n}C(2^j|t|)^{-1} >= (1/2)log n - C/e.

*F is in the space.* Delta_kF(x) = sum_{|j-k|<=1}a_j(phi(2^{j-k}|D|)h)(2^jx_d), so |Delta_kF(x)| <= C A_k(1+2^k|x_d|)^{-2} with A_k=a_{k-1}+a_k+a_{k+1}. For 2^{-k}<=r: ||Delta_kF||_{L^p(B(x,r))} <= C A_k r^{(d-1)/p}2^{-k/p}, i.e.
r^{s-d/p}2^{ks}||Delta_kF||_{L^p(B(x,r))} <= C A_k (2^kr)^{s-1/p}.
If s=1/p and q>1, the l^q norm is <= C||(A_k)||_{l^q} < infty. If s<1/p and q>0 is arbitrary, sum_{2^kr>=1}(2^kr)^{(s-1/p)q} is bounded uniformly in r. So F is in B^s_{p,q}.

*F has no representation.* Suppose F = sum_iR_iY_i, Y_i bounded. F does not depend on x'=(x_1,...,x_{d-1}). Average the identity over the translations x' -> x'+z', z' in [-n,n]^{d-1}. The averages of Y_i are bounded by ||Y_i||_infty and change by O(|h'|/n) under a translation by h' in x'. A weak-* limit gives F = sum_iR_iY'_i with bounded Y'_i(x)=y_i(x_d). Test with h_0 in S_0, hat h_0(xi)=hat c(xi')hat e(xi_d), e in S_0(R), hat c in C_c^infty, hat c(0)=1. The function int R_ih_0(x',.)dx' has Fourier transform hat{R_ih_0}(0,xi_d), which is 0 for i<d and i sgn(xi_d)hat e(xi_d) for i=d. So int f e dt = -int y_d He dt. Also int f e dt = -int g He dt. As H maps S_0(R) onto itself, g-y_d is a polynomial, and it lies in L^1+L^infty, so it is constant. Then g is bounded, a contradiction. So B^s_{p,q} does not have the weak form. QED

**Part (1) is TRUE.**

## 4. Part (2): the strong form for 1<p<infty, 1<=q<=infty, 1/p<s<=d/p

Let X = B^s_{p,q}. It is a Banach space on which the R_i are bounded (Lemma 1). The method is the Bourgain-Brezis approximation in one "good" direction.

**Proposition 4.** For every delta in (0,1) there is C_delta such that for every i in {1,...,d} and every G in X there is G~ in L^infty cap X with
||R_i(G-G~)||_X <= delta||G||_X, ||G~||_X+||G~||_infty <= C_delta||G||_X.

**Proposition 4 implies (2).** Let C_R>=1 bound all R_i on X, delta=1/(2dC_R). For F in X put G^i=-R_iF, so F=sum_iR_iG^i and ||G^i||_X<=C_R||F||_X. Let G~^i be the approximation of G^i in direction i. Then F = sum_iR_iG~^i + F_1, F_1 = sum_iR_i(G^i-G~^i), ||F_1||_X <= d delta C_R||F||_X = ||F||_X/2. Iterating, F = sum_iR_i(sum_{m<n}G~^{i,m}) + F_n with ||F_n||_X<=2^{-n}||F||_X and ||G~^{i,m}||_infty+||G~^{i,m}||_X<=C2^{-m}||F||_X. The series Y_i=sum_mG~^{i,m} converge in L^infty and in X, F_n->0 in BMO, so F=sum_iR_iY_i with ||Y_i||_infty+||Y_i||_X<=C||F||_X. QED

**Proof of Proposition 4.** By symmetry i=1. Let sigma>=1 be an integer, chosen at the end. *C never depends on sigma, on G, or on the truncation index n.* By homogeneity we may assume ||G||_X = eta := c_1 2^{-sigma-sigma/p}, c_1 small, fixed in Step 1. Write G_j=Delta_jG, x=(x_1,x').

*Step 1: majorants omega_j, almost constant in direction x_1.* Let <x>_sigma = (1+2^{-2sigma}x_1^2+|x'|^2)^{1/2}, K=<.>_sigma^{-2M}, K_j(x)=2^{jd}K(2^jx), omega_j = C_0(|G_j|^p*K_j)^{1/p} (so omega_j>0 everywhere and smooth unless G_j=0, in which case omega_j=0). Then:

(w1) |G_j|<=omega_j. Indeed G_j=kappa_j*G_j with kappa Schwartz, |kappa|<=C(1+|x|^2)^{-M}<=CK, and Hoelder gives |G_j|^p<=C|G_j|^p*K_j; choose C_0.

(w2) |d^a omega_j| <= C_a 2^{j|a|}2^{-sigma a_1}omega_j for every multi-index a. This holds for K_j, hence for |G_j|^p*K_j>0, and then for its power 1/p by the chain rule.

(w3) ||omega_j||_infty <= C2^{sigma/p}eta <= 2^{-sigma} if c_1 is small, because ||G_j||_infty<=C eta (Lemma 1(c)) and int K_j=C2^sigma. In particular omega_j<=1/2 and ||G_j||_infty<=2^{-sigma}.

(w4) [(omega_j)]_{s,p,q} <= C sigma 2^{sigma/p}eta.
Proof of (w4). Fix B=B(x,r), 2^{-j}<=r, rho=max(r,2^{sigma-j}), V_m={y : |y'-x'|<=2^{m+1}r, |y_1-x_1|<=2^{m+1}rho}, m>=0. If z in B and y not in V_{m-1} (m>=1), then |y'-z'|>=2^{m-1}r>=2^{m-1}2^{-j} or |y_1-z_1|>=2^{m-1}rho>=2^{m-1}2^{sigma-j}, so <2^j(z-y)>_sigma>=2^{m-1}. Hence for y in V_m\V_{m-1} (V_{-1} empty)
int_B K_j(z-y)dz <= C2^{-mM} int_B 2^{jd}<2^j(z-y)>_sigma^{-M}dz <= C2^{-mM}min(2^jr,2^sigma)
(integrate first in z', then over |z_1-x_1|<=r). So ||omega_j||^p_{L^p(B)} <= C min(2^jr,2^sigma) sum_{m>=0}2^{-mM}int_{V_m}|G_j|^p.
Case 2^{sigma-j}<=r: V_m is in B(x,2^{m+2}r), so ||omega_j||_{L^p(B)}<=C2^{sigma/p}sum_m2^{-mM/p}||G_j||_{L^p(B(x,2^{m+2}r))}, and the l^q norm over these j of r^{s-d/p}2^{js}||omega_j||_{L^p(B)} is <= C2^{sigma/p}sum_m2^{-mM/p}2^{(m+2)(d/p-s)}eta <= C2^{sigma/p}eta.
Case r<2^{sigma-j}: V_m is covered by C2^{md}2^{sigma-j}/r balls of radius r>=2^{-j}, on each of which int|G_j|^p<=2^{-jsp}r^{d-sp}eta^p. So ||omega_j||^p_{L^p(B)}<=C2^jr(2^{sigma-j}/r)2^{-jsp}r^{d-sp}eta^p, i.e. r^{s-d/p}2^{js}||omega_j||_{L^p(B)}<=C2^{sigma/p}eta. There are sigma such j (2^{-sigma}r<2^{-j}<=r), so their l^q norm is <=C sigma^{1/q}2^{sigma/p}eta. This proves (w4).

*Step 2: the approximation.* Fix n, put H_{-n}=0, H_{j+1}=(1-omega_j)H_j+G_j for -n<=j<=n, G^n=sum_{|j|<=n}G_j, G~^n=H_{n+1}. Summing H_{j+1}-H_j=G_j-omega_jH_j,
(4.1) G^n-G~^n = sum_{|j|<=n}U_j, U_j:=omega_jH_j.
By (w1) and induction |H_{j+1}|<=(1-omega_j)|H_j|+omega_j<=1. So |H_j|<=1 and |G~^n|<=1. Moreover
(4.2) ||d^aH_j||_infty <= C2^{j|a|}2^{-sigma} for 1<=|a|<=2d+1.
Induction on |a|: we have ||d^cG_j||_infty<=C2^{j|c|}||G_j||_infty<=C2^{j|c|}2^{-sigma} (Bernstein, (w3)) and ||d^c omega_j||_infty<=C2^{j|c|}2^{-sigma} ((w2),(w3)). With 0<=1-omega_j<=1, |H_j|<=1 and the bounds for lower orders, Leibniz' rule in H_{j+1}=(1-omega_j)H_j+G_j gives ||d^aH_{j+1}||_infty <= ||d^aH_j||_infty + C2^{j|a|}2^{-sigma}; sum the geometric series starting from H_{-n}=0.
By Leibniz, (w2) and (4.2), for |a|<=2d+1:
(4.3) |d^aU_j| <= C2^{j|a|}omega_j, and |d^aU_j| <= C2^{-sigma}2^{j|a|}omega_j if a_1>=1.
(In the second bound the term with all derivatives on omega_j has the factor 2^{-sigma a_1}; in every other term H_j is differentiated and (4.2) gives 2^{-sigma}.)

*Step 3: frequency localization.* With gamma_l=2^{-sigma}2^{(2d+1)l} for l<=0 and gamma_l=min(1,2^{l-sigma}) for l>0,
(4.4) |Delta_kR_1U_j| <= C gamma_{j-k} N_k*omega_j.
If j<=k: phi(2^{-k}xi)i xi_1/|xi| = 2^{-k(2d+1)}hat T(2^{-k}xi)|xi|^{2d}i xi_1 with hat T=phi|xi|^{-2d-1}; so Delta_kR_1U_j=2^{-k(2d+1)}T_k*((-Laplacian)^d d_1U_j), and (4.3) applies. If j>k: Delta_kR_1U_j is a convolution of U_j with a kernel bounded by CN_k, and it is also 2^{-k}T'_k*d_1U_j with hat T'=phi/|xi|; use both bounds of (4.3).

*Step 4: norm estimate.* Fix B=B(x,r), let 2^{-k}<=r and v_k=r^{s-d/p}2^{ks}||Delta_kR_1(G^n-G~^n)||_{L^p(B)}. By (4.4) and Lemma 1(a),
v_k <= C sum_{m>=1}2^{-m(M-d)} sum_{|j|<=n} gamma_{j-k}2^{(k-j)s} w_{j,m}, w_{j,m}:=r^{s-d/p}2^{js}||omega_j||_{L^p(B(x,2^mr))}.
- j with 2^{-j}<=r: by (w4) the l^q norm of (w_{j,m})_j is <=C2^{m(d/p-s)}sigma2^{sigma/p}eta. By Young's inequality l^1*l^q -> l^q (q>=1) these j contribute to ||(v_k)||_{l^q} at most C Gamma sigma2^{sigma/p}eta, where
Gamma=sum_l gamma_l2^{-ls} <= 2^{-sigma}sum_{l<=0}2^{(2d+1-s)l} + 2^{-sigma}sum_{0<l<=sigma}2^{l(1-s)} + sum_{l>sigma}2^{-ls} <= C sigma 2^{-sigma min(1,s)}.
- j with 2^{-j}>r (so j<k): w_{j,m}<=C2^{md/p}(2^jr)^s2^{sigma/p}eta by (w3). Since gamma_{j-k}2^{(k-j)s}(2^jr)^s = 2^{-sigma}2^{(j-k)(2d+1)}(2^kr)^s, summing over 2^j<1/r gives C2^{md/p}2^{-sigma+sigma/p}eta(2^kr)^{s-2d-1}, whose l^q norm over 2^kr>=1 is <=C2^{md/p}2^{-sigma+sigma/p}eta.
As M-d>d>=d/p, the sums over m converge. Altogether, with C_1 independent of n and sigma,
(4.5) ||R_1(G^n-G~^n)||_X <= C_1 sigma^2 2^{-sigma(min(1,s)-1/p)}eta.
**Here p>1 and s>1/p are used: they say exactly that min(1,s)>1/p.** Choose sigma=sigma(delta) with C_1sigma^22^{-sigma(min(1,s)-1/p)}<=delta.
The same argument without R_1, using only the first bound in (4.3) (gamma_l replaced by 2^{2dl} for l<=0 and 1 for l>0; note 2d>s>0), gives ||G^n-G~^n||_X<=C_sigma eta; also ||G^n||_X<=C eta by Lemma 1(b). So ||G~^n||_X<=C_sigma eta.

*Step 5: n->infty.* As |G~^n|<=1, a subsequence converges weak-* in L^infty to some G~, ||G~||_infty<=1=eta^{-1}||G||_X. For fixed k, Delta_kG^n=Delta_kG for large n, and Delta_kG~^n -> Delta_kG~, Delta_kR_1G~^n -> Delta_kR_1G~ pointwise along the subsequence. By Fatou, ||G~||_X<=C_sigma eta and ||R_1(G-G~)||_X<=delta eta. QED

**Part (2) is TRUE.**

## 5. Part (3)

Q_alpha(R^d)=B^alpha_{2,2}, 0<alpha<1, d>=2, so alpha<1<=d/2=d/p and 1/p=1/2. If alpha>1/2, the weak form holds by (1) and the strong form by (2). If alpha<1/2, or alpha=1/2 (where q=2>1), the weak form fails by (1). **Part (3) is TRUE.**

## 6. Part (4): X = B^{1/p}_{p,1}, 1<p<=d (for instance p=2), has the weak form but not the strong form

### 6.1 The space
Let ||.||_0 be the norm of B^{1/p}_{p,1} and ||F||_X := sup_{t>0}||F(t.)||_0. Write t=2^l tau, 1<=tau<2. Then Delta_j(F(t.))(x)=(k^tau_{j-l}*F)(tx) with hat{k^tau}(xi)=phi(tau xi). Substituting i=j-l (2^{-i}<=2^lr<=tr, 2^{l/p}<=t^{1/p}) gives ||F(t.)||_0 <= [(k^tau_i*F)_i]_{1/p,p,1} <= C||F||_0 by Lemma 1(b), uniformly in tau. So ||F||_0<=||F||_X<=C||F||_0. The norm ||.||_X is invariant under translations and dilations. By Lemma 1, X is a Banach space contained in BMO, and all R_i are bounded on it (they commute with translations and dilations). It contains the F with grad F in L^d: such F are in BMO by Poincare, ||Delta_jF||_{L^d}<=C2^{-j}||grad F||_d, and since p<=d and 1/p<1,
sum_{2^{-j}<=r}2^{j/p}||Delta_jF||_{L^p(B(x,r))} <= C sum_{2^{-j}<=r}2^{j/p-j}r^{d/p-1}||grad F||_d <= C r^{(d-1)/p}||grad F||_d.
X has the weak form by Section 2. *We now assume that X has the strong form and derive a contradiction.*

### 6.2 What the strong form gives
L^infty cap X with norm ||.||_infty+||.||_X is a Banach space and (Y_i) -> sum_iR_iY_i maps (L^infty cap X)^d boundedly onto X. By the open mapping theorem there is C_1 such that every F in X is sum_iR_iY_i with sum_i(||Y_i||_infty+||Y_i||_X)<=C_1||F||_X.
Let P = Ze_2+Re_3+...+Re_d. Call F P-invariant if F(.+z)=F for z in P (for BMO classes modulo constants this is the same as invariance of the function, as BMO functions do not grow linearly). If F in X is P-invariant, average the identity F=sum_iR_iY_i over z in P, |z_i|<=nu, and take a weak-* limit as nu->infty: we may assume that the Y_i are P-invariant, with the same bound (the norms are translation invariant and convex, and lower semicontinuous by Lemma 1(e), applied to F(t.) for every t). If i>=3 and Y in BMO does not depend on x_i, then R_iY=0, since R_ih=d_i|D|^{-1}h for h in S_0. So on P-invariant classes R_i=0 for i>=3 and R_1^2+R_2^2=-1.
Let F' in X be P-invariant. Apply this to R_1F': R_1F'=R_1Y_1+R_2Y_2. Apply R_1 and use R_1^2=-1-R_2^2:
(6.1) F' = Y_1+R_2Z mod constants, Z:=R_2Y_1-R_1Y_2-R_2F', ||Y_1||_infty+||Z||_X<=C_2||F'||_X, Z P-invariant.

### 6.3 Riesz products
Let 0<delta<=1/12, w_0=1, w_m(t)=prod_{l=1}^m(1+delta cos(2pi 8^lt)), 0<=m<=n, w^*=max_{0<=m<=n}w_m.

(R1) w_m(t')<=3(1+8^m|t-t'|)w_m(t). Indeed |log(1+delta cos a)-log(1+delta cos b)|<=min((12/11)delta|a-b|, 2.02 delta). Let u=8^m|t-t'|. The l<=m with 8^l|t-t'|<=1 contribute at most (12/11)2pi(8/7)delta<=8delta to |log(w_m(t')/w_m(t))|; the others number at most 1+log_8u (none if u<=1) and contribute at most 2.02delta(1+log_8u). Total <=11delta+delta log^+u, and e^{11/12}<3.
(R2) If T_1,...,T_m are trigonometric polynomials of degree <=3, then int_0^1 prod_lT_l(2pi 8^lt)dt = prod_l mean(T_l), because sum_l e_l8^l=0 with integers |e_l|<=3 forces all e_l=0. So int_0^1w_m=1 and int_0^1w_m^2=(1+delta^2/2)^m.
(R3) For m'<=m, w_m/w_{m'} = w_{m-m'}(8^{m'}t) has period 8^{-m'-1} and mean 1 over each period. So int_I w_m/w_{m'} dt <= 2|I| for every interval with |I|>=8^{-m'-1}.
(R4) int_0^1w^*dt <= C(1+delta^2n). Proof: with I=[t,t+8^{-m-1}], (R3) and (R1) give int_Iw_n = int_Iw_m(w_n/w_m) >= |I|min_Iw_m >= |I|w_m(t)/4. So w^*<=4Mw_n, Mf(t)=sup_{0<a<=1}a^{-1}int_t^{t+a}|f|. By the weak (1,1) and L^2 bounds of M, |{t in [0,1]: w^*>lambda}| <= C min(1,1/lambda,T/lambda^2), T=int_0^1w_n^2<=e^{delta^2n/2}. Integrate over lambda in (0,1), (1,T), (T,infty).

### 6.4 The test functionals
For P-invariant F in BMO and nu>=1 let ell_nu(F)=sum_{|j|<=nu}int_0^1(Delta_jF)(0,t,0,...,0)w_n(t)dt.

**(F1)** |ell_nu(Y)|<=C||Y||_infty, since sum_{|j|<=nu}Delta_j is a convolution with a kernel of L^1 norm <=C and int_0^1w_n=1.

**(F2)** |ell_nu(R_2Z)| <= C delta(1+delta^2n)||Z||_X for P-invariant Z in X, uniformly in nu.
Proof. Let Z_j=Delta_jZ=Z_j(y_1,y_2). Take phi~ in C_c^infty({1/4<|xi|<4}) radial, =1 on supp phi. Then Delta_jR_2Z=kappa_j*Z_j, hat kappa=phi~ i xi_2/|xi|. Integrating kappa over x_3,...,x_d gives k=d_2e on R^2, with e Schwartz, hat e(xi_1,xi_2)=phi~(xi_1,xi_2,0)/|(xi_1,xi_2)|. Let k_j=2^{2j}k(2^j.)=2^{-j}d_2(e_j), e_j=2^{2j}e(2^j.). By periodicity in y_2,
int_0^1Delta_jR_2Z(0,t)w_n(t)dt = int_0^1int_R Z_jW_j dy_1dy_2, W_j(y)=int_Rk_j(-y_1,t-y_2)w_n(t)dt.
Write w_n=1+sum_{l=1}^ng_l, g_l=delta cos(2pi 8^lt)w_{l-1}. The frequencies 2pi m of g_l satisfy (6/7)8^l<=|m|<=(8/7)8^l, and hat k_j(xi)=0 if xi_2=0 or |xi_2|>=4*2^j. So 1 and all g_l with 8^l>2^j contribute 0 to W_j (2pi(6/7)>5). If 8^l<=2^j, integrate by parts in t. Since |g_l'|<=4pi delta 8^lw_{l-1} and |e(y)|<=C(1+|y_1|)^{-2d-2}(1+|y_2|)^{-3}, (R1) gives
|int k_j(-y_1,t-y_2)g_l(t)dt| <= C2^{-j}int|e_j(-y_1,t-y_2)|delta 8^lw_{l-1}(t)dt <= C delta 8^l2^{-j} 2^j(1+2^j|y_1|)^{-2d-2}w_{l-1}(y_2).
Let m(j)=max{l<=n : 8^l<=2^j} for 2^j>=8. As w_{l-1}<=(12/11)^{m(j)-l+1}w_{m(j)}, the sum over l<=m(j) is geometric:
(6.2) |W_j(y)|<=C delta 2^j(1+2^j|y_1|)^{-2d-2}w_{m(j)}(y_2) if 2^j>=8, and W_j=0 if 2^j<8.
With a_j(t)=2^jint_R|Z_j(y_1,t)|(1+2^j|y_1|)^{-2d-2}dy_1 we get |ell_nu(R_2Z)|<=C delta sum_{2^j>=8}int_0^1a_jw_{m(j)}dt.

*Carleson condition:* sum_{2^{-j}<=|I|}int_Ia_jdt<=C|I| ||Z||_X for every interval I, |I|<=1. Bound (1+2^j|y_1|)^{-2d-2} by C sum_{m>=0}2^{-m(2d+2)}1_{|y_1|<=2^{m-j}}. The set S={|y_1|<=2^{m-j}, y_2 in I, |y_i|<=|I| for i>=3} has |S|<=C2^{m-j}|I|^{d-1} and lies in a ball B' of radius R=4d2^m|I|. As Z_j depends only on y_1,y_2, Hoelder gives
2^jint_Iint_{|y_1|<=2^{m-j}}|Z_j| <= C|I|^{-(d-2)}2^j|S|^{1-1/p}||Z_j||_{L^p(B')} <= C2^m|I|^{-(d-2)+(d-1)(1-1/p)}2^{j/p}||Z_j||_{L^p(B')}.
Sum over 2^{-j}<=|I|: sum_j2^{j/p}||Z_j||_{L^p(B')}<=R^{(d-1)/p}||Z||_0 **(here q=1 is used)**, which gives C2^{m(1+(d-1)/p)}|I| ||Z||_X. Since 1+(d-1)/p<=d, the sum over m converges.

*Carleson embedding:* let I in [0,1) be dyadic, |I|=2^{-j}<=1/8. As 8^{m(j)}|I|<=1, (R1) gives sup_Iw_{m(j)}<=6inf_Iw_{m(j)}<=6inf_Iw^*. So for lambda>0 the set {w_{m(j)}>lambda} in [0,1) is covered by dyadic I of length 2^{-j} contained in O={t in [0,1): w^*>lambda/6}. With the maximal dyadic intervals I_a in O, sum_jint_0^1a_j1_{w_{m(j)}>lambda}dt <= sum_a sum_{2^{-j}<=|I_a|}int_{I_a}a_j <= C||Z||_X|O|. Integrating in lambda and using (R4): sum_jint_0^1a_jw_{m(j)}dt <= C||Z||_Xint_0^1w^* <= C(1+delta^2n)||Z||_X. QED (F2)

### 6.5 The function F'
Let L=ceil(64delta^{-2}), J>=1, n=LJ, v_i=w_{Li}, r_i=8^{-Li} (0<=i<=J), and for 1<=i<=J
E_i={t : v_i(t)>=2^{i-i'}v_{i'}(t) for all 0<=i'<i}, E_i^*={t : dist(t,E_i)<=r_i}.
Choose smooth 1-periodic beta_i with 1_{E_i}<=beta_i<=1_{E_i^*} and |beta_i^{(m)}|<=C r_i^{-m}, m<=2. With b from Section 3 (even, b(0)=1, supp hat b in {1<=|t|<=2}) let
F'(x)=sum_{i=1}^Jb(x_1/r_i)beta_i(x_2), a bounded P-invariant function.

**(G1)** ||F'||_X<=C_3 with C_3 independent of delta and J.
Proof. By (R1), v_i>=2^{i-i'}v_{i'}/36 on E_i^* for i'<i. Let I be an interval and i_0>=0 the least i with r_i<=|I| (if there is none, the sum in (6.3) is empty). For i>i_0, (R3) gives |E_i^* cap I| <= 36*2^{-(i-i_0)}int_Iv_i/v_{i_0} <= 72*2^{-(i-i_0)}|I|. Hence
(6.3) sum_{i: r_i<=|I|}|E_i^* cap I|^{1/p}<=C|I|^{1/p}.
Let f_i=b(x_1/r_i)beta_i(x_2). Its frequencies satisfy |xi_1|>=1/r_i, a power of 2, so Delta_kf_i=0 if 2^k<1/r_i. If 2^k>=1/r_i, write Delta_kf_i=2^{-2k}T_k*(-Laplacian f_i), hat T=phi/|xi|^2; so |Delta_kf_i|<=C(2^kr_i)^{-2}N_k*B_i with B_i=(1+|x_1|/r_i)^{-2}1_{E_i^*}(x_2). Clearly ||B_i||_{L^p(B(x,R))}<=C(r_iR^{d-2}|E_i^* cap I_R|)^{1/p} with I_R=[x_2-R,x_2+R], and also <=CR^{d/p}. By Lemma 1(a), sum_{2^{-k}<=r}2^{k/p}||Delta_kF'||_{L^p(B(x,r))} is at most
C sum_{m>=1}2^{-m(M-d)} sum_i sum_{2^k>=max(1/r,1/r_i)}2^{k/p}(2^kr_i)^{-2}||B_i||_{L^p(B(x,2^mr))}.
For r_i<=r the k-sum is <=Cr_i^{-1/p}, and by (6.3) these i give <=C sum_m2^{-m(M-d)}(2^mr)^{(d-2)/p}(2^mr)^{1/p}<=Cr^{(d-1)/p}. For r_i>r the k-sum is <=Cr^{-1/p}(r/r_i)^2, sum_{r_i>r}(r/r_i)^2<=C, and these i give <=C sum_m2^{-m(M-d)}(2^mr)^{d/p}r^{-1/p}<=Cr^{(d-1)/p}. So ||F'||_0<=C. QED

**(G2)** lim_{nu->infty}ell_nu(F')>=3J/4.
Proof. The frequencies of F' satisfy |xi|>=1/r_1>1, so sum_{|j|<=nu}Delta_jF'=sum_{j<=nu}Delta_jF' -> F' uniformly (F' is bounded with bounded gradient). So the limit is int_0^1F'(0,t)w_n(t)dt = sum_iint_0^1beta_iw_n >= sum_iProb(E_i), where Prob is the probability measure w_ndt on [0,1]. By Chebyshev's inequality
Prob(E_i^c) <= sum_{i'<i}Prob(v_i<2^{i-i'}v_{i'}) <= sum_{i'<i}2^{(i-i')/2}int_0^1(v_{i'}/v_i)^{1/2}w_ndt.
With theta_l=2pi 8^lt the integrand is v_{i'} prod_{Li'<l<=Li}(1+delta cos theta_l)^{1/2} prod_{Li<l<=n}(1+delta cos theta_l). From (1+y)^{1/2}<=1+y/2-y^2/8+y^3/16 (y>-1; the fourth derivative of the root is negative) we get, for delta<=1/2,
0<(1+delta cos theta)^{1/2} <= (1-delta^2/32)+(delta/2)cos theta-(delta^2/16)cos 2theta.
By (R2) the integral is <=(1-delta^2/32)^{L(i-i')}<=e^{-2(i-i')}. So Prob(E_i^c)<=sum_{m>=1}(2^{1/2}e^{-2})^m<1/4. QED

### 6.6 Conclusion
Apply (6.1) to this F'. Constants are killed by Delta_j, so ell_nu(F')=ell_nu(Y_1)+ell_nu(R_2Z). By (F1), (F2), (G1), (G2) and n=LJ<=65delta^{-2}J,
3J/4 <= C||Y_1||_infty+C delta(1+delta^2n)||Z||_X <= C_4(1+delta+delta^3n) <= C_4(2+65 delta J),
with C_4 independent of delta and J. Take delta<=1/12 with 65C_4delta<=1/4 and then J>4C_4: this gives J/2<=2C_4, a contradiction. So X does not have the strong form. QED

**Part (4) is TRUE.** (Remark: p<=d was used only for the inclusion of the Sobolev space. So in (2) the hypothesis s>1/p cannot be relaxed to s>=1/p, even for q=1.)

## 7. Quoted textbook facts
Duality BMO=(H^1)^* and boundedness of Riesz transforms (Fefferman-Stein); Hahn-Banach, open mapping theorem, (L^1)^*=L^infty; Young, Hoelder, Bernstein, Poincare inequalities; coarea formula int Per({u>t})dt=||grad u||_1 for u in W^{1,1} (Fleming-Rishel); relative isoperimetric inequality min(|E cap Q|,|Q\E|)^{(d-1)/d}<=C|D1_E|(Q) in cubes; weak (1,1) and L^2 bounds of the maximal function. The identification of Q_s with B^s_{2,2} is taken from the setting. No theorem about the statement itself is used. The approximation scheme H_{j+1}=(1-omega_j)H_j+G_j in Section 4 follows an idea of Bourgain and Brezis, but it is proved here completely.

## 8. Referee's check list
1. Tails. In Section 2 the tails of the Littlewood-Paley kernels are put on F (Lemma 1), never on 1_E; the overlap problem for enlarged cubes is avoided by the 2^d shifted grids. 2. In Section 2 all k in Z occur; small densities (k<0) are summable only because of the exponent d/(d-1)>1 of the isoperimetric inequality. 3. In Section 4 no constant C depends on sigma or n; the loss in (w4) is at most C sigma 2^{sigma/p}, and the gain factor Gamma is at most C sigma 2^{-sigma min(1,s)}. 4. In Section 6 no constant depends on delta, L, J, n. Additive constants are harmless since only Delta_jF is tested. 5. Consistency: for s=1/p the exponent in (4.5) is 0, so the method of Section 4 gives nothing there, in agreement with Section 6. 6. The numerical constants in (R1), (R2), the square root inequality and sum (2^{1/2}e^{-2})^m = 0.2367 were also checked by computer.
