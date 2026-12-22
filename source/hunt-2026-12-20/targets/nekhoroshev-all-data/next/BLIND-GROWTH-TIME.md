<!-- Blind reconstruction: growth of Sobolev norms on the circle in polynomial time (P151, bound for the time).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-36dbb45c-8f10-52eb-b183-0059e1f91d22) that saw only the statement (no hint), not our proof; last part sent 18:13 UTC, 22 December 2026;
4 part(s), joined here without changes by the coordinator. No human has checked this text. -->

TASK 2 (time polynomial in A): VERDICT = RECONSTRUCTED. The STATEMENT and the COROLLARY are proved for all sigma > 3, for odd and for even data, with b = (280 sigma - 6)/(sigma - 3). No known gap. Rules kept (no repository, no search for the statement, no git, no other agents).
Mechanism in short: (1) new coordinates in which the chain variety is parametrized by POLYNOMIALS, so the common denominator of the frequencies is ~J^{35} (counting of zeros on a grid + Gallagher's larger sieve), J ~ A^{2/(sigma-3)}; (2) a perturbed version of the virial argument, with an error that costs only J^3 and not e^{cJ}; (3) no Gronwall for the external modes: in the l^2 energy of the external modes the resonances with two external modes on opposite sides are a Hermitian form and cancel; those with two external modes on the same side are excluded by one more generic condition ((e) in Lemma F), a statement on discriminants which are not squares; those with >= 3 external modes are small by the conservation of the H^1 norm.
Complete text of BLIND-T.md in 4 parts. "BLIND n.m" = my text of task 1. PART 1 of 4 (Sections 0, 1, 2, 3.1):

# BLIND-T.md

Started: Tuesday, 22 December 2026, 17:38 UTC (`date -u`); complete and refereed 18:15 UTC.
Rules followed: repository not opened, no web search for the statement, no git, no other agents. "BLIND n.m" refers to my own text BLIND.md.

## 0. The statement, word for word

SETTING. The circle T = R/2πZ, i u_t + u_xx = φ(|u|^2) u, φ real analytic near 0 (on a neighbourhood of [0,∞) or near 0, as you need for small solutions), φ(0) = φ'(0) = 0, φ''(0) ≠ 0 (for example ±|u|^4 u). ||.|| = norm of H^σ(T).

STATEMENT. For every σ > 3 there is a number b = b(σ), and for every such φ a constant C = C(φ,σ), such that for all 0 < δ <= 1 and all A >= 1 there are a trigonometric polynomial u_0 and a time 0 < T <= C A^b δ^{-4} such that the solution u with u(0) = u_0 is global (smooth), ||u_0||_{H^σ} <= δ and ||u(T)||_{H^σ} >= A δ. The function u_0 can be chosen odd; it can also be chosen even.
(So the time is polynomial in A for fixed δ; the value of b does not matter, but say which b you get.)
COROLLARY. Let Σ(δ,T) be the supremum of ||u(t)||_{H^σ} over 0 <= t <= T and over all global smooth solutions with ||u(0)||_{H^σ} <= δ. Then Σ(δ,T) >= δ(δ^4 T/C)^{1/b} for 0 < δ <= 1 and T >= C δ^{-4}.

TASK. (1) Save the statement word for word with the time. (2) First check whether it could be false. (3) Prove it completely; if it resists, prove the strongest version you can (for example T <= C exp(A^c) δ^{-4}) and say exactly what is missing. (4) Reread as a hostile referee: all constants that depend on the number of resonances; the choice of the frequencies and their size; all resonances that involve modes outside of your family; the error of the reduction in the longer time; odd and even data.
Verdict: RECONSTRUCTED | PARTLY RECONSTRUCTED (what) | FAILED (where) | STATEMENT FALSE.

---

## 1. Could the statement be false?

* For fixed delta the known upper bounds for ||u(t)||_{H^sigma} are polynomial in t. A lower bound Sigma(delta,T) >= c T^{1/b} is compatible with them if b is large enough.
* What was not polynomial in A in BLIND. (1) The common denominator D_0 of the frequencies: the J denominators al_j - k_j in BLIND (3.1) were independent, so D_0 could be as large as e^{cJ log J}, and J is a power of A. For fixed delta the amplitude rho is ~ D_0^{-sigma} and T ~ rho^{-4}. (2) The Gronwall factor exp(80|g|K_1^4 t_1) ~ exp(cJ^5) in Proposition N.
* Is a factor e^{cJ} unavoidable? In the time unit rho^{-4} the transport takes the time ~J and the resonant coupling is ~1, so an exponential instability of the resonant system near the chain solution would be fatal: the relative error rho^2 is only a power of 1/A. Internal modes (n in D L): the intensities satisfy almost exact laws, and the transport was proved by a virial identity, which tolerates errors; so nothing is lost there. External modes (n not in D L), to first order: i e_n' = SUM T_{nm} e_m + SUM S_{nm} conj(e_m). T is Hermitian, hence harmless. S comes from resonances {n,m,y} <-> {x1,x2,x3} with two external modes on the SAME side; such terms can produce real exponential growth (parametric instability) unless the phases detune it. I do not want to discuss this, so I choose the frequencies such that S = 0; this holds if certain numbers 2h-s^2 (the discriminants DD in (3.4)) are not squares. This is a generic condition on the frequencies ((e) below). It does not follow from the closedness of L: for example L = +-{16,24,29,17,22,30} is closed and has only the trivial and the chain resonances, but -30-30-16 = -24-18-34 with equal sums of squares, and 18, 34 are external.
So I see no obstruction. I believe that the statement is true, and here is a complete proof, with
   b = (280 sigma - 6)/(sigma - 3).

## 2. Three lemmas, and the proof of the statement

Notation as in BLIND: g = phi''(0)/2 != 0, phi(y) = g y^2 + SUM_{k>=3} phi_k y^k for |y| < r_0. ||.||_1, ||.||_2 are the norms of l^1(Z), l^2(Z). For a finite set L of rational numbers and z in C^L let RS_l(z) be the right side of BLIND (2.1) (with z in place of a), so that (RS_L) is i a_l' = RS_l(a). E(a) = SUM_{l in L} |l|^{2 sigma}|a_l|^2. "External" means: not in L (or not in D L).

LEMMA F (frequencies of polynomial size). There is an absolute constant C_F such that for every real B >= 1 and every integer J >= 4(1+B)^2 there are rational numbers n_0,...,n_J, p_{ji} (0 <= j < J, 1 <= i <= 4) and an integer D_0 with J^{35} <= D_0 <= C_F J^{35} with the following properties. Let L = {+-n_j, +-p_{ji}} and q = 2(1+B)/J^{1/2}.
 (a) |n_j - (1+jB/J)| <= 1/4, |p_{ji}| <= q, and D_0 L in Z.
 (b), (c), (d) as in BLIND Lemma 1: the 10J+2 numbers +-n_j, +-p_{ji} are different (and not 0); n_j+p_{j1}+p_{j2} = n_{j+1}+p_{j3}+p_{j4}, and the same for the squares; if x1,x2,x3,y1,y2 in L, S in R, x1+x2+x3 = y1+y2+S and x1^2+x2^2+x3^2 = y1^2+y2^2+S^2, then S in L, and the relation is trivial or a chain relation.
 (e) If x1,x2,x3,y in L, n,m in Q, x1+x2+x3 = y+n+m and x1^2+x2^2+x3^2 = y^2+n^2+m^2, then n,m in L.

LEMMA V (perturbed virial argument). Let L be as in Lemma F, J >= 20, 0 < mu <= 1/(200 J^2), theta = 1 or -1, 0 < eps <= mu/(100 J^8), t_1 = J/(52|g|), 0 < t_2 <= t_1. Let a(0) be the data BLIND (4.6). Let z_l, l in L, be C^1 functions on [0,t_2] with z_{-l} = theta z_l, |z_l| <= 2 and
   i z_l' = RS_l(z) + r_l,   |r_l| <= |g| eps on [0,t_2],   |z_l(0) - a_l(0)| <= eps.                       (2.1)
Then |z_l| <= 3/2 on [0,t_2]. If t_2 = t_1, then SUM_{J/12 <= j <= J} |z_{n_j}(t_1)|^2 >= mu/10.

LEMMA E (reduction, for the long time). There is c_2 in (0,1), which depends only on phi, such that the following holds. Let B >= 1, J >= max(20, 4(1+B)^2), L as in Lemma F, D >= 1 an integer with D L in Z, 0 < mu <= 1/(200 J^2), theta = 1 or -1, a(0) the data BLIND (4.6), and
   0 < rho,   rho^2 <= c_2 mu J^{-16} D^{-2}.                                                               (2.2)
Then the solution u of (NLS) with u(0) = rho SUM_{l in L} a_l(0) e^{iDlx} is global and smooth, u(t,-x) = theta u(t,x), and at the time T = rho^{-4} J/(52|g|)
   SUM_{J/12 <= j <= J} |u_{D n_j}(T)|^2 >= rho^2 mu/12.

PROOF OF THE STATEMENT from Lemmas F and E. Given phi, sigma > 3, theta, 0 < delta <= 1, A >= 1. Choose in this order:
 1. B = 12 (12 * 2^sigma (1+4^sigma) A^2)^{1/(2 sigma)} >= 12.
 2. J = the smallest integer with J >= J_0 := max(20, 1/c_2) and J^{sigma-3} >= 800 (2+2B)^{2 sigma}. Since 2 sigma/(sigma-3) > 2, this gives J >= (2+2B)^2 = 4(1+B)^2.
 3. q = 2(1+B)/J^{1/2}, mu = 4J q^{2 sigma} = 4(2+2B)^{2 sigma} J^{1-sigma}. By 2., J^2 mu <= 1/200. Also mu >= J^{1-sigma}.
 4. L and D_0 from Lemma F, D = D_0; a(0) from BLIND (4.6) with this mu and theta.
 5. rho > 0 with 2^{sigma+1} (1+4^sigma) D^{2 sigma} rho^2 mu = delta^2.
(2.2) holds: rho^2 <= D^{-2 sigma} mu^{-1}, so it suffices that D^{2 sigma-2} >= c_2^{-1} J^{16} mu^{-2}. Now mu^{-2} <= J^{2 sigma-2} and D >= J^{35}, and 70(sigma-1) - 16 - 2(sigma-1) = 68(sigma-1) - 16 >= 120, and J^{120} >= J >= 1/c_2.
Initial norm: D l is a non-zero integer for l in L, so 1+D^2l^2 <= 2D^2l^2. As in BLIND Section 6, n_0, n_1 in (0,2] and |p_{ji}| <= q give E(a(0)) <= 2[(mu/2)(4^sigma+4^sigma) + 4J q^{2 sigma}] = 2mu(1+4^sigma). So ||u(0)||_{H^sigma}^2 <= rho^2 2^sigma D^{2 sigma} * 2mu(1+4^sigma) = delta^2.
Final norm: for j >= J/12, n_j >= 1+jB/J-1/4 >= B/12. By Lemma E and by u_{-n} = theta u_n,
   ||u(T)||_{H^sigma}^2 >= 2 SUM_{j >= J/12} (D n_j)^{2 sigma} |u_{D n_j}(T)|^2 >= 2 D^{2 sigma} (B/12)^{2 sigma} rho^2 mu/12 = delta^2 (B/12)^{2 sigma} / (12 * 2^sigma (1+4^sigma)) = A^2 delta^2.
Time: rho^{-4} = delta^{-4} (2^{sigma+1}(1+4^sigma))^2 D^{4 sigma} mu^2, so with D <= C_F J^{35}, mu <= J^{-2}
   0 < T = rho^{-4} J/(52|g|) <= C(phi,sigma) delta^{-4} J^{140 sigma} J^{-4} J = C(phi,sigma) J^{140 sigma-3} delta^{-4}.
By the choice of B and J, J <= 1 + J_0 + (800(2+2B)^{2 sigma})^{1/(sigma-3)} <= C(phi,sigma) A^{2/(sigma-3)}. So T <= C(phi,sigma) A^b delta^{-4} with b = 2(140 sigma-3)/(sigma-3) = (280 sigma-6)/(sigma-3), which depends only on sigma. u(0) is a trigonometric polynomial, even for theta = 1 and odd for theta = -1. QED

PROOF OF THE COROLLARY. Let C be the constant of the statement, 0 < delta <= 1, T >= C delta^{-4}, A = (delta^4 T/C)^{1/b} >= 1. The statement gives a global smooth solution with ||u(0)||_{H^sigma} <= delta and a time 0 < T' <= C A^b delta^{-4} = T with ||u(T')||_{H^sigma} >= A delta. So Sigma(delta,T) >= A delta. QED

