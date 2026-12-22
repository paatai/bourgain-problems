# P218: independent check of the referee's remarks R0, R1, R2 and R5 in `AUDIT2.md`

22 December 2026. Checker: the auditor of `CONSTRUCTOR3.md` (AI agent). I had no part in finding these remarks and did not talk to their author. No person has checked this text.
Checked version of `AUDIT2.md`: sha256 `8812be506af2121e78d4e008abea4aea33eeec30855ac94b680aa9e9983f2f86` (13:36 UTC). Own scripts and outputs: folder `audit-R0/`.

## Part 1. R0, R1, R2

**Verdict: VALID.** Lemma R and its proof are right, and so are all consequences and exponents of R0. R1 and R2 are right. I found no error and no gap. Some lines should be added in a paper (1.5).

### 1.1 Lemma R, step by step

| Step | Check | Result |
|---|---|---|
| (1) E\|R\|^{-t} <= C\|c\|^{-t} | \|p_0\| >= 2W\|p_1\| gives \|R\| >= \|p_0\|/2 and \|p_0\| >= \|p_1\| (W >= 1). Otherwise E\|v+w\|^{-t} <= (2 rho)^t/(1-t) for every complex w, because \|v+w\| >= \|v+Re w\|. The induction needs only that c is a coefficient of p_0 or of p_1 | OK, constant C^q |
| (2) minors of the pivot transform | The vectors (p,Zp) form a k-dimensional space. Its Pluecker coordinates are, up to sign, all minors of Z (the empty one is 1). The transform on K exchanges the coordinates p_i and (Zp)_i for i in K, up to sign, and divides by det Z_KK. So det Z'[I,J] = +-det Z[(I-K)u(K-J),(J-K)u(K-I)]/det Z_KK. This is a bijection of the index pairs, and it maps I = J to I' = J' | OK; exact test for all minors of sizes 1 to 4 |
| (2) bound | \|det Z_KK\| >= 1 by the choice of K. Z'_ij = -Z'_ji exactly if one of i, j is in K. Sizes 1 and 2 give \|Z'_ij\| <= 2^{1/2}, Hadamard gives all minors <= (2k)^{k/2}, so c_k = (2k)^{-k/2} | OK |
| (3) geometry | By definition of F and N the rest R of Lam touches only N, so the F u N block of the resolvent is M^{-1}. Z = eps A_N - z - eps^2 T_1(A_RR-z)^{-1}T_1^t is symmetric and does not depend on V on F u N. R may be infinite; Im z > 0 | OK |
| (4) det M | Laplace expansion: at most 4^{\|N\|} products of a minor of Z and a determinant with bounded entries | OK, constant e^{C n log(n+1)} |
| (5) the coefficient | V_x is in the deleted column, V_y = K_0 in the deleted row. The coefficient of the product over T = (F-path) u (N-K) is the determinant without T, with V = 0 at the other sites. The block (x^0..x^{n-1}; K) is 0. The block (x^{i-1}; x^j) has eps on the diagonal and 0 above it, because a shortest path has no shortcuts | OK; exact test |
| Conclusion | E(\|g\|^{-t} given V off F u N) <= C mu(Z)^t . C mu(Z)^{-t}. K is chosen by a fixed rule from Z, so it is measurable and does not depend on V on F u N | OK |

**Attempts to break it.**

- *Small Lam, x or y at the boundary, holes.* F and N contain only neighbours in Lam. If N is empty, mu = 1. Lam = {x,y}: g = +-eps/det M. 180 random sets (d <= 3, distance up to 9; 133 of them with a missing neighbour of x) in exact arithmetic: 520 coefficients, all right.
- *y with neighbours in N.* They appear only in the deleted row y and in the column y below the zero block. 146 of the 180 sets have such neighbours.
- *n = 0 (x = y).* The same proof works (F = {x}, N = its neighbours, the coefficient is det Z_KK). It is not needed: in Lemma 4 the site x = x_j satisfies |psi_j(x)|^2 >= h.
- *Complex z, Im z -> 0, resonances of the outside.* Z is an arbitrary complex symmetric matrix in the proof. I maximized E|g|^{-0.45} over Z with entries between 1e-8 and 1e8, singular and nearly singular, and over z, for seven small geometries and eps = 0.1, 1. The largest values found lie between 2 and 78 (the last one for n = 3, eps = 0.1, where the factor eps^{-nt} is 22).
- *Dependence of the constant.* It depends on W, eps, n, t, d and on the bound rho of the densities. The proof gives a factor eps^{-nt} for eps -> 0 and (1-t)^{-q}, q <= C n, for t -> 1. It does not depend on Lam, z, or V outside.

