<!-- Blind reconstruction for P046. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-bee74c8a-857c-59d2-b1bb-585adfda779e) that saw only
the statement, not our proof; final message of 11:05 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Statements copied word for word: Tue Dec 22 10:52:27 UTC 2026 (`date -u`), before anything about the proofs was written down (I had already been thinking about the statements for some minutes when I made this copy).
Proofs and checks finished: Tue Dec 22 11:02:58 UTC 2026.

## 0. THE STATEMENTS (word for word)

THE STATEMENTS (they may be true or false; find out which)

Notation. T = R/2 pi Z, normalised Haar measure m on T^d, e_n(x) = e^{i n.x}, R_k = Riesz projection onto n_k >= 0 in the k-th variable, K = R_1 R_2 R_3 on T^3. A(D^d) = closed linear span of {e_n : n in Z_+^d} in C(T^d), Z_+ = {0,1,2,...}. M(A(D^3), l^1) = set of all systems lambda = (lambda_n)_{n in Z_+^3}, lambda_n >= 0, with ||lambda||_M = sup{ sum lambda_n |f^(n)| : f in A(D^3), ||f||_infinity <= 1 } finite. For 0 < c <= 1 let
Lambda_c = { n in Z_+^3 : there are i != j with n_i >= 1, n_j >= 1 and c <= n_i/n_j <= 1/c }
(two of the three coordinates are comparable, the third one is arbitrary).

Statement A. Let 0 < c <= 1, 1 < p < q < infinity, 1/p = theta + (1-theta)/q. There is C = C(p,q,c) such that for every alpha in L^q(T^3) for which K[alpha] has its spectrum in Lambda_c,
   ||K[alpha]||_p <= C ||alpha||_1^theta ||K[alpha]||_q^{1-theta}.
Statement B. Let 0 < c <= 1. There is C = C(c) such that sum_{n in Lambda_c} lambda_n^2 <= C ||lambda||_M^2 for every lambda in M(A(D^3), l^1).
Statement C. Let Sigma_c be the set of n in Z_+^3 with all n_i >= 1 and with n_i/n_j < c or n_i/n_j > 1/c for all i != j. If, for one value of c, every lambda in M(A(D^3), l^1) is square summable on Sigma_c, then M(A(D^3), l^1) is contained in l^2(Z_+^3).

Known background (J. Bourgain, 1980s): for the bidisc, Statement A holds for K = R_1 R_2 on T^2 without any condition on the spectrum, and every lambda in M(A(D^2), l^1) is square summable. For the tridisc without a condition on the spectrum both questions are open as far as I know.

---

## 1. ANSWERS

* Statement A: TRUE as stated.
* Statement B: TRUE as stated.
* Statement C: TRUE as stated.

Nothing has to be changed. Idea: in the cone n_i ~ n_j the product R_iR_j may be replaced by a Mikhlin multiplier S_ij, and S_ij is of weak type (1,1) on T^2 (R_iR_j is not). Then only ONE Riesz projection is left, acting on a function beta of which only a weak-L^1 bound is known. This is handled by an outer function in one variable (Lemma 1).

## 2. CONVENTIONS AND TEXTBOOK THEOREMS

|E| is the normalised measure of E, r' = r/(r-1), <f,g> = int f conj(g), log^+ s = max(0, log s). "Trig polynomial" = trigonometric polynomial. An operator that is bounded on L^r(T) or L^r(T^2) and acts only in some variables of a product space is bounded there with the same norm (Fubini).

