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
NEW: `So here we do not claim that $S^\flat$ has density one; but its density is close to one if $\eta$ is small.`