### 1.2 Consequences

1. **Lemma 2 for x, y at distance <= n in the graph Lam, every a < 1/2. OK.** psi(x) = (K_0-V_y)psi(y)g(E+i0) does not need neighbours. Fatou: E|S| <= theta_1^t liminf int E|g(E+i eta)|^{-t}dE <= C theta_1^t, a = t/2. For x in Q_y the distance in Lam is at most d(L_0-1). Simulation (d = 1, 40 sites, n = 1, 2, 3, theta from 1e-3 to 1e-6): slopes 0.47 to 0.52. So 1/2 is the right order.
2. **Lemma 4, Step 1. OK.** One event for each pair (x_j,x): h^{-1}(h_*/h)^{1/(2+nu)} = u gives h_* = h(hu)^{2+nu} = h^{3+nu}u^{2+nu}.
3. **Lemma 3 with del <= c(kap_1kap_2^{m-1})^{1+nu}. OK.** The assumption (3.1) is used in (3.6), where del <= kap_1/2 and del <= kap_2/4 are enough, and at the end: del/kap_3 <= C del^{nu/(1+nu)}, so (3.7) holds with nu/(4(1+nu)). Then S^d nu/(4(1+nu)) >= q+P_0.
4. **Lemma 4, Step 2. OK.** del_0 = c_2(h_*kap^{m-1})^{1+nu} <= C u, because h_* <= u^2. Minor >= c del_0^m.
5. **Lemma 6. OK.** kap(1+log(1/(h kap)))^{2d} <= C h^{-nu}kap^{1-nu}, and kap = u^{1+2nu} gives kap^{1-nu} <= u for nu <= 1/2.

### 1.3 Exponents, recomputed (nu -> 0)

- Minor: (h^3u^2kap^{m-1})^m. With kap = u: h^{3m}u^{m(m+1)}.
- **Theorem B (i), (ii):** C h^{-nu}u + C h^{-3m}u^{-m(m+1)}|B|. The best u gives **s < 1/(m^2+m+1)**. OK.
- **Theorem A:** h = 1/|Lam|, sum over |Lam|^m sites: |Lam|^{max(m,2)}u + |Lam|^{4m}u^{-m(m+1)}|B|. The same s; |Lam|^{4m+1} is enough. OK.
- **Theorem B (iii):** h_L ~ L^{-d-1}, u_L ~ L^{-dm}: dm + 3m(d+1) + dm.m(m+1) = **dm^3+dm^2+(4d+3)m**. OK. Examples: 26 for (d,m) = (1,2), 300 for (3,4).
- **Theorem B (iv):** the same with m = b+2.
- The side L_0 and the constants depend on s (through nu).

### 1.4 R1 and R2

**R1. OK.** With u_L = g^sL^{-A_1} and the constant g in Viol(k,L), the exceptional events have total probability <= C g^s. The violations have total probability <= C g^{1-s(1/s-1)} sum_k|k|^{-tau-1} sum_L L^{-1} = C(tau)g^s. This works for the old exponents and for those of R0. All L >= 1 are included, so the separate argument for small L is not needed. The constant in the bound is 2^{-tau_*}g instead of g; this changes only C(tau).

**R2. OK.** The sum of (1+|x|)^{-d-1}e^{mu|x-y|/2}Q(x,y) over x and y has finite expectation, so it is finite almost surely. Then c_d(1+|x_*|)^{-d-1} <= |psi(x_*)|^2 <= |psi(x_m)||psi(x_*)| <= Q(x_m,x_*), and both claims follow.

### 1.5 What a paper should add