(T1) M. Riesz. H = conjugation operator on T, multiplier -i sgn(n), sgn 0 = 0. For 1<r<infinity H is bounded on L^r(T), norm h_r. As R = (I + iH + E_0)/2 with E_0 f = f^(0), R is bounded on L^r(T), norm rho_r, and <Rf,g> = <f,Rg> for f in L^r, g in L^{r'}.

(T2) Kolmogorov. |{|Hf| > v}| <= C ||f||_1 / v on T; hence the same for R (another C).

(T3) Outer functions. Let k in L^infinity(T), k >= 0. Then k + iHk is the a.e. radial limit of h(z) = int (e^{it}+z)/(e^{it}-z) k(t) dm(t), analytic in |z|<1 with Re h >= 0. So Phi = exp(-(k+iHk)) is the boundary function of the bounded analytic function e^{-h}: Phi in H^infinity(T), |Phi| = e^{-k} a.e. If g in H^r(T) (g in L^r, g^(n)=0 for n<0), then Phi g in H^r(T).

(T4) Mikhlin-Hormander on T^2, in the form of Proposition 3 (Section 8). A direct proof is given there, so no transference theorem is needed.

(T5) Khintchine. There is b>0 with E|sum eps_n a_n|^{3/2} >= b (sum |a_n|^2)^{3/4} for finite complex families a_n and independent signs eps_n.

(T6) Hahn-Banach, F. Riesz representation of C(T^3)*, Fejer kernels, Poisson summation, Marcinkiewicz interpolation, Lebesgue differentiation.

## 3. THE LEMMA (one analytic variable, weak-L^1 data)

**LEMMA 1.** Let (Y,mu) be a probability space; R and H act in the variable t of functions of (y,t) on Y x T. Let 1<p<q<infinity, 1/p = theta + (1-theta)/q. There is C_0 = C_0(p,q) such that for every beta in L^infinity(Y x T) and every A>0 with

    |{ |beta| > v }| <= A/v   for all v>0                                  (3.1)

one has ||R beta||_p <= C_0 A^theta ||R beta||_q^{1-theta}.

*Proof.* Put F = R beta, B = ||F||_q; B is finite by (T1) because beta is bounded. If B=0 there is nothing to prove. Let 1/u = 1/p - 1/q. Then 0 < 1/u < 1, so 1<u<infinity, and 1/q + 1/u + 1/p' = 1. Define N>0 by

    N^{1-1/q} = B A^{-1/q}.                                                (3.2)

Let k = log^+(|beta|/N), a bounded function >= 0, and Phi = exp(-(k+iHk)). By (T3), for a.e. y, Phi(y,.) is in H^infinity(T) and |Phi| = e^{-k} = min(1, N/|beta|).

(a) ||1-Phi||_u <= c_u (A/N)^{1/u} with c_u = (1+h_u) Gamma(u+1)^{1/u}. For Re z >= 0, |1-e^{-z}| = |z int_0^1 e^{-sz} ds| <= |z|. Hence |1-Phi| <= |k|+|Hk| and ||1-Phi||_u <= (1+h_u) ||k||_u by (T1). By (3.1)

    ||k||_u^u = int_0^infinity u s^{u-1} |{|beta| > N e^s}| ds <= (A/N) int_0^infinity u s^{u-1} e^{-s} ds = Gamma(u+1) A/N.

(b) ||beta Phi||_p <= (p'A)^{1/p} N^{1-1/p}. For |beta Phi| = min(|beta|,N), and by (3.1) and p>1

    int min(|beta|,N)^p = int_0^N p v^{p-1} |{|beta|>v}| dv <= pA int_0^N v^{p-2} dv = p' A N^{p-1}.

(c) Let G in L^{p'}(Y x T), ||G||_{p'} <= 1, and g = RG. Then ||g||_{p'} <= rho_{p'} and g(y,.) in H^{p'}(T) for a.e. y. As RF = F, <F,G> = <F,g> = <F,(1-Phi)g> + <F,Phi g>. For a.e. y the function (Phi g)(y,.) is in H^{p'}(T) by (T3), so R(Phi g) = Phi g and <F,Phi g> = <R beta,Phi g> = <beta,R(Phi g)> = <beta,Phi g>. Therefore

    <F,G> = <F,(1-Phi)g> + <beta,Phi g>.                                   (3.3)

Holder with exponents q,u,p' and p,p' gives |<F,G>| <= rho_{p'} ( B ||1-Phi||_u + ||beta Phi||_p ). Taking the supremum over G and using (a),(b),

    ||F||_p <= rho_{p'} ( c_u B (A/N)^{1/p-1/q} + (p'A)^{1/p} N^{1-1/p} ).   (3.4)

(d) By (3.2) B = N^{1-1/q} A^{1/q}, so B (A/N)^{1/p-1/q} = A^{1/p} N^{1-1/p}. From 1/p = theta+(1-theta)/q we get 1-1/p = (1-theta)(1-1/q), so N^{1-1/p} = (B A^{-1/q})^{1-theta} and A^{1/p} N^{1-1/p} = A^{1/p-(1-theta)/q} B^{1-theta} = A^theta B^{1-theta}. Hence the Lemma holds with C_0 = rho_{p'} (c_u + (p')^{1/p}). QED

**COROLLARY 2** (bidisc; Bourgain's background theorem, proved here so that Statement C rests on textbook facts only). For 1<p<q<infinity, 1/p = theta+(1-theta)/q and alpha in L^q(T^2): ||R_1R_2 alpha||_p <= C(p,q) ||alpha||_1^theta ||R_1R_2 alpha||_q^{1-theta}.

*Proof.* As in Step 0 of Section 4 we may assume that alpha is a trig polynomial. Then beta = R_1 alpha is bounded. By (T2), for every x_2, |{x_1 : |beta(x_1,x_2)|>v}| <= C ||alpha(.,x_2)||_1 / v; integrating over x_2 gives (3.1) with A = C||alpha||_1. Lemma 1 with Y = T (variable x_1) and t = x_2 gives the claim. QED

## 4. PROOF OF STATEMENT A

**Step 0 (trig polynomials suffice).** Let kappa_L >= 0 be the product Fejer kernel on T^3, ||kappa_L||_1 = 1, and alpha_L = alpha*kappa_L. Then ||alpha_L||_1 <= ||alpha||_1, K[alpha_L] = K[alpha]*kappa_L has its spectrum in that of K[alpha], hence in Lambda_c, ||K[alpha_L]||_q <= ||K[alpha]||_q, and K[alpha_L] -> K[alpha] in L^q, hence in L^p. So it suffices to prove A for trig polynomials with C independent of alpha.

**Step 1 (the operators S_ij).** Take psi in C^infinity(0,infinity), 0<=psi<=1, psi = 1 on [c,1/c], psi = 0 outside [c/2,2/c]. Let sigma(xi_1,xi_2) = psi(xi_1/xi_2) if xi_1>0 and xi_2>0, and sigma = 0 at all other points of R^2. sigma is homogeneous of degree 0 and C^infinity on R^2\{0}, because it vanishes near the two half axes bounding the quadrant. For i<j let S_ij be the multiplier operator on T^3 with symbol sigma(n_i,n_j). By Proposition 3, applied for each fixed value of the third variable and then integrated over it, there are constants s_r, A_sigma depending only on r and c such that

    ||S_ij f||_r <= s_r ||f||_r,  1<r<infinity;                            (4.1)
    |{ |S_ij f| > v }| <= A_sigma ||f||_1 / v,  f trig polynomial, v>0.    (4.2)

Since sigma(n_i,n_j) is nonzero only if n_i>=1 and n_j>=1, S_ij R_i R_j = S_ij; so with {i,j,l} = {1,2,3}

    S_ij K = R_l S_ij.                                                     (4.3)

Moreover sigma(n_i,n_j) = 1 if n_i,n_j >= 1 and c <= n_i/n_j <= 1/c.

**Step 2 (one pair; no condition on the spectrum).** Let alpha be any trig polynomial, F = K[alpha], beta = S_ij alpha. beta is a trig polynomial, hence bounded, and satisfies (3.1) with A = A_sigma ||alpha||_1 by (4.2). By (4.3) S_ij F = R_l beta. Lemma 1 with t = x_l, Y = T^2 (variables x_i,x_j), and (4.1) give, with C_1 = C_0 A_sigma^theta s_q^{1-theta},

    ||S_ij F||_p <= C_0 (A_sigma||alpha||_1)^theta ||S_ij F||_q^{1-theta} <= C_1 ||alpha||_1^theta ||F||_q^{1-theta}.   (4.4)

**Step 3 (recombination; THE ONLY PLACE WHERE "SPECTRUM IN Lambda_c" IS USED).** Let F have its spectrum in Lambda_c. For n in Lambda_c at least one of sigma(n_1,n_2), sigma(n_1,n_3), sigma(n_2,n_3) equals 1. Hence (1-S_12)(1-S_13)(1-S_23)F = 0, that is

    F = S_12 F + (1-S_12) S_13 F + (1-S_12)(1-S_13) S_23 F.                (4.5)

By (4.1) on L^p and (4.4): ||F||_p <= 3 (1+s_p)^2 C_1 ||alpha||_1^theta ||F||_q^{1-theta}. This is Statement A with C = 3(1+s_p)^2 C_1. QED

**Remark (faces).** Let E_i be the projection onto {n_i = 0} (integration over x_i), a contraction on every L^r, 1<=r<=infinity. E_3K[alpha] = R_1R_2(E_3 alpha), so by Corollary 2 ||E_3F||_p <= C||alpha||_1^theta ||F||_q^{1-theta}, likewise for E_1, E_2. If the factors (1-E_1)(1-E_2)(1-E_3) are inserted into the product before (4.5), the same expansion shows that A holds even for spectrum in Lambda_c u {n_1n_2n_3 = 0} = Z_+^3 \ Sigma_c.

## 5. PROOF OF STATEMENT B

Let lambda in M(A(D^3),l^1), E a finite subset of Lambda_c, eps in {-1,1}^E. For f in A(D^3)

    |sum_{n in E} eps_n lambda_n f^(n)| <= sum lambda_n |f^(n)| <= ||lambda||_M ||f||_infinity.

By Hahn-Banach and the Riesz representation theorem there is a complex measure mu on T^3, ||mu|| <= ||lambda||_M, with int e_n dmu = eps_n lambda_n for n in E and = 0 for n in Z_+^3 \ E. Let nu be the image of mu under x -> -x; then nu^(n) = int e_n dmu for all n. Put alpha_L = nu*kappa_L (Fejer kernel as in Step 0). This is a trig polynomial, ||alpha_L||_1 <= ||lambda||_M, and

    K[alpha_L] = sum_{n in E} eps_n lambda_n kappa_L^(n) e_n

has its spectrum in E, a subset of Lambda_c. Apply Statement A with p=3/2, q=2, theta=1/3 (2/3 = 1/3 + (2/3)/2), C_2 = C(3/2,2,c), and let L -> infinity (finite sums, kappa_L^(n) -> 1). With P_eps = sum_{n in E} eps_n lambda_n e_n and s = (sum_{n in E} lambda_n^2)^{1/2} = ||P_eps||_2:

    ||P_eps||_{3/2} <= C_2 ||lambda||_M^{1/3} s^{2/3}   for every eps.      (5.1)

By (T5) with a_n = lambda_n e_n(x), |a_n| = lambda_n, for each x: E_eps |P_eps(x)|^{3/2} >= b s^{3/2}. Integrating in x, E_eps ||P_eps||_{3/2}^{3/2} >= b s^{3/2}, so ||P_eps||_{3/2} >= b^{2/3} s for some eps. With (5.1): b^{2/3} s <= C_2 ||lambda||_M^{1/3} s^{2/3}. As s is finite, s <= C_2^3 b^{-2} ||lambda||_M, i.e.

    sum_{n in E} lambda_n^2 <= C_2^6 b^{-4} ||lambda||_M^2.

The constant does not depend on E; let E increase to Lambda_c. QED

**Bidisc version.** The same proof with Corollary 2 in place of Statement A gives sum_{n in Z_+^2} lambda_n^2 <= C ||lambda||_M^2 for lambda in M(A(D^2),l^1).

## 6. PROOF OF STATEMENT C

Let lambda in M(A(D^3),l^1) and let c be the value for which the hypothesis holds. If all n_i >= 1, then either some pair i != j has c <= n_i/n_j <= 1/c, so n in Lambda_c, or no pair has this property, so n in Sigma_c. Hence

    Z_+^3 = Lambda_c u Sigma_c u {n_1=0} u {n_2=0} u {n_3=0}.

* On Lambda_c lambda is square summable by Statement B.
* On Sigma_c lambda is square summable by hypothesis.
* On {n_3=0}: for f in A(D^2) the function f~(x_1,x_2,x_3) = f(x_1,x_2) is in A(D^3), has the same sup norm, and f~^(n_1,n_2,n_3) = f^(n_1,n_2) if n_3=0 and 0 otherwise. So lambda'_(n_1,n_2) = lambda_(n_1,n_2,0) is in M(A(D^2),l^1) with ||lambda'||_M <= ||lambda||_M, and it is square summable by the bidisc version in Section 5 (= background theorem). The faces {n_1=0}, {n_2=0} are the same by symmetry.

Adding the five sums, lambda is in l^2(Z_+^3). QED

## 7. WHERE THE CONDITION IS USED, AND WHY THIS IS NOT THE FULL TRIDISC

The condition "spectrum in Lambda_c" is used only in line (4.5). Without it, Steps 0-2 and the Remark control all of F = K[alpha] except the part with spectrum in Sigma_c (three coordinates of three different orders of magnitude). That part is not reached, for these reasons.

(i) Lemma 1 needs K = (one Riesz projection) o (operator bounded from L^1 to weak L^1). R_1R_2 is not of weak type (1,1). Take alpha = P_r(x_1)P_r(x_2) (Poisson kernels), d = 1-r. ||alpha||_1 = 1, R_1R_2 alpha = 1/((1-re^{ix_1})(1-re^{ix_2})), and |1-re^{ix}| <= d+|x| <= 2|x| for |x| >= d. So |R_1R_2 alpha| > 1/(4d) on {d<=|x_1|,|x_2|<=1, |x_1x_2|<d}, a set of measure pi^{-2} d (log(1/d) - 1 + d). Hence v|{|R_1R_2 alpha|>v}| >= (log(1/d)-1)/(4 pi^2) for v = 1/(4d), which is unbounded. Since R_1R_2 = S_12 + R_1R_2(1-S_12), S_12 is of weak type (1,1) and {|f+g|>v} is contained in {|f|>v/2} u {|g|>v/2}, the operator R_1R_2(1-S_12) is not of weak type (1,1) either: removing the comparable region does not help.

(ii) beta = R_1 alpha does satisfy (3.1), but then Lemma 1 would be needed with R_2R_3 in place of R, and that version is FALSE for functions of which only (3.1) is known. Take beta(x_2,x_3) = b(x_2-x_3), b(x) = min(1/|x|,M) on [-pi,pi). Only frequencies (n,-n) occur, so R_2R_3 beta = b^(0) = (1+log(pi M))/pi, while (3.1) holds with A = 1/pi. The inequality would give b^(0) <= C_0^{1/theta}/pi for all M, a contradiction. The step that breaks is the outer function. Let E = {x_2-x_3 in I}, I a short arc, beta = eN 1_E. Then (3.1) holds with A = eN|E|, and the proof would need Phi in H^infinity(T^2) with |Phi| <= N/|beta| = 1/e on E and, by (a), ||1-Phi||_u <= const (e|E|)^{1/u}, which tends to 0 with |E|. But the mean of Phi over the translations (x_2+s,x_3+s), s in T, is the constant Phi^(0,0) (only n_2+n_3=0, i.e. n=0, survives), and E is invariant under them. So |Phi^(0,0)| <= 1/e and ||1-Phi||_u >= |1-Phi^(0,0)| >= 1-1/e, however small |E| is. So (a) has no analogue in two analytic variables.

(iii) The constants A_sigma, s_r depend on c; the proof gives no bound uniform in c, so c -> 0 is not allowed.

(i)-(iii) show only that THIS METHOD stops at Sigma_c. They say nothing about whether the full statement for the tridisc is true.

## 8. APPENDIX: THE MULTIPLIER THEOREM USED IN (4.1), (4.2)

**PROPOSITION 3.** Let sigma be C^infinity on R^2\{0} and homogeneous of degree 0, and S_sigma f = sum_{n != 0} sigma(n) f^(n) e_n on T^2. Then |{|S_sigma f|>v}| <= A_sigma ||f||_1/v for trig polynomials f and v>0, and ||S_sigma f||_r <= s_r ||f||_r for 1<r<infinity.

*Proof.* **1. Kernels.** Let chi in C^infinity[0,infinity) be nonincreasing, chi=1 on [0,1], chi=0 on [2,infinity); eta(xi) = chi(|xi|)-chi(2|xi|) >= 0, supported in 1/2<=|xi|<=2; zeta = sigma eta in C_c^infinity(R^2). By homogeneity zeta(2^{-j}xi) = sigma(xi) eta(2^{-j}xi). For n in Z^2\{0}, sum_{j=0}^M eta(2^{-j}n) = chi(2^{-M}|n|)-chi(2|n|) = chi(2^{-M}|n|). So K_M = sum_{j=0}^M sum_n zeta(2^{-j}n) e_n is a trig polynomial with coefficients sigma(n)chi(2^{-M}|n|) for n != 0 and 0 for n=0. T_M f = f*K_M has norm <= ||sigma||_infinity on L^2, and T_M f = S_sigma f if f is a trig polynomial and M is large. Let w(y) = int_{R^2} zeta(xi)e^{i xi.y} dxi, a Schwartz function. By Poisson summation K_M(x) = sum_{nu in Z^2} W_M(x+2 pi nu), W_M(y) = sum_{j=0}^M 2^{2j} w(2^j y).

**2. Hormander condition.** For x in T^2 let |x| be the Euclidean norm of the representative in [-pi,pi)^2; it is the minimum of |x+2 pi nu| over nu. So for h in R^2

    int_{|x|>=2|h|} |K_M(x-h)-K_M(x)| dm(x) <= (2pi)^{-2} int_{y in R^2, |y|>=2|h|} |W_M(y-h)-W_M(y)| dy <= (2pi)^{-2} sum_{j>=0} D(2^j h),
    D(a) = int_{|z|>=2|a|} |w(z-a)-w(z)| dz.

D(a) <= |a| ||grad w||_{L^1(R^2)}, and D(a) <= 2 int_{|z|>=|a|} |w| dz <= C/|a|, since |z-a|>=|a| if |z|>=2|a|. As sum_{j in Z} min(2^j|h|, 1/(2^j|h|)) <= 4, the left side is <= C_H with C_H independent of M and h.

**3. Weak type.** Let f in L^1(T^2), v>0. If v <= ||f||_1 the claim is trivial (|T^2| = 1). Let v > ||f||_1, and let Q_i be the maximal dyadic subsquares of [-pi,pi)^2 with mean of |f| over Q_i > v. T^2 itself is not selected. So the means are <= 4v, sum|Q_i| <= ||f||_1/v, and |f| <= v a.e. outside the union. Let g = f outside the union, g = mean of f on Q_i, b_i = (f - mean)1_{Q_i}. Then |g|<=4v, ||g||_1<=||f||_1, int b_i = 0, sum||b_i||_1 <= 2||f||_1.

Good part: |{|T_M g|>v/2}| <= 4v^{-2}||sigma||_infinity^2 ||g||_2^2 <= 16||sigma||_infinity^2 ||f||_1/v.

Bad part: let c_i, l_i be centre and side of Q_i, Q_i* = {|x-c_i| < sqrt2 l_i}, |Q_i*| <= 2pi|Q_i|. For x outside Q_i* and y in Q_i, |y-c_i| <= l_i/sqrt2, so |x-c_i| >= 2|y-c_i|. As int b_i = 0, T_M b_i(x) = int b_i(y)[K_M(x-y)-K_M(x-c_i)] dm(y), and step 2 with h = y-c_i gives int_{T^2\Q_i*}|T_M b_i| dm <= C_H||b_i||_1.

Together |{|T_M f|>v}| <= (16||sigma||_infinity^2 + 2pi + 4C_H) ||f||_1/v, uniformly in M. For trig polynomials let M be large.

**4. L^r.** By step 3, the L^2 bound and Marcinkiewicz interpolation T_M is bounded on L^r, 1<r<=2, uniformly in M. The adjoint of T_M belongs to conj(sigma), so duality gives 2<=r<infinity. M -> infinity gives the claim for trig polynomials, and density for L^r. QED

## 9. SECOND READING AS A HOSTILE REFEREE

1. *Exponents.* 1/q+1/u+1/p'=1. u=pq/(q-p) is in (1,infinity), needed for M. Riesz in (a). p>1 is needed in (b) (int_0^N v^{p-2} dv) and for R on L^{p'}. Powers of A, B in (d) recomputed; scaling test A -> tA, B -> tB is consistent (theta+(1-theta)=1).
2. *Boundedness of beta* is used only qualitatively (k bounded, Phi defined, integrals finite). ||beta||_infinity enters no constant. In Section 4 beta = S_ij alpha is a trig polynomial, so the hypothesis holds.
3. *Phi g is analytic in t only.* Correct and sufficient: in (3.3) only the projection R in the variable t is moved. Phi depends on y in a merely measurable way, which is harmless because Y carries no analyticity.
4. *Duality in (3.3)*: F in L^q, Phi g in L^{p'}, p'>q'; beta bounded; all pairings are absolutely convergent, and <R beta,Phi g> = <beta,R(Phi g)> is used for a.e. fixed y.
5. *(4.3)*: true also for n_l = 0 and for n_i = 0 or n_j = 0 (there sigma = 0). The third coordinate is really arbitrary.
6. *(4.2) on T^3*: weak type is integrated over the third variable: int A_sigma||alpha(.,x_l)||_1/v dx_l = A_sigma||alpha||_1/v. No weak-L^1 triangle inequality is used.
7. *Order of operations in (4.5)*: Lemma 1 is applied to S_13F and S_23F, where beta = S_13 alpha, S_23 alpha comes directly from alpha. The factors (1-S_12), (1-S_12)(1-S_13) are applied afterwards and only on L^p, p>1. No L^1 or weak-L^1 bound for products such as (1-S_12)S_13 is claimed.
8. *c=1*: [c,1/c]={1}, psi(1)=1, support in [1/2,2]; nothing changes.
9. *Statement B*: A is applied to trig polynomials with ||alpha_L||_1 <= ||lambda||_M; the reflection x -> -x is needed because the functional gives int e_n dmu, not int e_{-n} dmu. Division by s^{2/3} is legitimate since E is finite. lambda_n >= 0 is used only for |sum eps_n lambda_n f^(n)| <= sum lambda_n|f^(n)|.
10. *Statement C*: the union in Section 6 was checked: complement of Sigma_c among {all n_i>=1} is exactly Lambda_c n {all n_i>=1}.
11. *Does the proof prove too much?* No: see Section 7. The version of Lemma 1 for two Riesz projections is false, and R_1R_2 is not of weak type, so neither way to include Sigma_c is open.
12. *Numerical sanity checks* (not part of the proof; numpy). Identity (3.3) for a fixed smooth beta (sums of Poisson kernels) on 16 x T: relative error 1.6e-7 (grid 2^10) falling to 2.6e-16 (grid 2^18) for p=1.5, q=2, and similarly for p=1.2, q=3. In 144 random samples on a grid of 2^13 points (a), (b), (c) always held (36 of them, all with p=1.1, q=1.3, are trivial because N >= max|beta|); there (3.3) had relative errors up to 2e-2 for rough beta. This is aliasing of Phi: for four fixed step functions beta the error falls from 2.6e-3 (grid 2^12) to 2.9e-5 (grid 2^19), p=1.5, q=2. Largest ratio ||F||_p/(A^theta B^{1-theta}) seen: 1.8, 4.6, 5.0 for (p,q) = (1.5,2), (1.2,3), (1.1,1.3), against C_0 = 18.8, 14.6, 98.2. (4.5): the symbol identity holds on Lambda_c up to 2.2e-16 on a 48^3 frequency grid for c = 1, 1/2, 1/5. Weak norm of the kernel of S_12 (c=1/2), smoothly truncated, for n = 64, 256, 1024, 2048: 0.561, 0.548, 0.547, 0.546 (bounded); of R_1R_2: 0.651, 0.781, 0.914, 0.983 (logarithmic growth). Example (ii) of Section 7: b^(0) = 1.416, 2.149, 2.881 for M = 10, 100, 1000 with weak norm about 0.32.

Conditions of work: no file of the repository opened, no git command, no web search, no sub-agents, no hints asked, nothing committed or posted. M. Riesz, Kolmogorov, outer functions, Khintchine and the items in (T6) are quoted; everything else is proved above.

## 10. VERDICTS

A: RECONSTRUCTED (true as stated; complete proof in Sections 3, 4, 8)
B: RECONSTRUCTED (true as stated; complete proof in Section 5 from A)
C: RECONSTRUCTED (true as stated; complete proof in Section 6 from B and the bidisc case, which is also proved, Corollary 2)
