# AUDIT-PAPER-FULL-TORI-3: three new pieces of the paper on tori of full dimension, v03

Referee: bc-987df316 (hostile, independent). Text: my frozen copy `audit-paper-full-tori-3/v03-frozen.tex`,
sha256 `c27e2a876603c6e1f8666dad074a35bb2508259285f59c6866d3ff5896da0b02` (2271 lines).
Line numbers "l." are those of v03.tex. No git, no change of the author's files.

Order of work: Sections 2 to 10 were read first and **my own list of all places where scales are compared was
made before I read Section 11**. The part (c) below was written before I opened `AUDIT8-RATES.md`,
`BLIND13-RATES.md`, `CONSTRUCTOR5*` or the reports `AUDIT-PAPER-FULL-TORI-1/2`. The comparison is in Section 4.

---------------------------------------------------------------------------------------------------

## 1. (c) Theorem 3 and Section 11 (l. 230-246, 1930-2049)

### 1.1 Claim as stated
For f as in Theorem 2 and kappa > 2, for a.e. V there are tori with (a)-(g) of Theorem 1 (other numbers R_m, l_m,
rho_n, bounds of Proposition `prop:rates`) and with (i) rho_n >= exp(-(log|x_n|)^kappa) for all but finitely many n, or with
(ii) |U(theta)_x| <= e^{-c|x|}, e^{-c'|x_n|} <= rho_n <= e^{-c|x_n|} for all but finitely many n, 0 < c < c' depending
only on d, p, nu. The proof replaces R_m, l_m, vr_m = e^{-Theta_m} and the strips by general ones with (S1)-(S5).

### 1.2 Step-by-step check

| step | result |
|---|---|
| A_0 >= 10^6 beta_3 (l. 1937) | OK: A_0 = 10^4 p(10 beta_3 beta_2 + 2), beta_2 >= 10 |
| order of the constants: scales, a, A_1, (N, N_*), (b_j), then kappa_i, then L_0 | OK, no circle: b_j contains N_*, which depends only on A_1; the kappa_i depend on a, A_1, b_j; the scales do not depend on kappa_i |
| old scales satisfy (S1)-(S5) (l. 1959) | OK |
| "Good potentials and products" | OK: only R_m >= 100^m L is used; the constants in (Loc), (P5) are uniform |
| "Cells" (Kvar) | OK. n with psi_n(x) != 0 has q(n) >= q-1, at most C R_j^d of them for q(n) = j, so the variation of K_x is <= C k_* R_{q-1}^{d-a((p+4)d+10)} <= C k_* R_q^{d/a-(p+4)d-10} <= k_* R_q^{-(p+2)d-1}. **This is the one place where a large ratio R_q/R_{q-1} would really break the old text; it is in the list.** |
| "Distances" | OK: R_m-l_m >= 0.95 R_m, R_{m-1}+2l_m <= 0.11 R_m; all the distances are >= 0.84 R_m (Lemmas `modes`(c), (d), `modesp`(c), `openp`(b), Step 2) or >= 0.94 R_{q-1} (Step 1) |
| "Powers of the radii" | OK; the largest shift that occurs is 2: log R_{m+2} against Theta_m (l. 873, 1233, 1357, 1706, 1896) |
| "Strips" | OK: s' = s^{(m)}-(2N+4J)sigma^{(m)}, s^{(m+1)} = s'-2 sigma^{(m)}; the sum of all losses is <= str_q/2; 2 sigma_n < s_n holds since b_j <= 1/(4N_*) |
| "Consecutive stages" | OK: r_fin = vr^{2J beta_2+2} >= vr_+^{1/(10^4 p)} is exactly A_0 Theta_m <= Theta_{m+1}; (2 vr^{beta_3})^{10 A_1} <= vr^{9 beta_3 A_1} |
| "Boundary terms" (S4) | OK: nu l_m >= Theta_{m+2} >= A_0 Theta_{m+1}. I checked every comparison of e^{-nu l} with a power of vr (list in 1.3). Largest needs: nu l_m/2 >= (4 beta_3+...) Theta_{m+1} and nu l_{m+1}/4 >= max(2 beta_3+21, 3 beta_3) Theta_{m+1}; available: 10^6 beta_3 and 2*10^6 beta_3 |
| "The end of the proof" (b), (e), (f), (g) | OK. Number of shell modes also if l_q > R_{q-1}: (2R_{q-1}+4l_q+1)^d-(2R_{q-1}+1)^d <= C_d l_q R_q^{d-1}; the sum over q uses 2l_m <= l_{m+1} |
| Lemma `lem:bad` (l. 1996-2012) | OK: log(1+j^2R^{d+1}) <= (d+2)log R+2 log j; if sigma >= 2c_1 log R the term is negative; otherwise c_1 log R + c_1 log^+(c_1/sigma); C_1 = 20c_1 since sigma = b Theta/10 |
| (xnm), l. 2016 | OK, also for shell modes (support in B_{m-1} u B_m) and for every choice of the maximum point |
| case (i), (S1)-(S4) | OK |
| case (i), (S5) | OK: sum b_j <= (1+delta)/(8N_*) <= 1/(4N_*); second condition from Theta_q >= 5/delta; theta = (1+delta)/(kappa'-1) < 1 iff delta < kappa'-2, and delta <= (kappa'-2)/2. If Q_m is not empty then m >= (log L/C)^{1/theta}, and exp(C m^theta) << a^{kappa' m} |
| case (i), conclusion | OK: log R_m = a^2 log R_{m-2} <= a^2 log|x_n|, and kappa' < kappa absorbs a^{2kappa'} |
| case (ii), (S1)-(S5) | OK; (S2) and (S4) with equality |
| case (ii), conclusion | OK: c_0|x_n| <= Theta_m <= nu eta |x_n|; c = c_0/3 = nu eta/(3A_0^2) depends on d (through eta = c_d), p, nu; c' = nu eta. p = 1: A_0 = 6.0002*10^8, c <= 4.7*10^{-20} < 10^{-19} |
| limits (1), (2) (l. 2045-2048) | OK (b_j >= c j^{1-kappa} for all large j, because log R_{q+1} <= C log R_q) |

### 1.3 Is the list of places complete?
My list, made before Section 11 was read; "in list" = named or covered by a general sentence of the proof of Proposition `prop:rates`.

| place (v03) | what is compared | follows from | in list? |
|---|---|---|---|
| l. 378 | rings are l_*-regular: R_m-R_{m-1} >= l_* | (S1) | **no** (trivial) |
| l. 389, 895, 1726 | r_fin >= vr_+^{1/(10^4p)} | (S2) | yes |
| l. 437, 690 | sums over m of R_m^{-1} | (S1) | yes |
| l. 446-462, 497-521 | h_m << g_m; variation of psi_n^2 | same m; exponent with a | yes |
| l. 473 | O_m, I_m disjoint | (S1) | yes |
| l. 494-510, 570, 1605 | vr_{m-1}^{1/2} R_m^C small, against g_m | (S3) | yes |
| l. 504, 517 | R_m^C e^{-4 nu l_{m-1}}, l_{m-1} <= l_m | (S3), (S4), (S1) | yes |
| l. 572-578, 1629-1635 | R_{m+1}^C e^{-2 nu l_m} against g_{m+1}; distances R/2 | (S3), (S4), (S1) | yes |
| l. 697-700 | strips >= str_q/2 >= 4; sigma_m <= sigma_n^{(m)} | (S5) | yes |
| l. 704-716 | log cal L_m << Theta_m | (S5) | yes |
| l. 729, 1128, 1748 | Q_m, cal L_m, sigma_m^{-1} against vr_m | (S3), (S5) | yes |
| l. 868-873, 1703-1706 | R_{m+1}^C vr_{m-1}^{0.05}; e^{-nu l_m/2} against vr_{m-1}^{1/2} | (S3), (S4) | yes |
| l. 885, 1713 | h(x') = 0 for x' next to La_m: l_{m+1} <= R_{m+1}-R_m | (S1) | **no** (trivial) |
| l. 885, 1713 | P^bdy: (4 beta_3) Theta_{m+1}+... <= nu l_m/2; Y | (S4) | yes |
| l. 1719 | 3 nu l_+ against 2 nu R_+ | (S1) | yes (l_m <= R_m/20) |
| l. 939, 1751, 1816, 1858-1874 | R_{m+2}^C vr_+^{-2} e^{-nu l_+/2} | (S3), (S4) | yes |
| l. 973, 1763, 1775 | R_+^C e^{-nu l_m} against vr^{beta_3/2} | (S4) | yes |
| l. 1072, 1813 | class (C) | (S4) | yes |
| l. 1098, 1840 | |x_{a''}-x_a| >= R_+/2 | (S1) | yes |
| l. 1111-1118, 1846 | e_N <= vr_{m+2}^{9 beta_3} | (S2), upper bound | yes |
| l. 1132, 1848 | g_{m+1}/2-2vr_+^{0.95} >= e_j^{1/(50(p+1))} | (S3) | yes (general sentence) |
| l. 1211-1214, 1233, 1896 | vr_{q'-1}^{0.7} against |hB_q|^{-p}, q'-1 >= q-2 | (S3) | yes |
| l. 1218 | (Kvar) | (S1), kappa_2 | yes |
| l. 1226, 1892 | vr_{q''}^{0.9} <= vr_q^{p+1} vr_{q''}^{1/2} | (S2) | yes |
| l. 1251-1255, 1911-1918 | measure R_{m+1}^C vr_m^{2/p} <= R_m^{-1} | (S3) | yes |
| l. 1258 | Borel-Cantelli in L = 2^i | only C/L | yes |
| l. 1285-1313, 1923 | c_{m+1}, sum of 2c_m <= 1/8, convergence | (S2), (S3) | yes |
| l. 1326-1331 | e^{-nu l_m/2} against vr_{m+1}^{0.8} | (S4) | yes (general sentence) |
| l. 1339, 1357-1365 | R_q^C vr_{m+1}^{0.4} <= vr_q^{10}; R_q^C vr_{q-2}^{110} <= vr_{q-2}^{108} | (S2), (S3) | yes (general sentence) |
| l. 1393-1412 | Steps 1, 2 | (S1), (S3), (S4) | yes; the thickness R_m-R_{m-1} >= (3/4) l_m (l. 1406) is not a distance "R_m/2", but trivial |
| l. 1416-1452 | Steps 3, 4, (b), (d), (e), (f) | (S3), (S4) | yes |
| l. 1455 | number of shell modes | (S1) | yes |
| l. 1457-1461 | maximum points: R_m-3l_m and R_{m-1}+3l_m increase with m; e^{-nu l_{q-1}} << |hB_q|^{-1/2} | (S1), (S3), (S4) | **no** (trivial) |

**Answer: the list is complete up to three uses of (S1) that are immediate** (l. 378; l. 885/1713; l. 1406/1461).
I found no place where a relation is used that does not follow from (S1)-(S5).

### 1.4 Points that I attacked in particular
1. *Lemma `lem:prod` in case (i).* With the old decrements 1/(8N_* j^2) the condition (S5) is **false** for 2 < kappa' <= 3
   (log R_q <= C m^{2/(kappa'-1)} with an exponent >= 1). The text changes the b_j to j^{-1-delta}, delta < kappa'-2; this is
   necessary and sufficient. Numerical check with all constants: script `b_calL.py`.
2. *(Kvar) in case (i).* Broken with the old kappa_2, repaired by the factor a. OK.
3. *Exponential case.* The second estimate in (negl) is false; I looked for a comparison with an unspecified constant C in
   the exponent of vr against e^{-nu l}: there is none. vr_{m+2} is never compared with e^{-nu l_m}, although (S4) would allow it
   with the factor 1.
4. *Shell modes in (i), (ii).* |x_n| can be close to R_{m-1} or even R_{m-2}, although rho_n is of the size vr_m: two steps of
   the ratio are lost. Case (i): absorbed by kappa' < kappa. Case (ii): this is the factor A_0^2 between c_0 and c'. OK.
5. *l_m > R_{m-1} in case (ii)* (if eta > 1/A_0): in-modes fill a region larger than La_{m-1}. No statement uses l_m <= R_{m-1};
   the counts are C_d l_m R_m^{d-1}. OK.
6. *m = 0:* Theta_0, l_0 occur in (f), (S3) with m = 0 gives C log R_2 <= Theta_0. OK.

### 1.5 Computations
- `a_scales.py` -> `a_scales.txt`: (S1)-(S4) and 32 inequalities of the table in logarithmic form, p = 1, 2, 3, d = 1, 3,
  m = 0..39, every unspecified constant C replaced by 10^6; case (i) with kappa = 2.1, 2.5, 3, 6, and case (ii). No failure.
  In case (ii) the worst quotient (needed/available) for the boundary terms is 8.0*10^{-6} (P^bdy in (eq:sizesp), p = 1).
- `b_calL.py` -> `b_calL.txt`: (S5). Case (ii): max_m log cal L_m/Theta_m < 10^{-5000} for L = 10^{30}. Case (i): log log cal L_m/log Theta_m
  tends to 0 with the new b_j for all kappa tested (2.2, 2.6, 3, 5), and is unbounded with the old b_j for kappa' = 2.1, 2.3, 2.5.

### 1.6 Verdict on (c): **VALID WITH MINOR FIXES** (all optional; no error, no gap)

**Texts for the writer.**

(c-1) l. 1976, completeness of the list.
OLD: `are still at least $\frac12R_m\ge10\ell_m$. It is possible that $\ell_m>R_{m-1}$; this does no harm.`
NEW: `are still at least $\frac12R_m\ge10\ell_m$. Moreover, $R_m-R_{m-1}\ge0.99R_m$ is larger than $\ell_*$ and than $\ell_m+1$; this was used for the regularity of the rings, for $\mathsf h(x')=0$ in Section~\ref{subsec:sizes} and for the supports in Step~2 of the proof of Proposition~\ref{prop:eigen}. The numbers $R_m-3\ell_m$ and $R_{m-1}+3\ell_m$ increase with $m$, as was used for the maximum points in~(g). It is possible that $\ell_m>R_{m-1}$; this does no harm.`

(c-2) l. 2043, a statement that is true but not proved (we have only an upper bound for the number of shell modes).
OLD: `So here the set $S^\flat$ does not have density one, but its density is close to one if $\eta$ is small.`
NEW (first version, sent 20:27): `So here we do not claim that $S^\flat$ has density one; but its density is close to one if $\eta$ is small.`

(c-2) in a sharper form, after the comparison in Section 4 (use this one, not the sentence above):
NEW: `So here we do not claim that $S^\flat$ has density one; but at least the fraction $1-C_d\,\eta$ of the modes of each set $S_m$ belongs to $S^\flat$.`

---------------------------------------------------------------------------------------------------

## 2. (b) Theorem 1(g), l. 184-188, proof l. 1276, 1338-1349, 1451-1453

**Claim.** There is S^flat, independent of tau, with |<phi_n,u(t)> - rho_n^{1/2} e^{-i(theta_n+omega_n t)}| <= rho_n for all
n in S^flat and all t, and so 99/100 rho_n^{1/2} <= |<phi_n,u(t)>| <= 101/100 rho_n^{1/2}.

| step | check |
|---|---|
| (toUq), l. 1338 | supp psi_n in La_q for n in S^(q). The later stages change U_q on La_q by at most sum_{m>=q} R_q^C vr_{m+1}^{0.4}, and 0.4 Theta_{q+1} >= 0.4 A_0 Theta_q >> 10 Theta_q + C log R_q. OK |
| (qprime), l. 1341-1343 | Phi^{nf} moves q_{n'} at most by 8 vr_q^{1/2} c_q with c_q = vr_{q-1}^{120} vr_q^{1/2} (eq:moves), that is 8 vr_{q-1}^{120} vr_q. Phi^{(q)} moves theta and y at most by vr_q^{200}; since rho^{1/2} >= vr_q^{1/2} this moves q_{n'} by <= vr_q^{199}. OK. This is the whole gain against v02: there the bound c_q rho_n^{1/2} had been used, now the factor vr_q^{1/2} of (ii) is kept |
| projection, l. 1346-1348 | n in S^(q) is not a shell mode, so n is in N_q \ (I_q u O_q). On B_q u is the sum of q'_{n'} psi^b_{n'} over n' in W_q = (N_q \ I_q) u Y_q^*. psi_{n'} (n' in N_q, also n' in O_q) is orthogonal to psi_n for n' != n. For n' in Y_q^* the part of psi^b_{n'} on B_q is a combination of psi_a, a in I_q; orthogonal to psi_n. psi_n vanishes off B_q. So <psi_n,U_q> = q'_n exactly. OK. This holds with the matrix fB (with b), not only with fB^0 |
| l. 1348 | vr_q^{10} + C vr_{q-1}^{120} vr_q <= vr_q/2 <= vr_q^{1/2} rho_n^{1/2}/2, because vr_q <= rho_n. So g_n = 0, |h_n| <= vr_q^{1/2}/2; and vr_1^{1/2} <= 2 vr_0^{100} by (S2). OK for q = 1 too (Y_1^* is empty) |
| l. 1276 | the statement of Proposition `limit`(c) is what is proved. OK |
| (replace), l. 1441 | ||phi_n-psi_n|| <= e^{-nu l_{m-1}} <= vr_m/2 and ||U|| <= 1. In general scales: nu l_{m-1} >= Theta_{m+1} >= A_0 Theta_m, (S4). OK, also for m = 1 |
| l. 1453 | rho_n^{1/2}|h_n| <= vr_m^{1/2} rho_n^{1/2}/2 <= rho_n/2; plus vr_m/2 <= rho_n/2. Sum <= rho_n. It is used for theta+t omega, so for all t. OK |
| second estimate | rho_n <= rho_n^{1/2}/100, because rho_n <= 2 vr_1. OK |
| S^flat does not depend on tau | shell modes are determined by the cell of V. OK |
| (g) for every p (Section 9) and for the endpoint argument (Section 10) | the two bounds that are used are sum_j |||F_j||| <= vr_m^{200} and c_{m+1} = vr_m^{120} vr_{m+1}^{1/2}; both are proved there (beta_3/4 >= 150). OK |
| (g) with the scales of Section 11 | (toUq) from (S2), (S3), (replace) from (S4). OK |
| comments (1), (3) after Theorem 1 | "the relative error in (g) is only rho_n^{1/2}" is right. OK |

*Can the estimate be true in this strength?* Yes. The coupling of a non-shell mode of ring q to the old modes is e^{-nu l_{q-1}},
smaller than every power of vr_q; the coupling to modes of the same ring is cubic, so the deviation of q'_n from the pure oscillation
is of the third order: |q'_n - rho_n^{1/2} e^{-i theta_n}| <= C R^C rho_n^{3/2} for the modes of the same ring. The bound rho_n is weaker than that.
So nothing is claimed that the first order of perturbation theory contradicts. For the shell modes the statement is false in general
(157 times rho_n^{1/2} in the runs of AUDIT7, 10 times in mine), and the text excludes them.

**Verdict on (b): VALID.** No text has to be changed.

---------------------------------------------------------------------------------------------------

## 3. (a) Proposition 1(a), l. 310-365: localization for 32 d^2 D_0 |eps| < 1

**Claim.** If 32 d^2 D_0|eps| < 1, then (Loc) holds for all finite sets, with mu_* = log(1/q), q = 2d D_1 |eps|^{1/2}, D_1 = (8D_0)^{1/2},
C_loc = D_0(2V_*+4d|eps|).

| step | check |
|---|---|
| (apriori), l. 341-345 | the largest integral has the density D_0 on |t| <= 1/(2D_0): D_0 * 4 * (2D_0)^{-1/2} = (8D_0)^{1/2}. OK. Valid for every real v, so also conditionally on the other V_x |
| q < 1 | q^2 = 4d^2 * 8D_0 * |eps| = 32 d^2 D_0|eps|. OK |
| invertibility, l. 341 | coefficient 1 of the monomial Prod V_x. OK |
| Schur formulas, l. 347-350 | right (signs too); the inner matrix does not depend on V_x; the first formula has the form (V_x-v)^{-1} with real v |
| induction, l. 351-355 | (sum)^{1/2} <= sum of the roots; at most 2d neighbours x'; |x'-y| >= |x-y|-1; q < 1 is needed to replace |x'-y| by the smaller number |x-y|-1. |La| = 1 is contained in the first formula. The estimate is for a fixed E, for almost every V. OK |
| Lemma `ef`, Step 1 | the discriminant is not identically zero. OK. Measurability of the sums: OK |
| Step 2 | F'(E) = 1+eps^2 ||(H'-E)^{-1}chi||^2 = |psi(x)|^{-2}. OK. Conversely F(E) = V_x gives an eigenvector with psi(x) = 1 before normalization. OK. If E is in spec(H') and psi(x) != 0: subtraction of the two equations gives (V_x-V~_x)psi(x)psi~(x) = 0, so at most one value of V_x for each of the finitely many E. OK |
| (sumF) | |psi(x)|^{3/2}|psi(y)|^{1/2} = |psi(x)|^2 |eps((H'-E)^{-1}chi)(y)|^{1/2} = F'(E)^{-1}|...|^{1/2}. OK |
| Step 3 | F is increasing on each interval; the substitution V_x = F(E) cancels F'(E)^{-1}; all eigenvalues are in I. OK. x is fixed, y != x, so y is in La\{x}. OK |
| l. 357 | |eps((H'-E)^{-1}chi)(y)|^{1/2} <= |eps|^{1/2} sum over x' of |G(x',y)|^{1/2}: |eps|^{1/2} 2d D_1 q^{|x-y|-1} = q^{|x-y|}. OK. Fubini: (fm) holds for every E and almost every V, and is integrated over I. OK |
| Cauchy-Schwarz | E sum a_n b_n <= (E sum a_n^2)^{1/2} (E sum b_n^2)^{1/2} with a_n^2 = |psi_n(x)|^{3/2}|psi_n(y)|^{1/2}. OK |
| x = y | sum_n psi_n(x)^2 = 1 <= C_loc, since 2V_* D_0 >= 1. OK |
| constants | |I| = 2V_*+4d|eps|. Uniform law on [-1,1]: D_0 = 1/2, condition |eps| < 1/(16d^2). OK |
| uniformity | C_loc and mu_* do not depend on the set: this is what (Loc) needs for all cubes and rings. OK |

*Computation.* `c_loc.py` -> `c_loc.txt`: (1) the identity of Lemma `ef` before taking the expectation, 4 sites, integral over V_x against
integral over E: 1.718403 and 1.718402. (2) Monte Carlo for the uniform law, 32d^2D_0|eps| = 0.99 and 0.5, d = 1 (12 sites) and d = 2 (5x5):
the left side of (Loc) divided by the bound is at most 0.95 (x = y) and at most 0.29 (x != y); for (fm) with x != y at most 0.50. For (fm) with x = y
the bound is nearly attained (exact value sqrt(1+v)+sqrt(1-v) <= 2 = D_1); the observed quotients 1.003 to 1.017 are sampling noise, |G|^{1/2} has no variance.

**Verdict on (a): VALID.** No text has to be changed.
*Literature.* The method is the one of Aizenman-Molchanov (1993), and the passage from fractional moments to eigenfunctions through the variable V_x
is standard (Aizenman 1994; Aizenman, Schenker, Friedrich, Hundertmark 2001). The text cites [AM93] for the first part. The second part has no
citation; one could add "this argument is well known", but nothing is claimed as new. Optional.

---------------------------------------------------------------------------------------------------

## 4. Comparison of (c) with AUDIT8-RATES.md and BLIND13-RATES.md (read after the first verdict was sent, 20:27 VM time)

### 4.1 AUDIT8-RATES.md (audit of the author's Section 16, with the older condition nu l_m >= 100M Theta_{m+2})
Its list has 28 rows and the items 29-31, mine 33 rows. **No comparison of scales is in one list and not in the other**, up to these points:

| point | AUDIT8-RATES | this audit | effect on the paper |
|---|---|---|---|
| regular rings for (P5) | item 35, M1 | l. 378 | text (c-1) |
| h(x') = 0, thickness, maximum points | not named ("item 30: no place needs l_{m+1} <= R_m") | l. 885/1713, 1406, 1461 | text (c-1) |
| exact need in the boundary terms | nu l_m >= 3801 Theta_{m+1} (cubic), 8M Theta_{m+1} (all p), M = beta_3 | nu l_m/2 >= (4 beta_3+...) Theta_{m+1}: the same number 8 beta_3 | the simplified (S4) is enough by a factor of about 10^5 |
| "for every C" in the second estimate of (negl) is false in case (ii) | item 33 (R2) | 1.4, point 3 | the paper no longer uses it there: OK |
| l_m > R_{m-1} | item 30, 46 | 1.4, point 5 | see the next lines |
| lower bound for L from (S5) | log L_0 about 10^{7.5}, 10^{19}, 10^{126} for kappa = 3, 2.5, 2.1; case (ii) L >= 10^{22} | consistent (case (ii): true for 10^{30}, false for 10^{20}) | none |

**One point that I had not seen** (its item 46). In case (ii) the shell of width l_m = eta R_m = eta A_0 R_{m-1} outside of La_{m-1} is much larger than
La_{m-1} if eta A_0 >> 1. So for r = R_{m-1}+l_m almost all modes with |x_n| <= r are shell modes. The estimate |S_m \ S^flat| <= C_d eta |S_m| is
true, but it is a statement on the sets S_m only; for all cubes one needs eta << 1/A_0. Therefore "its density is close to one if eta is
small" should name the sets S_m. This is the sharper form of (c-2) above. (In case (i) and in Theorem 1 l_m << R_{m-1}, so there is no such difference.)

### 4.2 BLIND13-RATES.md, sections 0-5 (independent proof from the statement)
A different proof: thin rings (ratio of the radii close to 1), one Birkhoff normal form of a fixed order for all modes, one KAM step per ring, all modes
tangential. So its list of 21 places is not a list of the same places, but the kinds of comparisons are the same: numbers of sites against powers of the
amplitudes, cells against gaps, tails against amplitudes, widths against the thickness of the rings (its (S4): exactly the point missing in the list of the paper),
strips against losses, number of vectors k, response of a mode at a jump of the actions.
- Its conditions: Theta of ring m <= nu l_{m-1}/(M+D), against Theta_{m+1} <= nu l_{m-1} in the paper; (log R_m)^2/Theta_m -> 0, against (S5). In both
  proofs kappa > 2 comes only from the strips: about log R_m levels at which C log R_m has to be paid for each unit of |k|. In both proofs all other conditions need only kappa > 1.
- Result: (i) for every natural a >= 2 with exp(-a^{2kappa}(log|x|)^kappa) <= rho_n^0 <= exp(-(log|x|)^kappa); this implies Theorem 3(i) (take kappa' < kappa).
  (ii) for every natural A >= 2 with a rate of order 10^{-12} mu for p = 1, A = 2. So both parts of Theorem 3 are confirmed for (a)-(e). It does **not** contain
  (f) and (g) of the paper (it has the Fourier coefficient for every n, not the estimate for all times).
- No contradiction with Section 11.

### 4.3 Text for the section on provenance (optional)
v05 has already changed the paragraph on Theorem 3 (l. 2078). The last sentence can be completed.
(c-3) OLD: `For this paper the conditions on the scales were checked again at all places where they are used; condition (S4) was simplified, and the widths $\ell_m$ in case (i) were changed.`
NEW: `For this paper the conditions on the scales were checked again at all places where they are used; condition (S4) was simplified, and the widths $\ell_m$ in case (i) were changed. This form of the proof was audited by a third agent, who had made his own list of these places before he read the section. He found it valid; three simple uses of (S1) that he missed in the text have been added.`

---------------------------------------------------------------------------------------------------

## 5. Overall verdict on the three pieces

| piece | verdict |
|---|---|
| (a) Proposition 1(a) | VALID, no change |
| (b) Theorem 1(g), error rho_n | VALID, no change |
| (c) Theorem 3, Section 11 | **VALID WITH MINOR FIXES**: (c-1), (c-2) sharper form, (c-3); all optional |

*Does it answer the question?* (c) is an extension of Theorems 1 and 2 to other laws of the actions; it does not change the answer to the problem of the sheet.
Everything is relative to (Loc) and to the quoted estimate (P5), as the paper says.

The three most serious points:
1. (c-1): three uses of (S1) are not in the list of places (they are immediate).
2. (c-2): in the exponential case the density of S^flat is close to one only along the sets S_m, not in all cubes, if eta A_0 is not small.
3. No third point of this weight. The place where I would look first for an error is (Kvar) with the factor a (l. 1974) and the choice of the b_j in case (i); both are right.

Limits: one AI referee; no human has checked this. v05 differs from v03 in my passages only at l. 2046 (three added sentences on the limit kappa > 2; they are right). The rest of the
paper was read for the list of the places, not audited again.