It remains to prove Lemma F (Section 3), Lemma V (Section 4) and Lemma E (Section 5).

## 3. Proof of Lemma F

### 3.1 A polynomial parametrization of the chain relations

Let theta_ = (n_0,...,n_J; be_0,...,be_{J-1}; sl_0,...,sl_{J-1}) in R^{3J+1}, k_j = n_{j+1}-n_j, s_j = n_j+n_{j+1}, and
   p_{j1} = n_{j+1} + be_j (sl_j+1)/2,     p_{j2} = (s_j + (k_j+be_j) sl_j - be_j)/2,
   p_{j3} = n_j + be_j (sl_j-1)/2,         p_{j4} = (s_j + (k_j+be_j) sl_j + be_j)/2.                        (3.1)
Then p_{j1}-p_{j3} = k_j+be_j, p_{j1}+p_{j3} = s_j+be_j sl_j, p_{j4}-p_{j2} = be_j, p_{j4}+p_{j2} = s_j+(k_j+be_j)sl_j. So p_{j1}+p_{j2}-p_{j3}-p_{j4} = k_j and p_{j1}^2+p_{j2}^2-p_{j3}^2-p_{j4}^2 = (k_j+be_j)(s_j+be_j sl_j) - be_j(s_j+(k_j+be_j)sl_j) = k_j s_j = n_{j+1}^2-n_j^2. This is (c), for all theta_.
(3.1) is BLIND (3.1) in new coordinates: al_j = k_j+be_j, ga_j = s_j+be_j sl_j; conversely be_j = al_j-k_j, sl_j = (ga_j-s_j)/(al_j-k_j). So KK := Q(theta_) = Q(n,al,ga) (all n_j, al_j, ga_j), and a polynomial in the n_j, p_{ji} vanishes identically in theta_ if and only if it vanishes identically on the set O of BLIND. The gain: the p_{ji} are now polynomials in theta_, of total degree 2 and of degree <= 1 in each single variable, with the only denominator 2.
SYM is the set of the 10J+2 formal symbols +-n_j, +-p_{ji}; each symbol is also an element of KK. "Group j" is the set of the symbols +-p_{j1},...,+-p_{j4}. From BLIND, Lemma 1, Steps 1 and 2, I quote:
 (3.2) for different P,P' in SYM the polynomials P and P-P' are not 0;
 (3.3) if x1,x2,x3,y1,y2 in SYM and F = x1^2+x2^2+x3^2-y1^2-y2^2-(x1+x2+x3-y1-y2)^2 = 0 in KK, then x1+x2+x3-y1-y2 is a symbol y3, and {x1,x2,x3}, {y1,y2,y3} are as in "trivial" or as in "chain".

[END OF PART 1 of 4]

BLIND-T.md, PART 2 of 4 (Sections 3.2, 3.3):

### 3.2 Which discriminants are identically squares

For elements x1,x2,x3,y of a field put
   DD(x1,x2,x3;y) = 2(x1^2+x2^2+x3^2-y^2) - (x1+x2+x3-y)^2
                  = x1^2+x2^2+x3^2-3y^2 - 2(x1x2+x1x3+x2x3) + 2y(x1+x2+x3).                                 (3.4)
If n+m = x1+x2+x3-y and n^2+m^2 = x1^2+x2^2+x3^2-y^2, then DD = (n-m)^2.                                    (3.5)
A 4-tuple (x1,x2,x3;y) of symbols is called TRIVIAL if y in {x1,x2,x3}, and CHAIN if for some j and some sign tau {x1,x2,x3} is one of the two multisets {tau n_j,tau p_{j1},tau p_{j2}}, {tau n_{j+1},tau p_{j3},tau p_{j4}} and y is an element of the other one.