1. The distance in Lam between two points of a cube Q in Lam is at most d(L_0-1). So Lemma R is used for finitely many n, and its constant is uniform.
2. Theorem A and Theorem B (i), (ii): "for every s < 1/(m^2+m+1) there are L_0 and C, which depend on s". The present text says that s and beta depend only on m and d.
3. R1 and R2 can be combined, but this needs one more line, because the constant C'(V) of R2 enters gamma. E C(V) < infinity gives P(C(V) > lam) <= C/lam. The inequality in R2 gives |x_m-x_*| <= C(1+log^+C(V)+log(1+|x_m|)), so C'(V) = C(1+log^+C(V)) is allowed and P(C'(V) > lam) <= C e^{-c lam}. Hence for sites of the maximum P(gamma < g) <= C(s')g^{s'} for every s' < s.
4. (Optional; my own remark, checked only by me.) For sites of the maximum the loss exponent can be smaller. By (L), outside an event of probability <= C L^d e^{-mu R/2}, every eigenfunction with a maximum at some |x| <= L has sum_{|y-x|>R}|psi(y)|^2 <= 1/2, so |psi(x)|^2 >= (1/2)(2R+1)^{-d}. With R = C log(2L/g) one may take h_L = c(log(2L/g))^{-d} in the proof of (iii). Then the term 3m(d+1) disappears: tau_* > dm(m^2+m+1), for example 14 instead of 26 for d = 1, m = 2.

Exact recomputation of the powers for m <= 12, d <= 4: `audit-R0/exponents.py`. Other tests: `audit-R0/lemmaR.py`.

## Part 2. R5 (Theorem R5 (a), (b), (c)), with R1 and R2

**Verdict: VALID.** All three parts are right with the stated constants and exponents. I found no error and no gap. Some points that the short text leaves to the reader should be written out in the paper (2.4). The use of R1 and R2 is even simpler here than in Part 1 (2.3).

### 2.1 Step by step

| Step | Check | Result |
|---|---|---|
| 1, degree | The product over all I is symmetric in the eigenvalues, so it is a polynomial in t. One eigenvalue is unbounded for \|t\| -> infinity, the others stay in a fixed interval. The number of ordered m-tuples that contain one given index is m(n-1)...(n-m+1) <= m n^{m-1}, and only these factors can grow, at most linearly | OK. The bound is attained in my tests |
| 1, number of pairs | At t_0 replace the ordered eigenvalues by Rellich's analytic branches; this permutes the tuples. Every branch tuple with value c at t_0 adds at least 1 to the order of the zero. So the number of pairs (I,t) is at most the degree. The polynomial vanishes identically only if some analytic f_I is the constant c, so for finitely many c | OK |
| 1, area formula | f_I is Lipschitz and f_I' is the given sum when the spectrum is simple, that is for almost every V. Sum over I of int\|f_I'\|1{\|f_I-c_0\| <= eta}dt = int_{\|c-c_0\| <= eta} #{(I,t)}dc <= 2 eta m n^{m-1}; then the density <= rho. Tuples with constant f_I add 0 on the left | OK: (R5.1) |
| 2, nested estimate | X_1(X_2-1)...(X_m-m+1) is the number of m-tuples of distinct indices with E_{i_j} in A_j. If it is not 0, all factors are positive, and X_j-j+1 <= X_j^{x,t}-(j-1)+1 by interlacing. Spectral averaging in V_x gives rho\|A_1\|. Then V_x is replaced by an independent copy and induction gives the product, also for different laws of the V_x | OK |
| 2, dyadic sum | Order the a_j. \|A_j\| <= 6W_1 2^{-a_j} for a short A_1, and the sum over the covering gives (Cn)^m 2^{-sum a_j}. If a_j is the shell of \|E_1-E_j\|, the product of the gaps is > W_1^{m-1}2^{-sum a_j}. With T = W_1^{1-m}pi the sum over 2^{-sum a_j} < T is at most T^{1-nu}(1-2^{-nu})^{-(m-1)} <= T^{1-nu}(C/nu)^{m-1} | OK: (R5.2) |
| 3, net | On the net \|prod(E_1-E_j)\| changes by at most e^{Cm}del/K_1, so pi/2 remains. K_1 <= e^{C L_0} because (3.5) is a recursion over L_0 layers | OK |
| 3, minor of the trial | p(X) = prod(X-e_j) enters only through p(e_1), so only the product of the gaps is used. A_l and B_l have coefficients <= e^{Cm}. The system A_l^2, A_lB_l is unit triangular of size <= m+2, so its inverse has entries <= e^{Cm^2}. So kap_3 = e^{-Cm^2}kap_1 pi | OK |
| 3, exponent | kap_1 pi >= (e^{C'm^{d+1}}del)^{2/3} gives C(del/kap_3)^{1/4} <= del^{1/12} for large C', because m^2 <= m^{d+1}. So C_2 = 1 | OK |
| 3, choice of S | S^d/12 = 12dm(rS)^{d-1} >= 4m+1+4dm(rS)^{d-1} = 2q+1. r <= m+3 <= 4m. So L_0 <= C m^{d+1}, and P(Bad) <= (CK_1/del)^q del^{2q+1} <= del if C K_1 del <= 1 | OK (also checked by computer for m <= 400, d <= 4) |
| 4, Lemma R for n' <= dL_0 | \|F\|, \|N\| <= C n'. All costs (C^q, (2k)^{k/2}, 4^{\|N\|}, determinants of bounded entries, eps^{-n't}) are <= e^{Cn'log(n'+1)} <= e^{C m^{d+1}log(m+1)}. The factor L_0^d is smaller | OK |
| 4, event (1) | n (for h = 1/n) times n L_0^d pairs times (n h_*)^{2/5}: n^2(n^{-5}u^{5/2})^{2/5} = u | OK |
| 4, events (2), (3) | (2Cn)^m pi^{1/2} <= u. n del_0 <= n^{-8}u^{27/4} <= u | OK |
| 4, lower bound | Take j with \|k_j\| = \|k\| and y with \|psi_j(y)\|^2 >= 1/n. Outside G_u: \|psi_j\|^2 > h_* on Q_y, the gap product with E_j in the first place is > pi, V on Q_y is not in Bad. So some site of Q_y has \|sum k_ipsi_i^2\| > \|k\|del_0. G_u does not depend on k, c_0, eta | OK |
| 4, result (a) | n . 2 rho m n^{m-1}eta/del_0 with 1/del_0 = e^{Cm^{d+1}}n^{9+3m}u^{-27/4} | OK (27/4 <= 7) |
| 4, result (b) | h_* = n^{-5}u^2, pi = n^{-m}u, del_0 = n^{-5-m}u^3: u+n^{2m+5}u^{-3}eta. So s < 1/4 | OK (exact recomputation in `exponents.py`) |
| 5, approximation | zeta = eta/(4W_1mM), so \|k.E-k.E'\| <= mM.2W_1zeta = eta/2. (L) with R = A^2Z: M^{Cd}e^{-mu A^2Z/2}zeta^{-2} <= e^{-Z}, because zeta^{-2} is only e^{(2A+C)Z}. Two equal E_j' would give two eigenvalues of H_D at distance <= C zeta: probability <= C n^2 zeta | OK |
| 5, sum | (3M)^m, e^{Cm^{d+1}}, u^{-7} <= e^{CZ}. m log n <= C(1+log A)Z. So P(Viol(m,M)) <= e^{-Z}+Cn^2zeta+2^{-m}(2M)^{-1}+e^{C(1+log A)Z-AZ}, and e^{-Z} <= 2^{-m}M^{-1}. The sum over m >= 1, M = 2^p is finite | OK |
| 5, end | An exceptional pair (m,M) has finitely many k and finitely many eigenvalues, no k.E is 0. There are finitely many such pairs, so one g works for all m. 2M <= 4\|k\|(1+max\|x_j\|) gives the form of (c). D is L_0(m)-regular because R >= A^2m^{d+1}log(m+1) | OK |

**Consequences in Theorems A and B.** A (iii): (b). A (iv): sum over k outside the fixed event G_u, tau > m-1. B (ii): D is a union of balls of radius C log(1/(h eta)), n is a power of a logarithm; for |c| > 1 divide by |c| first. B (iii): n ~ L^d, u = L^{-small}: loss d(2m+5). B (iv): m = b+2, so d(2b+9). All OK.

### 2.2 Attempts to break it, and tests (`audit-R0/R5.py`)

- *Step 1.* Seven cases (n <= 6, m <= 4, path and 2 x 3 grid, several k, also k = (1,...,1) and (1,-1,...)): the largest number of pairs (I,t) is exactly m(n-1)...(n-m+1), and the integral never exceeds this number times 2 eta.
- *Step 2.* n = 8, m = 3: the quotient of the two sides is 0.66 for eps = 0 (exact value (n-1)(n-2)/n^2) and smaller for eps != 0. The probability of a small product of gaps behaves like n^m pi times a power of log(1/pi).
- *Step 3.* 30 sites, m = 2 and 3, neighbouring eigenvalues, also almost symmetric potentials: for gap products from 1e-9 to 1, max_y|sum k_jpsi_j(y)^2| was at least 0.14|k| times the product. So the product is a reasonable quantity.
- *Does (c) prove too much?* If all sites in |x| <= X are used, m ~ X^d, and the pigeonhole principle gives values of size e^{-cm}. (c) allows e^{-Cm^{d+1}log m}. For fixed m the pigeonhole principle (differences of sums of m/2 eigenvalues) shows that the loss in the centres is at least dm/2; (b) has d(2m+5). No contradiction.
- *Eigenvalue pairs that do not depend on t, sets D with several components, m = 1, tuples with some k_j = 0.* No step fails. (For m = 1 there is no event (2).)

### 2.3 R1 and R2 for Theorem R5

Let x be a site where |psi| is maximal. Then |psi(y)|^2 <= |psi(x)||psi(y)| <= Q(x,y) for all y, without any factor 1/|psi(x)|. So the approximation by H_D works for all eigenfunctions with a maximum in |x| <= L, and Step 4 needs only the sites with |psi'(y)|^2 >= 1/n of the finite system. R2 is then not needed.

Law of gamma in Theorem B (iii), for centres defined by the maximum: let L = 2^i, K = 2^j <= |k| < 2K, R = C log(2LK/g), u = g^s(LK)^{-small}. The exceptional events have total probability <= C g^s. The violations have total probability <= C g^{1-3s-small} if tau > m-1 and tau_* > d(2m+5). So **P(gamma < g) <= C(s)g^s for every s < 1/4**.

### 2.4 What the paper should write out

1. Put the null set where H_D has a multiple eigenvalue into G_u, and say how the eigenvalues are labelled in Step 1 (ordered; analytic branches only for the order of the zero).
2. In B (iii) the set D and the event G_u depend on log|k|, so they are different for each dyadic shell of |k|, and u must contain a small negative power of K. Then tau > m-1 is still enough.
3. The E_j' are distinct (Minami for H_D), and D is L_0(m)-regular (R >= L_0(m)).
4. L_0 and the constants depend on s in (b), but not in (a) and (c).
5. Use the site of the maximum as centre from the beginning (2.3).

### 2.5 Optional improvements (my own, checked only by me)

1. *n^{2m+3} in the place of n^{2m+5} in (b).* In event (1) keep the weight |psi(y)|^2. The proof of Lemma 2 gives E sum_psi |psi(y)|^2 1{|psi(x)|^2 <= theta|psi(y)|^2} <= C theta^a. Sum over y in D and x in Q_y, and use Chebyshev: outside an event of probability <= C n L_0^d theta^a every normalized eigenfunction has a site y with |psi(y)|^2 >= 1/(2n) and |psi(x)|^2 > theta|psi(y)|^2 for all x in Q_y. (Otherwise the bad sites carry at least the mass 1/2.) So h_* = n^{-3}u^2, del_0 = n^{-3-m}u^3, and the loss exponent in B (iii) is d(2m+3).
2. *d(2m+2) for sites of the maximum.* There |psi|^2 >= c(log)^{-d} at the centre, so h_* = n^{-2}u^2 up to logarithms.