CLAIM 0. Let e_1,...,e_r be independent variables, E = {0,+-e_1,...,+-e_r}, X1,X2,X3,Y in E. If DD(X1,X2,X3;Y) is a square in Q(e_1,...,e_r), then Y in {X1,X2,X3}.
Proof. DD is a polynomial, homogeneous of degree 2, so its square root W is 0 or a polynomial, homogeneous of degree 1. Then N = (X1+X2+X3-Y+W)/2 and M = (X1+X2+X3-Y-W)/2 are linear forms with rational coefficients, and
   X1+X2+X3 = Y+N+M,   X1^2+X2^2+X3^2 = Y^2+N^2+M^2.                                                         (3.6)
Write X1i,... for the coefficients of e_i. X1i,X2i,X3i,Yi are in {0,1,-1}. Put s = X1i+X2i+X3i-Yi, h = X1i^2+X2i^2+X3i^2-Yi^2 in {-1,0,1,2,3}. The coefficients of e_i, e_i^2 in (3.6) give Ni+Mi = s, Ni^2+Mi^2 = h, so (Ni-Mi)^2 = 2h-s^2. h = -1 is impossible, and so is h = 3, because 3 is not a sum of two rational squares. Moreover s = h mod 2. If h = 0, then Ni = Mi = 0. If h = 1, then s is odd and s^2 <= 2, so s = +-1 and {Ni,Mi} = {s,0}. If h = 2, then s is even and s^2 <= 4, so {Ni,Mi} = {1,-1} or Ni = Mi = +-1. So Ni, Mi are in {0,1,-1}, and the multisets {X1i,X2i,X3i} and {Yi,Ni,Mi} have the same sum and the same sum of squares; since all entries are in {0,1,-1}, they are equal.
Suppose Ni != 0 and Nk != 0 with i != k. X1^2+X2^2+X3^2-Y^2 has no term e_i e_k, so Ni Nk + Mi Mk = 0, and Mi, Mk != 0. By the equality of the multisets at least two of X1,X2,X3 contain e_i and at least two contain e_k. But each of them contains at most one variable; a contradiction. So N in E, and in the same way M in E. For each i the elements +e_i and -e_i occur in {X1,X2,X3} as often as in {Y,N,M}. So these multisets are equal, and Y in {X1,X2,X3}. QED

FIELDS. (3.7) Let j be fixed, i != i' in {1,2,3,4}, KK_j = Q(n_j,n_{j+1},al_j,ga_j) = Q(n_j,n_{j+1},p_{j1},...,p_{j4}).
   If {i,i'} is not {1,2} and not {3,4}, then KK_j = Q(n_j,n_{j+1},p_{ji},p_{ji'}).
   If {i,i'} = {1,2}, then KK_j = Q(n_j,n_{j+1},p_{j1},p_{j2})(Del_j^{1/2}) with Del_j = DD(n_j,p_{j1},p_{j2};n_{j+1}).
   If {i,i'} = {3,4}, then KK_j = Q(n_j,n_{j+1},p_{j3},p_{j4})(Del_j^{1/2}) with Del_j = DD(n_{j+1},p_{j3},p_{j4};n_j).
Proof. (c) says (p_{j1}-p_{j3}) + (p_{j2}-p_{j4}) = k_j and (p_{j1}-p_{j3})(p_{j1}+p_{j3}) + (p_{j2}-p_{j4})(p_{j2}+p_{j4}) = k_j s_j. If p_{j1}, p_{j3} are given, this determines first p_{j2}-p_{j4} (which is not 0 in KK_j) and then p_{j2}+p_{j4}, rationally. In the same way for given p_{j2}, p_{j4}. (c) is symmetric in p_{j3}, p_{j4}, so the same holds for the pairs {1,4}, {2,3}. If p_{j1}, p_{j2} are given, (c) gives p_{j3}+p_{j4} = n_j+p_{j1}+p_{j2}-n_{j+1} and p_{j3}^2+p_{j4}^2 = n_j^2+p_{j1}^2+p_{j2}^2-n_{j+1}^2, so by (3.5) (p_{j3}-p_{j4})^2 = Del_j. The last case is the same with the two sides exchanged. QED
(3.8) Choose for each j a pair PI_j of two different elements of {p_{j1},...,p_{j4}}. By (3.7) KK is algebraic over K' := Q(n_0,...,n_J, all PI_j). KK has transcendence degree 3J+1 over Q, and K' is generated by 3J+1 elements. So these elements are algebraically independent, K' is a field of rational functions in them, and KK = K'(Del_j^{1/2}: j in JJ), where JJ is the set of the j with PI_j = {p_{j1},p_{j2}} or {p_{j3},p_{j4}}.
(3.9) Each Del_j, j in JJ, is an irreducible polynomial in the generators of K'. Indeed it is the quadratic form (3.4) in four independent variables; for y = 0 its matrix has rows (1,-1,-1), (-1,1,-1), (-1,-1,1) and determinant -4, so the form has rank >= 3; a product of two linear forms has rank <= 2. For different j the Del_j are not proportional, since they contain different variables p.
(3.10) If f in K', f != 0, is a square in KK, then f * PROD_{j in I} Del_j is a square in K' for some subset I of JJ. (Induction over the number of roots: if f = (v+wR)^2 with R^2 = Del, v,w in K'', R not in K'', then vw = 0, so f = v^2 or f Del = (w Del)^2.)

CLAIM E. Let x1,x2,x3,y in SYM. If DD(x1,x2,x3;y) is a square in KK, then (x1,x2,x3;y) is trivial or chain.
Proof. Case A: for each j at most two different p_{ji} occur (with some sign) among x1,x2,x3,y. Choose the pairs PI_j such that they contain all these p_{ji}. Then x1,x2,x3,y are, up to signs, generators of K', and f := DD(x1,x2,x3;y) is a polynomial of degree 2 in them, or 0. If f is a square in K' (in particular if f = 0), then the 4-tuple is trivial by Claim 0. Otherwise, by (3.10), f PROD_{j in I} Del_j is a square in K' with I not empty. By (3.9) and unique factorization each Del_j, j in I, divides f. The degree of f is 2, so I = {j} and f = c Del_j with c in Q, and c is a square in Q. Say PI_j = {p_{j1},p_{j2}} (for {p_{j3},p_{j4}} exchange the two sides of the relation). Del_j contains the squares of the four variables n_j,p_{j1},p_{j2},n_{j+1} with the coefficients 1,1,1,-3. So x1,x2,x3,y are, up to signs and order, exactly these four variables. The variable of y has the coefficient -3 in f, so -3 = c or -3 = -3c. c is a square, so c = 1 and y = tau n_{j+1} for a sign tau. The variables of x1,x2,x3 are n_j,p_{j1},p_{j2}, and the mixed terms with n_{j+1}, which have the coefficient +2 in Del_j, show that all these signs are tau too. So the 4-tuple is chain.
Case B: at least three different p_{ji} with the same j occur among x1,x2,x3,y. Let a,b be independent variables, and define two maps lam, lam' from SYM to {0,+-a,+-b}, compatible with signs: lam(p_{j1}) = lam(p_{j3}) = a, lam(p_{j2}) = lam(p_{j4}) = b; lam'(p_{j1}) = lam'(p_{j4}) = a, lam'(p_{j2}) = lam'(p_{j3}) = b; all symbols outside group j go to 0.
 (B1) If DD(x1,x2,x3;y) is a square in KK, then DD(lam x1,lam x2,lam x3;lam y) and DD(lam' x1,lam' x2,lam' x3;lam' y) are squares in Q(a,b).
 Proof. Let K1 = Q(all n, all al, all ga_i with i != j), so KK = K1(ga_j). By BLIND (3.1) each symbol is a polynomial of degree <= 1 in ga_j over K1, and the coefficient of ga_j is (1/2) lam(.) evaluated at a = 1, b = x := al_j/(al_j-k_j). So DD(x1,x2,x3;y) is a polynomial in ga_j of degree <= 2, and the coefficient of ga_j^2 is G(x)/4 with G(b) := DD(lam x1,lam x2,lam x3;lam y) at a = 1. If DD(x1,x2,x3;y) = W^2 with W in KK, then W is a polynomial of degree <= 1 in ga_j over K1, so G(x) is a square in K1. Since al_j = x k_j/(x-1), K1 = Q(x)(all n, al_i and ga_i with i != j) is a purely transcendental extension of Q(x), and Q(x) is algebraically closed in it. So G(x) is a square in Q(x), hence in Q[x], and by homogeneity DD(lam x1,...) = a^2 G(b/a) is a square in Q[a,b]. For lam': by (3.7), (3.9) KK is a quadratic extension of K1' = Q(all n, p_{j1}, p_{j2}, al_i and ga_i with i != j), generated by p_{j3}-p_{j4}, and p_{j3}+p_{j4} in K1'. So there is an automorphism iota of KK which fixes K1' and exchanges p_{j3} and p_{j4}. DD(iota x1,iota x2,iota x3;iota y) = iota(DD(x1,x2,x3;y)) is a square, and lam(iota .) = lam'(.).
 (B2) By (B1) and Claim 0: lam y in {lam x1,lam x2,lam x3} and lam' y in {lam' x1,lam' x2,lam' x3}. Suppose that the 4-tuple is not trivial. If y is not in group j, then lam y = 0, so one of the x's is not in group j, and at most two different p_{ji} occur: a contradiction. So y is in group j. DD does not change if all signs are changed, so let y = p_{ji}. Let i = 1. lam y = a, so p_{j1} or p_{j3} is in {x1,x2,x3}; it is not y = p_{j1}, so p_{j3} is in {x1,x2,x3}. In the same way lam' gives p_{j4} in {x1,x2,x3}. So {x1,x2,x3} = {p_{j3},p_{j4},z} with a symbol z. By (c), p_{j3}+p_{j4}-p_{j1} = n_j+p_{j2}-n_{j+1}, and the same for the squares. DD depends only on x1+x2+x3-y and x1^2+x2^2+x3^2-y^2, so
   DD(p_{j3},p_{j4},z;p_{j1}) = DD(n_j,p_{j2},z;n_{j+1}) in KK.
 In the 4-tuple (n_j,p_{j2},z;n_{j+1}) at most two different elements of each group occur, so Case A applies: it is trivial or chain. If it is trivial, then z = n_{j+1}, and the original 4-tuple ({n_{j+1},p_{j3},p_{j4}}; p_{j1}) is chain. If it is chain, then {n_j,p_{j2},z} is one side of a chain relation; the only one that contains +n_j and +p_{j2} is {n_j,p_{j1},p_{j2}}; so z = p_{j1} = y, and the original 4-tuple is trivial, against the assumption. The cases i = 2,3,4 are the same: for i = 2 exchange p_{j1} and p_{j2}; for i = 3 (4) we get {x1,x2,x3} = {p_{j1},p_{j2},z} and DD(p_{j1},p_{j2},z;p_{j3}) = DD(n_{j+1},p_{j4},z;n_j) (exchange p_{j3} and p_{j4} for i = 4). QED

### 3.3 How often is a polynomial a perfect square?

LEMMA S. There is an absolute constant N_0 such that for N >= N_0 the following holds. Let f(t) = alpha t^2 + beta t + gamma with integers alpha, beta, gamma, Delta = beta^2-4 alpha gamma != 0 and log|Delta| <= N^{1/20}. Then among N consecutive integers t there are at most N^{3/4} for which f(t) is the square of an integer.
Proof (Gallagher's larger sieve). Let TT be the set of these t, and let p be a prime, 3 <= p <= N^{3/4}, p not dividing Delta. The number of (t,r) mod p with r^2 = f(t) is <= p+1: if p does not divide alpha, this is the conic (2 alpha t+beta)^2 - 4 alpha r^2 = Delta with p-1 or p+1 points; if p divides alpha, then p does not divide beta, and there are p points. Each t mod p such that f(t) is a square mod p and not 0 gives two of these points, and f has at most two zeros mod p. So TT lies in at most (p+3)/2 residue classes mod p, and by Cauchy-Schwarz #{(t,t') in TT^2: p | t-t'} >= 2|TT|^2/(p+3). Multiply by log p and sum over these p. For t != t' the sum of log p over the primes p | t-t' is <= log|t-t'| <= log N. So
   |TT|^2 SUM_p 2 log p/(p+3) <= |TT| SUM_{p <= N^{3/4}} log p + |TT|^2 log N.
By Chebyshev and Mertens SUM_{p<=x} log p <= 2x and SUM_{p<=x} (log p)/p = log x + O(1); SUM_p (log p)/p^2 converges; and the sum of (log p)/p over the p | Delta is at most SUM_{p<=z} (log p)/p + z^{-1} log|Delta| <= log z + O(1) with z = max(2,log|Delta|) <= max(2,N^{1/20}). So SUM_p 2 log p/(p+3) >= 2(3/4)log N - 2(1/20)log N - O(1) = 1.4 log N - O(1), and |TT| (0.4 log N - O(1)) <= 2N^{3/4}. For large N this gives |TT| <= N^{3/4}. QED

LEMMA Q. Let f be a polynomial in t_1,...,t_k with integer coefficients, of degree <= 2 in each variable and of total degree <= 4, which is not a square in Q(t_1,...,t_k). Let N >= max(N_0,16), and let BB be a product of k sets of N consecutive integers. For each i write f = alpha_i t_i^2 + beta_i t_i + gamma_i with alpha_i, beta_i, gamma_i independent of t_i, and suppose that Delta_i = beta_i^2-4 alpha_i gamma_i satisfies log|Delta_i| <= N^{1/20} at each point of BB where Delta_i != 0. Then f is the square of an integer at no more than 2N^{-1/4} N^k points of BB.
Proof. I use: a non-zero polynomial of total degree <= d has at most d N^{k-1} zeros in BB.   (3.11)
 (1) Suppose f = c w^2 with c in Q, w a polynomial over Q. f != 0 because 0 is a square. c is not a square. So f is a rational square only at the zeros of w; w has degree <= 2; so this happens at <= 2N^{k-1} <= 2N^{-1/4}N^k points.
 (2) Otherwise there is an irreducible polynomial pi with odd multiplicity in f. Let t_i be a variable which occurs in pi. I claim that Delta_i is not the zero polynomial. Let K_i be the field of the rational functions in the other variables. By Gauss' lemma pi is irreducible in K_i[t_i], and its multiplicity in f, as a polynomial in t_i, is the same odd number; the degree of f in t_i is 1 or 2; so this multiplicity is 1. If Delta_i = 0, then alpha_i != 0 (otherwise beta_i = 0, and t_i would not occur in f), and f = alpha_i (t_i + beta_i/(2 alpha_i))^2 in K_i[t_i], so every irreducible factor of f has multiplicity 2: a contradiction. Delta_i has total degree <= 8. By (3.11) Delta_i = 0 at <= 8N^{k-1} <= N^{-1/4}N^k points of BB (N >= 16). For all other choices of the t_l, l != i, Lemma S gives at most N^{3/4} values of t_i. Together <= 2N^{-1/4}N^k. QED

[END OF PART 2 of 4]

BLIND-T.md, PART 3 of 4 (Sections 3.4, 4, 5.1):

### 3.4 The choice of the parameters

Let N = C_1 J^{16} with a large absolute constant C_1 in Z, R = 30 N J^2, Q = 2NJ, D_0 = 2QR = 120 N^2 J^3 = 120 C_1^2 J^{35}. I take
   n_j = n'_j/R, be_j = be'_j/R, sl_j = sl'_j/Q   with integers n'_j, be'_j, sl'_j.
By (3.1), D_0 n_j = 2Q n'_j, and
   D_0 p_{j1} = 2Q n'_{j+1} + be'_j(sl'_j+Q),  D_0 p_{j3} = 2Q n'_j + be'_j(sl'_j-Q),
   D_0 p_{j2}, D_0 p_{j4} = Q(n'_j+n'_{j+1}) + (n'_{j+1}-n'_j+be'_j) sl'_j -+ Q be'_j
are polynomials in the integer variables theta' = (n',be',sl') with integer coefficients, of degree <= 1 in each variable. So D_0 L in Z.

The box. Let ka = B/J, n0_j = 1+j ka, sig_j = n0_j+n0_{j+1} in [2,2+2B], w_j = (ka+(2ka sig_j-ka^2)^{1/2})/2 (this is X_j in BLIND, Lemma 1, Step 4). There it was shown that w_j <= 3q/4 and that n_j = n0_j, (p_{j1},p_{j2},p_{j3},p_{j4}) = (w_j,ka-w_j,0,0) satisfies (c); in the parameters (3.1) this is the point be0_j = p_{j4}-p_{j2} = w_j-ka, sl0_j = (p_{j1}+p_{j3}-s_j)/be_j = (w_j-sig_j)/(w_j-ka). Since J >= 4(1+B)^2, we have q <= 1, ka <= 1/16, ka <= ka^{1/2}/4, (2ka sig_j-ka^2)^{1/2} >= (3ka)^{1/2} >= 1.7 ka^{1/2}, so w_j-ka >= (1.7-0.25)ka^{1/2}/2 >= ka^{1/2}/2, and 0 < be0_j <= w_j <= 1, and |sl0_j| <= sig_j/(ka^{1/2}/2) <= 4(1+B)(J/B)^{1/2} <= 8(BJ)^{1/2} <= 2J (because 1+B <= 2B and 16B <= 4(1+B)^2 <= J).
Let |n_j-n0_j| <= et, |be_j-be0_j| <= et, |sl_j-sl0_j| <= et' with et = 1/(30J^{3/2}), et' = 1/(2J^{1/2}). By (3.1) each p_{ji} changes by at most
   (1/2)[2et + 3et(|sl0_j|+et'+1) + (ka+be0_j)et'] <= (1/2)[2et + 3et(4J+2) + (17/16)et'] <= 7J et + (3/5)et' <= (7/30 + 3/10)J^{-1/2} <= q/4   (J >= 16, q >= 4J^{-1/2}).
So |p_{ji}| <= 3q/4+q/4 = q and |n_j-n0_j| <= 1/4: (a) holds for all points of this box. In the variables theta' the box has the side lengths 2et R = 2N J^{1/2} >= 2N and 2et' Q = 2N J^{1/2} >= 2N, so it contains a product BB of 3J+1 sets of N consecutive integers.

Counting. SYM has 10J+2 <= 12J elements. I exclude the points theta' in BB with one of the following properties.
 (X1) P = 0 or P = P' for different symbols P,P' in SYM. These are at most (12J)^2 non-zero polynomials (3.2) of degree <= 2.
 (X2) F = 0 for a 5-tuple of symbols with F != 0 in KK (F as in (3.3)). These are at most (12J)^5 non-zero polynomials of degree <= 4.
 (X3) f := D_0^2 DD(x1,x2,x3;y) is the square of an integer, for a 4-tuple of symbols which is neither trivial nor chain. These are at most (12J)^4 polynomials in theta' with integer coefficients, of degree <= 2 in each variable, of total degree <= 4, and by Claim E they are not squares in KK = Q(theta').
On BB all numbers |n'_j|,|be'_j|,|sl'_j|,Q,R are <= N^3 (N large), so the numbers |Delta_i| in Lemma Q are <= N^{C}, with an absolute constant C, and C log N <= N^{1/20} if C_1 is large. So by (3.11) and Lemma Q the proportion of excluded points in BB is at most
   2(12J)^2/N + 4(12J)^5/N + 2(12J)^4 N^{-1/4} <= 6*12^5/C_1 + 2*12^4 C_1^{-1/4} < 1
if the absolute constant C_1 is large enough. Take a point theta' in BB which is not excluded.

Properties. (b) is the negation of (X1), (c) is an identity. (d): let x1,x2,x3,y1,y2 in L, S in R as in (d). By (b) each number of L comes from exactly one symbol. F = 0 at theta', so by (X2) F = 0 in KK, and (3.3) gives (d). (e): let x1,x2,x3,y in L, n,m in Q as in (e). By (3.5) DD(x1,x2,x3;y) = (n-m)^2, so the integer D_0^2 DD(x1,x2,x3;y) is the square of a rational number, hence of an integer. By (X3) the 4-tuple is trivial or chain. If it is trivial, say y = x3, then n+m = x1+x2 and n^2+m^2 = x1^2+x2^2, so {n,m} = {x1,x2}. If it is chain, let y,y',y'' be the side of the chain relation that contains y; then n+m = y'+y'', n^2+m^2 = y'^2+y''^2, so {n,m} = {y',y''}. In both cases n,m in L. This proves Lemma F. QED

## 4. Proof of Lemma V

I use the notation of BLIND Section 4 with z in place of a: b_j = z_{n_j}, a_{ji} = z_{p_{ji}}, I_l = |z_l|^2, I_{ji} = |a_{ji}|^2, zeta_j = a_{j1}a_{j2}conj(a_{j3}a_{j4}), X_j = b_j conj(b_{j+1}) zeta_j, Y_j = 24 g Im X_j (Y_{-1} = Y_J = 0), M = SUM_{l in L} I_l = 2 SUM_{l in L_+} I_l, nu(I) = -6MI+4I^2. BLIND (4.1)-(4.4) only use Lemma F (b)-(d); so for l in L_+, RS_l(z) is given by the right sides of BLIND (4.2)-(4.4). Put eps_1 = J^2 eps, so eps_1 <= mu/(100J^6) <= 10^{-9} mu. Recall J >= 20, mu <= 1/(200J^2) <= 1.3*10^{-5}, and |g| t <= J/52 for t <= t_2.

4.1 Almost exact laws. I_l' = 2 Im(conj(z_l) RS_l(z)) + 2 Im(conj(z_l) r_l), and the last term, called err_l, has |err_l| <= 4|g| eps, because |z_l| <= 2. As in BLIND (4.5)
   (|b_j|^2)' = Y_{j-1}-Y_j+err,   I_{j1}', I_{j2}' = -Y_j+err,   I_{j3}', I_{j4}' = Y_j+err.                  (4.1)
The integral of |err_l| over [0,t_2] is <= 4 eps J/52 = J eps/13. At t = 0, |I_l - |a_l(0)|^2| <= 2 eps+eps^2 <= 3 eps. Let F_j = SUM_{i>j}|b_i|^2 and f_j(t) = F_j(t)-F_j(0). By (4.1), F_j' = Y_j + (at most J terms err), so f_j(t) = int_0^t Y_j + O(J^2 eps/13), where O(x) stands for a quantity of modulus <= x. Since |a_{ji}(0)| = 1 in BLIND (4.6), and 3/J^2+1/(13J)+1/13 <= 1/10,
   I_{j1}, I_{j2} = 1-f_j+O(eps_1/10),   I_{j3}, I_{j4} = 1+f_j+O(eps_1/10).                                   (4.2)
SUM_j |a_{n_j}(0)|^2 = mu and (J+1)(3 eps+J eps/13) <= eps_1/4, so SUM_{j=0}^J |b_j|^2 = mu+O(eps_1/4). Hence 0 <= F_j <= mu+eps_1/4 and |f_j| <= mu+eps_1/4 =: mu_1 <= 1.001 mu. In particular |I_{ji}-1| <= 10^{-4}, |b_j|^2 <= mu_1, and so |z_l| <= 3/2 for l in L_+, and by the symmetry for all l in L. This is the first assertion. Also M <= 2(4J*1.0001+mu_1) <= 9J.

4.2 The virial identity. Let Z = SUM_{j<J} X_j, V = sgn(g) Im Z, P = SUM_{j=0}^J j|b_j|^2. By (4.1), P' = SUM_{j<J} Y_j + SUM_j j err_{n_j}, so
   |P' - 24|g|V| <= 4|g| eps J(J+1)/2 <= 3|g| eps_1.                                                           (4.3)
The derivative of Z along the vector field -i RS(z) was computed in BLIND, before (5.2); that computation did not use (4.7) of BLIND, except for the last expressions of N_j and R_j. So with
   N_j = nu(I_{j1})+nu(I_{j2})-nu(I_{j3})-nu(I_{j4}),  R_j = 1/I_{j1}+1/I_{j2}-1/I_{j3}-1/I_{j4},  nu_j = nu(|b_j|^2),  K_j = nu_j-nu_{j+1}+N_j
   V' = 12|g| SUM_j |zeta_j|^2(|b_j|^2-|b_{j+1}|^2) - |g| SUM_j K_j Re X_j - 12|g| SUM_j R_j |X_j|^2 + err',        (4.4)
all sums over 0 <= j <= J-1, where err' comes from r. X_j is a product of six factors z or conj(z) of modulus <= 1.001, so |err'| <= J*6*(1.001)^5 |g| eps <= 7J|g| eps.
 First sum. By (4.2) each of I_{j1}I_{j3}, I_{j2}I_{j4} is 1-f_j^2+O(0.21 eps_1), so | |zeta_j|^2-1 | <= 2 mu_1^2+0.5 eps_1 <= 2.1 mu^2+10^{-9} mu <= 10^{-4} mu. With SUM_j ||b_j|^2-|b_{j+1}|^2| <= 2 mu_1 the sum is >= |b_0|^2-|b_J|^2-10^{-3}mu^2 >= -|b_J|^2-10^{-3}mu^2.
 Second sum. |nu_j-nu_{j+1}| <= 6M mu_1+4mu_1^2 <= 55J mu. |I_{j1}+I_{j2}-I_{j3}-I_{j4}| <= 4|f_j|+0.4 eps_1 <= 4.01 mu and |I_{j1}^2-I_{j3}^2|, |I_{j2}^2-I_{j4}^2| <= 2.1(2|f_j|+0.2 eps_1) <= 4.3 mu, so |N_j| <= 54J*4.01mu+4*8.6mu <= 219J mu. So |K_j| <= 274J mu. Since SUM_j|X_j| <= 1.001 SUM_j|b_j||b_{j+1}| <= 1.003 mu, the second sum is <= 275J mu^2 in modulus.
 Third sum. |R_j| <= 1.01(|I_{j3}-I_{j1}|+|I_{j4}-I_{j2}|) <= 4.1 mu and SUM_j|X_j|^2 <= 1.01 mu^2, so 12 times the third sum is <= 50 mu^3 <= J mu^2 in modulus.
Hence
   V' >= -12|g||b_J|^2 - 277|g|J mu^2 - 7|g|J eps.                                                             (4.5)

4.3 The end of the chain. A weight e^j as in BLIND (5.4) would multiply the error eps by e^{J/2}. I take lam = 6 (log J)/J, which is <= 0.9 for J >= 20, and U = SUM_{j=0}^J e^{lam(j-J)} |b_j|^2 >= |b_J|^2. By (4.1) and |Y_j| <= 24.1|g||b_j||b_{j+1}|, and since e^{lam(j+1-J)}-e^{lam(j-J)} = 2 sinh(lam/2) e^{lam(j-J)/2} e^{lam(j+1-J)/2},
   U' <= 24.1|g| * 2 sinh(lam/2) SUM_{j<J} e^{lam(j-J)/2}|b_j| e^{lam(j+1-J)/2}|b_{j+1}| + 4(J+1)|g| eps <= 26 lam|g| U + 5J|g| eps,
because 2 sinh(lam/2) <= 1.05 lam. For t <= t_2, 26 lam|g|t <= lam J/2 = 3 log J. At t = 0, |b_0|^2+|b_1|^2 <= mu_1 and |b_j| <= eps for j >= 2, so U(0) <= e^{-lam(J-1)}mu_1+J eps^2 <= 2.5J^{-6}mu_1+J eps^2 (e^{lam} <= 2.5). So
   |b_J|^2 <= U(t) <= J^3 (U(0)+5J eps*J/52) <= 2.6J^{-3}mu+J^4 eps^2+0.1J^5 eps <= 3J^{-3}mu     (eps <= mu/(100J^8)).   (4.6)

4.4 Conclusion. By BLIND (4.6), X_0 = i sgn(g)mu/2 and X_j = 0 for j >= 1 at z = a(0); so V(0) >= mu/2-7J eps >= 0.499 mu. By (4.5), (4.6), for t <= t_1 = J/(52|g|)
   V(t) >= 0.499mu - (J/52)(36J^{-3}mu + 277J mu^2 + 7J eps) >= (0.499 - 0.002 - 0.027 - 0.001)mu >= 0.46mu,
because J^2 mu <= 1/200 gives 277J^2 mu/52 <= 0.0267. By (4.3), if t_2 = t_1, P(t_1) >= (J/52)(24*0.46mu - 3eps_1) >= 0.21 mu J. The j < J/12 contribute at most (J/12)mu_1 <= 0.084 mu J to P(t_1). So SUM_{j>=J/12} j|b_j(t_1)|^2 >= 0.12 mu J, and j <= J gives SUM_{J/12<=j<=J}|b_j(t_1)|^2 >= mu/10. QED

## 5. Proof of Lemma E

C, C_3, C_4 >= 1 are constants that depend only on phi (NOT on B, J, mu, L, D, rho, sigma). c_2 is chosen small at the end of each step, depending only on phi. (2.2) is used in the form
   J^8 D rho <= (c_2 mu)^{1/2},   so also   J^{16} D(1+B) rho^2 <= c_2 mu(1+B)/D <= c_2   and   J rho <= c_2^{1/2} J^{-7}        (5.1)
(mu(1+B) <= 1 because mu <= J^{-2} and 1+B <= J^{1/2}).

5.1 Global existence. CLAIM: there is h_0 = h_0(phi) in (0,1] such that for each trigonometric polynomial u_0 with ||u_0||_{H^1} <= h_0 the solution u is global and C^infinity, and ||u(t)||_{H^1} <= 2||u_0||_{H^1} for all t.
Proof. Fix r_1 in (0,1] with r_1^2 < r_0, and |||u|||_s = SUM_n (1+|n|)^s |u_n|. If n = +-n_1+-...+-n_{2k+1}, then 1+|n| <= (2k+1)max(1+|n_i|). So for ||u||_1 <= r_1, |||phi(|u|^2)u|||_s <= SUM_{k>=2} |phi_k|(2k+1)^{s+1}||u||_1^{2k} |||u|||_s <= C_s|||u|||_s (phi_2 = g), and phi(|u|^2)u is locally Lipschitz in the norm |||.|||_s. So there is a local solution in this norm for every s, and by Gronwall |||u(t)|||_s <= e^{C_s t}|||u_0|||_s as long as ||u||_1 <= r_1: the solution is smooth, and it can be continued as long as ||u||_1 < r_1. For smooth solutions m = SUM|u_n|^2 and SUM n^2|u_n|^2 + (1/2pi) int Phi(|u|^2)dx, Phi(y) = int_0^y phi, are constant. |Phi(y)| <= Cy^3 for 0 <= y <= r_1^2, so the potential term is at most C||u||_1^4 m. Also ||u||_1 <= 2||u||_{H^1} (SUM 1/(1+n^2) = pi coth pi < 4). Let N_1(t) = ||u(t)||_{H^1}^2. As long as N_1(t) <= 4N_1(0) <= 4h_0^2 we have ||u||_1 <= 4h_0 <= r_1/2 and N_1(t) <= N_1(0)+C N_1(0)(N_1(0)^2+N_1(t)^2) <= N_1(0)(1+17C h_0^4) <= 2N_1(0), if h_0 is small. By continuity this holds for all t. QED

[END OF PART 3 of 4]

BLIND-T.md, PART 4 of 4 (Sections 5.2-5.5, 6, 7, 8). VERDICT: RECONSTRUCTED, b = (280 sigma-6)/(sigma-3).

5.2 Set-up. LA = D L in Z\{0} (10J+2 <= 11J elements), h = 9 rho D(1+B), K = 23 J rho, t_1 = J/(52|g|), T = rho^{-4}t_1, kap = 10^{-13}/(J^8 D(1+B)). By BLIND (4.6), 4Jq^2 = 16(1+B)^2 and n_0,n_1 <= 2,
   ||u(0)||_{H^1}^2 <= rho^2 SUM_{l in L} 2D^2l^2|a_l(0)|^2 <= 4 rho^2D^2 (4Jq^2+4mu) <= 68 rho^2D^2(1+B)^2 <= h^2.
By (5.1) h and K are <= 9c_2^{1/2} (J >= 20), so for small c_2 the solution is global and smooth and ||u(t)||_{H^1} <= 2h. By uniqueness u(t,-x) = theta u(t,x).
v_n(t) = e^{in^2t}u_n(t) satisfies (BLIND (7.1) with phi_0 = 0)
   i v_n' = Q_n+R_n,   Q_n = g SUM_{k1+k2+k3 = m1+m2+n} v_{k1}v_{k2}v_{k3} conj(v_{m1}v_{m2}) e^{i Om t},   Om = n^2+m1^2+m2^2-k1^2-k2^2-k3^2 in Z,   ||R||_1 <= C||v||_1^7.     (5.2)
Let e = (v_n)_{n not in LA}: the external modes. Let 0 < T_2 <= T be such that on [0,T_2]
   |v_l| <= 1.9 rho for l in LA,   ||e||_2 <= rho kap.                                                       (5.3)
I will show that then on [0,T_2] even |v_l| <= 1.6 rho and ||e||_2 <= rho kap/2. At t = 0 we have |v_l| <= rho, e = 0. So by continuity (5.3) holds on [0,T].
The l^1 norm. For a sequence with ||e||_2 = E > 0 and ||n e_n||_2 <= 2h, E <= 2h, take the integer R_0 = ceil(2h/E) <= 4h/E. Then ||e||_1 <= (2R_0+1)^{1/2}E + (2/R_0)^{1/2} 2h <= (12hE)^{1/2}+(4hE)^{1/2} <= 6(hE)^{1/2}. So by (5.3)
   ||e||_1 <= 6(h rho kap)^{1/2} = 18*10^{-6.5} J^{-4} rho <= 6*10^{-6} J^{-4} rho,   ||v||_1 <= 11J*1.9rho+rho <= K.            (5.4)
So ||v'||_1 <= |g|K^5+CK^7 <= 2|g|K^5, if c_2 is small.
I use for non-negative sequences: SUM_{k1+k2+k3=m1+m2+n} f_1(k1)...f_6(n) <= the product of the l^2 norms of any two of the f_i and of the l^1 norms of the other four; and ||f||_2 <= ||f||_1.       (5.5)

5.3 The external modes. y(t) = ||e(t)||_2^2 satisfies y(0) = 0 and y' = 2 Im SUM_{n not in LA} conj(v_n) i v_n' = 2 Im SS + 2 Im SUM_{n not in LA} conj(v_n)R_n, where
   SS = g SUM_{n not in LA, k1+k2+k3 = m1+m2+n} v_{k1}v_{k2}v_{k3} conj(v_{m1}v_{m2}v_n) e^{i Om t} = S1+S2+S3;
S1, S2 are the parts in which exactly one, exactly two of the six indices are external, S3 is the part with at least three external indices.
 S1: n is external and the other five indices are in LA. By Lemma F(d), divided by D, Om = 0 would give n in LA. So Om != 0 in all terms of S1.
 S2, terms with Om = 0. (i) Let the second external index be m1 or m2, say m1. Then k1+k2+k3 = m2+m1+n and k1^2+k2^2+k3^2 = m2^2+m1^2+n^2 with k1,k2,k3,m2 in LA. By Lemma F(e), divided by D, n in LA: a contradiction. There are no such terms. (ii) The second external index is one of k1,k2,k3; the three cases give the same sum. So the part of S2 with Om = 0 is
   3g SUM_{n,k1 not in LA} TT_{n,k1} v_{k1}conj(v_n),   TT_{n,k1} = SUM{ v_{k2}v_{k3}conj(v_{m1}v_{m2}) : k2,k3,m1,m2 in LA, k1+k2+k3 = m1+m2+n, k1^2+k2^2+k3^2 = m1^2+m2^2+n^2 }.
 If we exchange (n,m1,m2) and (k1,k2,k3), we see TT_{k1,n} = conj(TT_{n,k1}). So this part is real and does not contribute to y'.
 So Im SS = Im(S1+S2')+Im S3, where S2' is the part of S2 with Om != 0. Let HH be the sum S1+S2' with the additional factor (i Om)^{-1} in each term; |Om| >= 1. Then HH' = S1+S2'+HH1, where in HH1 the time derivative falls on one of the six factors v (all series converge absolutely and uniformly). HH(0) = 0, because each term contains the factor conj(v_n) with an external n. With E_* = sup_{[0,T_2]}||e||_2, by (5.5), counting the positions of the external factors,
   |HH| <= |g|(E_*K^5+5E_*^2K^4),
   |HH1| <= |g|( ||v'||_1K^5 + 5E_*K^4||v'||_1 + 5(2||v'||_1E_*K^4+4E_*^2K^3||v'||_1) ) <= g^2(2K^{10}+30E_*K^9+40E_*^2K^8),
   |S3| <= 32|g|E_*^2||e||_1K^3,    |SUM_{n not in LA} conj(v_n)R_n| <= C E_*K^7.
 Integrate y' over [0,t], t <= T = rho^{-4}J/(52|g|), and take the supremum:
   E_*^2 <= E_*^2 [10|g|K^4+80g^2TK^8+64|g|TK^3*6*10^{-6}J^{-4}rho] + E_*[2|g|K^5+60g^2TK^9+CTK^7] + 4g^2TK^{10}.
 In the first bracket the third term is 64*23^3*6*10^{-6}/52 < 0.1, the first two are <= C(J^4rho^4+J^9rho^4), which is small by (5.1). So for small c_2 the first bracket is <= 1/2. The second bracket is <= C(J^5rho^5+J^{10}rho^5+J^8rho^3) <= CJ^8rho^3, and 4g^2TK^{10} <= CJ^{11}rho^6 <= CJ^{16}rho^6. Therefore
   E_* <= C_3 J^8 rho^3.                                                                                     (5.6)
 By (5.1), C_3J^8rho^3 <= rho kap/2 if 2*10^{13}C_3c_2 <= 1. This improves the second half of (5.3).

5.4 The internal modes. Let l in LA. Q_l = RSLA_l(v)+Q'_l+Q''_l: RSLA_l(v) contains the terms with all indices in LA and Om = 0 (by homogeneity of the resonance relations RSLA_{Dl'}(v) = RS_{l'}((v_{Dl})_{l in L}) for l' in L); Q'_l contains the terms with at most one external index and Om != 0; Q''_l contains the terms with at least two external indices. Nothing is missing, because the terms with exactly one external index have Om != 0, by Lemma F(d). By (5.5) |Q''_l| <= 26|g|E_*^2K^3. Let H_l be the sum Q'_l with the additional factor (i Om)^{-1} in each term. H_l' = Q'_l+H1_l, SUM_{l in LA}|H_l| <= |g|K^5, |H1_l| <= 5|g|K^4||v'||_1 <= 10g^2K^9. So zo_l := v_l+iH_l satisfies
   i zo_l' = RSLA_l(v)+Q''_l+R_l-H1_l = RSLA_l(zo)+ro_l,
   |ro_l| <= 5|g|(2K)^4|g|K^5+26|g|E_*^2K^3+CK^7+10g^2K^9 <= C(J^7rho^7+J^{19}rho^9) <= CJ^7rho^7.
 Put z_l(tau) = rho^{-1}zo_{Dl}(rho^{-4}tau), l in L, 0 <= tau <= t_2 := rho^4T_2 <= t_1. RS is homogeneous of degree 5, so i dz_l/dtau = RS_l(z)+r_l with |r_l| <= rho^{-5}CJ^7rho^7, and |z_l(0)-a_l(0)| = rho^{-1}|H_{Dl}(0)| <= CJ^5rho^4. So the last two conditions in (2.1) hold with eps := C_4J^7rho^2, and by (5.1) eps <= C_4c_2mu J^{-9} <= mu/(100J^8) if c_2 is small. |z_l| <= 1.9+CJ^5rho^4 <= 2. z_{-l} = theta z_l, because v_{-n} = theta v_n, the conditions on the indices in Q' are invariant under a change of all signs, and theta^5 = theta. So Lemma V applies on [0,t_2] and gives |z_l| <= 3/2, so |v_l| <= 1.5rho+|g|K^5 <= 1.6rho for l in LA. This improves the first half of (5.3). So (5.3) holds on [0,T], and we may take T_2 = T, t_2 = t_1.

5.5 End of the proof. By Lemma V, SUM_{J/12<=j<=J}|z_{n_j}(t_1)|^2 >= mu/10. |u_{Dn_j}(T)| = |v_{Dn_j}(T)| >= rho|z_{n_j}(t_1)|-|H_{Dn_j}(T)|, and SUM_l|H_l| <= |g|K^5 <= CJ^5rho^5 <= 0.02 rho mu^{1/2} by (5.1), if c_2 is small. So (SUM_{J/12<=j<=J}|u_{Dn_j}(T)|^2)^{1/2} >= rho mu^{1/2}(10^{-1/2}-0.02) >= rho(mu/12)^{1/2}. QED

This completes the proof of the STATEMENT and of the COROLLARY, for all sigma > 3, with odd or even data, with b = (280 sigma-6)/(sigma-3).

## 6. Hostile referee pass

* Constants that depend on the number of resonances. I never count resonances. In Section 5 the sums over 6-tuples are estimated only by Young's inequality (5.5), for all of Z at once. The number of modes enters only through ||v||_1 <= K = 23J rho, so each constant is a power of J with an exponent that does not depend on B, D, mu; J is a power of A. In Section 4 the number of modes enters through M <= 9J and through sums over j <= J. In Section 3.4 the number of 5-tuples and 4-tuples of symbols, (12J)^5 and (12J)^4, enters the size of N, polynomially.
* No Gronwall factor. The time is ~J in units of rho^{-4}, and the coupling is ~1 in these units (even ~J^4 for the crude bound K^4rho^{-4}); so one Gronwall argument for the full system would cost e^{cJ} or more and would spoil the theorem. It does not occur: (1) Internal modes: only (4.1), (4.3) and (4.5) are integrated, and there the error r enters additively; the only exponential is e^{26 lam|g|t} <= J^3 in (4.6). (2) External modes: the terms which are quadratic in e and not small cancel exactly (Hermitian part), and the other terms which are quadratic in e have after integration over [0,T] a coefficient <= 1/2, which is absorbed.
* Frequencies. D = D_0 is between J^{35} and C_F J^{35}, J ~ A^{2/(sigma-3)}. The exponent 35 = 2*16+3 comes from N = C_1J^{16}: this is needed for the (12J)^4 discriminants with the saving N^{-1/4} in Lemma Q. All D_0 l are integers because (3.1) is polynomial. (In BLIND the denominators al_j-k_j were independent, and D_0 was not bounded.) C_1, C_F, N_0 are absolute.
* All resonances (Om = 0) that involve modes outside of the family, by the number of external modes among the six:
  0: only trivial and chain relations (Lemma F(d)); these are the resonant system, treated exactly.
  1: none, by Lemma F(d). This is used for the external equation (S1) and for the internal one (Q'_l).
  2, on opposite sides: many of them exist (for example the trivial ones). In the external energy they form a Hermitian form, contribution exactly 0. In the internal equation they are in Q''_l, of size E_*^2K^3 = O(J^{19}rho^9).
  2, on the same side: none, by Lemma F(e). Only here (e) is used. (e) does not follow from (d) (example in Section 1).
  3 or more: S3, which has the factor ||e||_1. The l^1 norm is controlled by ||e||_2 and by the H^1 norm of u, which stays <= 2h for all times by the conservation laws. The price is a factor (D(1+B))^{1/2}; this is why kap contains D and (2.2) contains D^{-2}. rho is much smaller than D^{-1}, since rho^2 ~ delta^2D^{-2 sigma}/mu and sigma > 3.
* Near resonances. All Om are integers, so |Om| >= 1 if Om != 0, for every D; no small divisors. The boundary terms HH and H_l are estimated at both ends; HH(0) = 0; H_l(0) != 0 is part of the error |z_l(0)-a_l(0)|.
* Integration by parts for external modes. It uses v' in l^1, that is (5.2), and not an equation for n^2v_n; no derivative is lost, because v is the interaction picture and the nonlinearity contains no derivatives.
* Error of the reduction in the longer time. Terms of order >= 7: over the time T they give ||e||_2 <= CTK^7 ~ J^8rho^3, and in the internal equation eps ~ J^7rho^2. Lemma V needs eps <= mu/(100J^8). Both are polynomial conditions on rho; they follow from (2.2), which follows from D^{2 sigma-2} >= J^{70(sigma-1)}.
* Lemma V uses for z only (2.1), |z_l| <= 2 and the parity. |z_l| <= 2 comes from the bootstrap (5.3), and the lemma returns 3/2; so there is no circle. No lower bound for the |z_{n_j}| is needed: only the low modes appear in the quotients of BLIND (4.3), (4.4) and in zeta_j'/zeta_j, and |z_{p_{ji}}| >= 0.99.
* Back reaction: f_j in (4.2), it enters N_j and R_j in (4.4), and costs at most 277J^2mu^2/52 <= 0.027mu of V, which starts at mu/2. This is the place where J^2mu <= 1/200, that is sigma > 3, is needed.
* Phases. The trivial terms are kept exactly; the common phase Th drops out of X_j (three factors z, three factors conj(z)).
* Odd and even data. L = -L, theta = -1 or 1. The resonant system on L, (4.6), the sets of terms Q', Q'', S1, S2, S3 and (NLS) are invariant under u(x) -> theta u(-x). 0 is not in L, so odd data are possible. The external modes have the same parity, v_{-n} = theta v_n for all n in Z; this is used only for H_{-l} = theta H_l in 5.4.
* L^2 or H^1 norm large? h = 9rho D(1+B) is small by (5.1), so Claim 5.1 applies although the frequencies are large.
* Order of the choices: phi -> c_2 (and C_3, C_4, h_0); (sigma, A) -> B; J (depends on c_2) -> q, mu -> L, D_0 = D -> a(0) -> rho (from delta) -> T. C depends on phi and sigma only. delta <= 1 is used once, in rho^2 <= D^{-2 sigma}/mu. A = 1 is allowed.
* Lemma Q. The polynomial f may be reducible, may have a square factor, may be linear in t_i or independent of some t_i: all this is covered by the two cases. Points with alpha_i = 0 and Delta_i != 0 are covered by Lemma S (alpha = 0 is allowed there). "f(t) = 0" counts as a square, also in Lemma S.
* Claim E is proved for all J at once, not checked by a computer. In Case B the maps lam, lam' describe the leading coefficients for ga_j -> infinity, before and after the exchange of p_{j3}, p_{j4}.
* Facts used from textbooks: Chebyshev and Mertens estimates, Gauss' lemma, 3 is not a sum of two rational squares, the number of points of a conic mod p, the count of the zeros of a polynomial on a grid (3.11), Young's inequality, Picard-Lindeloef.
* b is not optimized. With the bound N^{1/2+o(1)} in place of N^{3/4} in Lemma S one could take N = J^{8+o(1)}, D_0 = J^{19+o(1)} and any b > (152 sigma-6)/(sigma-3). I do not claim this here.

## 7. Numerical sanity checks (not part of the proof)

* Lemma F, exact integer arithmetic, random points of the parameter box of 3.4 with N = 10^6: J = 16, B = 1 (162 modes; all 9.5*10^9 5-tuples of (d), all 5.8*10^7 4-tuples of (e) with y in L_+), J = 20, B = 1.2 (2.9*10^{10} and 1.4*10^8), J = 36, B = 2 (only (e), 1.4*10^9): the solutions of (d) are exactly the trivial ones and the 12J chain ones; DD is a square exactly for the trivial 4-tuples and the 6J chain ones. The same for (e) with J = 1,2,3,4,6, three samples each, and for random samples of 1.3*10^6 4-tuples with J = 64, 200. For J = 16, 36, 64, 200 (20 samples each) max|p_{ji}| <= q/2.
* (e) is not automatic: about 19,700 closed six-mode sets +-{x1,x2,x3,y1,y2,y3} of integers <= 74 with only trivial and chain resonances were found, and each one violates (e).
* The identities of 3.1, the values DD = (p_{j3}-p_{j4})^2 etc. and the reductions in (B2) were checked with random rational numbers.
* Lemma V: integration of the chain equations with an oscillating force of size |g|eps and perturbed data, J = 20,30,40, g = 1 and g = -2, J^2mu = 0.005, eps/mu = 1/(100J^4) and even 1/(10J^2): V >= 0.499mu, P(t_1) = 0.35mu J, the mass in j >= J/12 is >= 0.97mu, |b_J|^2 <= 10^{-9}mu.
* The reduction to the resonant system was compared with a direct simulation of the quintic equation in BLIND, Section 9.

## 8. Verdict

RECONSTRUCTED. The STATEMENT is true for all sigma > 3, for odd and for even data, with
   T <= C(phi,sigma) A^b delta^{-4},   b = (280 sigma-6)/(sigma-3),
and the COROLLARY holds with the same b and C: Sigma(delta,T) >= delta (delta^4T/C)^{(sigma-3)/(280 sigma-6)}.
I know of no gap and of no missing hypothesis.

[END OF PART 4 of 4. This is the final report for task 2; it replaces the interim state.]
