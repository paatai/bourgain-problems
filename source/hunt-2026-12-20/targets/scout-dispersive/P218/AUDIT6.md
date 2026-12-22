# AUDIT6: hostile audit of CONSTRUCTOR6.md (Theorem F, Corollary G: d = 1, every eps != 0)

Auditor: referee agent, 22 December 2026. AI-generated. First version 15:50 UTC. **FINAL version, 15:54 UTC** (second reading; verdicts unchanged; new: Section 10 on the blind reconstruction `BLIND8.md`).
Text: `audit6/CONSTRUCTOR6-frozen-1515.md`, sha256 `b599d03f58b0bd4a53ace54ea811814b0b07d89c88a680ba353cf409b1201958` (identical to `CONSTRUCTOR6.md` at 15:21 UTC).
Used and not audited again: Theorem D of `CONSTRUCTOR4.md` (my report `AUDIT4.md`: valid with minor fixes) and (P4) = Theorem B (iii) of `CONSTRUCTOR2.md` (two audits, no independent reconstruction).

## 0. Result

| statement | verdict |
|---|---|
| Lemma 1 and Corollary 2 (d = 1, every eps != 0: p-dominant modes exist, their centres have positive lower density) | **VALID WITH MINOR FIXES** (one line on measurability). Independent of (P4) |
| Lemma 3 (twist for p-dominant modes) | **VALID**. For Z_1 independent of (P4) |
| Theorem F (case (I) of Theorem D with "p-dominant" in the place of "theta_p-good") | **VALID WITH MINOR FIXES**, conditional on (P4) and (L), as Theorem D |
| Corollary G (d = 1, i.i.d., bounded density of compact support, every eps != 0, all p, a.e. V) | **VALID WITH MINOR FIXES**, conditional on (P4); (L) is a theorem from the literature here |

I found no error and no gap. I derived every step again by hand (two passes) and tested Lemma 1, Lemma 3 and a complete torus on dominant, not good, modes with programs of my own.

**The three most serious points**

1. **All solutions in Corollary G hang on (P4).** For small |eps| the bare existence of almost-periodic solutions has a second proof in this project that does not use (P4) (`CONSTRUCTOR5-independent.md`). For arbitrary eps there is no such second proof: the blind reconstruction (Section 10) confirms Theorem F and the existence of dominant modes, but it takes (P4) as given, too. If (P4) fell, only the statement on dominant modes would be left of Corollary G (Section 7). The label must say so.
2. **The comparison with Liu and Wang is not fair as it stands, and the same mistake is in all texts of the project (my AUDIT4.md included).** We all read the arXiv version of 2022. The published paper (Comm. Math. Phys. 405 (2024) 272) is different: its Theorem 7.1 holds in **every dimension d >= 1** under three conditions on H (localization, Wegner, Minami), "satisfied in arbitrary dimensions at high disorder" (Remark 16 there). So "Liu and Wang, d = 1" is wrong as a description of what is known. Moreover they excite **any** b eigenfunctions with centres near b given separated sites; there is no condition like dominance. (Section 5.)
3. **Dominant modes are very rare for large |eps|.** In a test with V uniform on [0,1] the share of 1-dominant modes is 0.9 % for eps = 0.25, 0.014 % for eps = 0.5 and 0.022 % for eps = 1 (Section 4). Corollary G is an existence theorem for special, very sparse initial data. It must not be described as "localization for the nonlinear equation at arbitrary disorder".

## 1. Claim as stated

Setting as in `CONSTRUCTOR4.md`: H = eps Delta+V on l^2(Z^d), (NLS) i u_t = Hu+lam|u|^{2p}u, p >= 1 an integer, lam != 0 real, (L) = simple pure point spectrum and E sum_n|psi_n(x)||psi_n(y)| <= C_L e^{-mu|x-y|}. The centre x_n is a maximum of |psi_n|. The mode j is p-dominant if

(0.1) 4(p+1) sum_x psi_j^{2p}psi_n^2 <= tau_j := sum_x psi_j^{2p+2} for all n != j.

**Theorem F.** Assume (L), d >= 1. For almost every V and all p, lam: let S = {s_1, s_2, ...} be an infinite set of p-dominant modes with |x_{s_1}| >= R_0(V,p), |x_{s_{i+1}}| >= 2|x_{s_i}|. Then all conclusions of Theorem D, case (I), hold: for 0 < delta <= delta_0(V,p,lam) and all y in prod[eta_s,2eta_s], eta_s = delta^2e^{-4a|x_s|}, outside a set of normalized measure <= C delta^{2p}, there is an invariant torus on which (NLS) is a linear flow with rationally independent frequencies omega_s(y), exponentially localized, close to the torus of the linear equation.

**Corollary G.** d = 1, V_x i.i.d. with a bounded density of compact support, eps != 0 arbitrary. For almost every V and all p, lam: the centres of the p-dominant modes have positive lower density, and (NLS) has solutions that are almost periodic in time with infinitely many rationally independent frequencies and satisfy sup_t|u(t,x)| <= C delta e^{-a|x|}.

## 2. Does it answer the sheet's question?

Question of Bourgain and Wang (2008): time almost-periodic solutions of the nonlinear random Schroedinger equation. Their equation has small hopping. So Corollary G is not needed for the answer; it goes beyond the question in one direction (d = 1: no smallness of eps) and is more special in another (dominant modes in the place of good modes, which are the typical ones for small eps). The stronger question of Bourgain (2006) ("on a full set of frequencies") stays open, as in Theorem D: the tori are not of full dimension.

## 3. Step-by-step check

### 3.1 The centres and (0.0) (place 3)

| no. | step | result |
|---|---|---|
| 1 | Q(x,y) = sum_n abs(psi_n(x)psi_n(y)) <= C(1+abs(x))^{d+1}e^{-mu_1 abs(x-y)} a.s. | OK. Take the expectation of sum_{x,y}(1+abs(x))^{-d-1}e^{mu_1 abs(x-y)}Q(x,y) |
| 2 | (0.0): abs(psi_n(x_n))^2 >= c(1+abs(x_n))^{-1} | OK. abs(psi_n(y))^2 <= abs(psi_n(x_n)psi_n(y)) <= Q(x_n,y), because x_n is a maximum; so half of the mass is in the ball of radius C'log(2+abs(x_n)). In fact c(log(2+abs(x_n)))^{-d} |
| 3 | (P3) | OK, by division; A_0 = d+3/2 |
| 4 | (P2) | OK. By (0.0) and sum_npsi_n(y)^2 = 1 at most C(1+abs(y)) centres are at y |
| 5 | (P4) for the new centres | OK. With x'_n the centre of `CONSTRUCTOR2.md`: abs(psi_n(x'_n)) >= c(1+abs(x'_n))^{-(d+1)/2} and (P3) give abs(x'_n-x_n) <= C log(2+abs(x_n)), so the maxima of 1+abs(x_n) and of 1+abs(x'_n) over a tuple are comparable and only the constants change |
| 6 | the proof of Theorem D uses only (P1)-(P4) of the centres | OK. I looked for every use of x_n in Sections 1 to 6 of `CONSTRUCTOR4.md` |

### 3.2 Lemma 1 (place 1)

| no. | step | result |
|---|---|---|
| 7 | Step 1: phi = t^{1/2}e^{-chi abs(x)}, 2eps sinh chi = h, t = tanh chi, is the only eigenfunction of H_*; E_*-v_0 = 2eps cosh chi | OK. norm^2 = t coth chi = 1. A decaying solution needs abs(E-v_0) > 2eps and h = eps(1/r-r) > 0, so r = e^{-chi}. The threshold energies have no l^2 solution. Hence the spectrum on the complement of phi is [v_0-2eps,v_0+2eps]; dist(J, this band) >= rho because rho < (E_*-v_0-2eps)/2 |
| 8 | Step 2, (1.1), by contradiction and compactness | OK. H^{(i)}f -> H_*f for finitely supported f whatever V does outside [-N_i,N_i]; uniform norm bound; so strong convergence of f(H^{(i)}) and weak convergence of mu_x. First statement: open sets. Second: compact J. Third: the energies E_i lie in the compact set I_0; E_i in I_0\J implies E' != E_* since E_* is an inner point of J; then mu*_x({E'}) >= vt, impossible. The constants N_1, eta_1 depend on R, vt, rho only |
| 9 | Step 3: for fixed real E the decaying solution on {N,N+1,...} exists a.s., is unique, u(N), u(N+1) != 0 a.s. | OK. Positive Lyapunov exponent for every real E (Fuerstenberg; the law has more than one point in its support), then Oseledec-Ruelle. u on {N+1,...} depends on V_x, x >= N+2, only, and u(N) = 0 prescribes V_{N+1} |
| 10 | Step 3: the law of M_+(E) does not depend on N | OK, shift invariance |
| 11 | Step 3: joint measurability in (E,V) | OK. q_L is the smallest eigenvalue of a 2x2 matrix that is continuous in (E,V); q_L increases; if sup q_L < infinity, a limit point of the minimizers is in l^2; by uniqueness the minimizers converge up to signs |
| 12 | Step 4: Neumann series, 0 < eps K_E(x,y) <= r^{abs(x-y)+1}/(2(1-r)), (1.3) | OK. D_0 > 2eps+rho/2, so r <= 2eps/(2eps+rho/2) < 1 **uniformly in eta < rho/2**; at most 2^k paths of length k. a_N, c_N depend on E, V_1..V_N only. (1.3) also checked by machine on 120 random samples (relative error 10^{-12}) |
| 13 | Step 5: P(E in B given V_x, 1 <= abs(x) <= N) <= pi_N(E) -> 0 | OK. 1/m_+ = (E-V_{N+1})/eps-u(N+2)/u(N+1), and the last quotient depends on V_x, x >= N+2. The interval for 1/m_+ has length c_N 2vz/(1-vz^2) <= (8/3)c_N vz. c_N depends on E and V_1..V_N, which are fixed by the conditioning; V_{N+1}, V_{N+2}, ... are independent of them. pi_N(E) = 2P(M_+(E) > r^{-N/4})+Cr^{N/4} is measurable in E |
| 14 | Step 5: E(abs(B) given ...) -> 0 uniformly | OK, Fubini and dominated convergence; eta is fixed here |
| 15 | Step 6: B is independent of V_0; int mu_0^{(v)}(B)dv = abs(B) | OK. B depends on (V_x)_{x != 0} only, so spectral averaging applies for fixed (V_x)_{x != 0}; then multiply by the indicator of {abs(V_x-v_0) < eta, 1 <= abs(x) <= N} and divide by P(A_{N,eta}) = P(A')P(abs(V_0-v_1) < eta). Markov gives probability >= 1/2 |
| 16 | Step 7: there is an eigenvalue E_s in J\B with psi_s(0) != 0 | OK. mu_0(J\B) >= t-vt-t/4 >= t/2, and mu_0 is a sum of point masses. For E_s in J\B all objects of Step 3 exist, also at this random energy: this is why B must contain the energies at which they do not exist, and it does |
| 17 | Step 7: the tails and (1.4) | OK. abs(psi_s(N)) <= r^{-N/4}a_N <= Cr^{3N/4}; tail^2 <= r^{-N/4}C^2r^{3N/2}; (H-E_s)psi^N lives at +-N, +-(N+1). (H_*-E_s) is >= rho in modulus on the complement of phi. abs(abs(<psi^N,phi>)-1) <= norm(e) |
| 18 | Step 8: all other modes, including other eigenvalues in J (resonances with states outside) | OK. For E_n in J, n != s: psi_n(x)^2+psi_s(x)^2 <= mu_x(J) <= phi(x)^2+vt; for E_n not in J: psi_n(x)^2 = mu_x({E_n}) <= vt. So a resonant partner of psi_s inside J has almost no mass in [-R,R] |
| 19 | order of the choices | OK. R; then vt (at most t/4); then eta (at most eta_1(R,vt), and 2eta/rho small); then N. r and C depend on eta but stay bounded, see no. 12. c_0 = t/2 does not depend on p |

### 3.3 Corollary 2 (place 2)

| no. | step | result |
|---|---|---|
| 20 | ergodic theorem for {x in X_p} | **one line is missing.** The event {0 in X_p} is defined with the eigenfunctions; its measurability is not discussed. Repair: up to a null set it contains the event G_0 = A_{N,eta} intersected with {mu_0(B) < t/4}, which is measurable, because 1_B is jointly measurable in (E,V) and V -> mu_0 is weakly continuous. Apply the ergodic theorem to the translates of G_0. This gives "X_p has positive **lower** density", and no more is used. (Or cite a measurable enumeration of the eigenpairs.) |
| 21 | from sites to modes to centres | OK. abs(x-x_n) <= C'log(2+R) by (P3); a mode belongs to at most 1/c_0 sites; at most 1/c_0 of these modes have the same centre, because psi_n(x_n)^2 >= psi_n(x)^2 >= c_0; factor c_0^2 |
| 22 | all p at once | OK, countable intersection |

### 3.4 Lemma 3 (place 4)

| no. | step | result |
|---|---|---|
| 23 | (a) d_j^2Z_1 >= p abs(lam) y_j^{p-1}tau_j | OK, all coefficients of f are positive |
| 24 | (b) terms with y_j only: lam p(p+1)y_j^{p-1}T_{nj} | OK. al = pe_j+e_n, binom^2 = (p+1)^2, divided by p+1, times p |
| 25 | (b) remainder <= abs(lam)p(p+1)! sum_x psi_n^2psi_j^2[(X+X')^{p-1}-X^{p-1}] | OK, compare with the ordinary multinomial formula; binom <= (p+1)! |
| 26 | (c) Sig', Sig'' <= Ce^{-(mu/32)abs(x_j)}(...) with C independent of S | OK. At most one centre of S in [2^k,2^{k+1}), so sum_s(1+abs(x_s))^{2A_0}e^{-(mu/8)abs(x_s)} is bounded independently of S. 4a(p-1) < mu/32. The text could claim mu/16 |
| 27 | (d) tau_j may be as small as a power of 1/abs(x_j) | OK. The error terms are exponentially small in abs(x_j), and abs(x_j) >= R_0(V,p) |
| 28 | (e) i >= 2 | OK. ip-1 >= (p-1)+p, and (1+abs(x_j))^Ae^{-4ap abs(x_j)} <= C(1+abs(x_j))^{-A_1} <= C'tau_j |
| 29 | (f) the factor 4(p+1) and the count | OK. Each of the two terms n, m costs at most (1/4)p abs(lam)y_j^{p-1}tau_j, together 1/2; this includes n = m, s_1 = s_2. Errors: abs(k_j)/32 (sum over S'), 2/32 (n, m), (abs(k_j)+2)/32 (all i >= 2). Total factor at least 1/2-6/32 = 5/16 >= 1/4 |
| 30 | uniformity in S and S' | OK |

Remark. For p = 1, abs(k_j) = 1, n = m and s_1 = s_2 = -k_j the leading part is tau_j-4T_{nj}. So the constant 8 in (0.1) could be replaced by anything larger than 4 (for general p: 4(p+1) by anything larger than 2(p+1); the constants in (2.2), R_0 and delta_0 change), and below 4 the sign is lost. This is what the sentence in "OPEN" about "a factor 2" seems to mean; it cannot be understood as it stands.

### 3.5 Section 3 (place 5)

| no. | step | result |
|---|---|---|
| 31 | list of the places where goodness was used | OK, complete. In `CONSTRUCTOR4.md` goodness occurs in Section 0, in (P1), Lemma 1, Lemma 6 (lines 119-125) and Section 7. Lemma 6 is used for (2.9) only, and (2.9) in one place only (line 229, proof of Lemma 8) |
| 32 | Lemma 8 with (2.2): the modes n, m are not in S' | OK. A'_nu = {n not in S, abs(x_n) <= L_nu}, S' = S_nu |
| 33 | the other part of the increment | OK. Needed: eps_nu^{1/4-15iota} <= (p abs(lam)/8)tau_jeta_j^p at nu = nu(j); tau_jeta_j^p >= c(1+2L_nu)^{-(p+1)}eps_nu^{6iota}, and 1/4 > 21iota |
| 34 | measure of the zone | OK. Weyl; exponent 8iota-6iota = 2iota, minus slow factors; sum over nu <= 2eps_0^{iota} <= 2delta^{2p} because (2M-1)/1000 >= 2p |
| 35 | case (I) with infinitely many modes; sum over s in S' in (2.2) | OK. This is where the lacunarity is needed: dominance bounds only single terms T_{sj} by tau_j/(4(p+1)); the sum over s in S' is small because of the distances (no. 26) |
| 36 | constants independent of S | OK (`CHANGES4.md`, note 9; C_w = 1 in case (I)) |

Consequence of no. 35: Theorem F gives nothing for finite sets of dominant modes that are near each other (case (F) of Theorem D has no condition on the distances). For finite lacunary sets with abs(x_{s_1}) >= R_0 the same proof works.

### 3.6 Corollary G and the remarks

| no. | step | result |
|---|---|---|
| 37 | (L) for d = 1 and every eps != 0 | OK. Damanik, arXiv:1107.1094, Section 4.1 (read): bounded density of compact support; the bound is proved for the finite-volume correlators, uniformly in the volume; Fatou gives the correlator in infinite volume. The statement of Theorem 4.1 there is about sup_t abs(<delta_m,e^{-itH}delta_n>), which is weaker than (L); refer to its proof |
| 38 | (P4) for d = 1 and every eps != 0 | OK as far as the hypotheses are concerned: Theorem B of `CONSTRUCTOR2.md` assumes (L) and bounded densities, nothing about the size of eps |
| 39 | Remark (1): good implies dominant | OK. 8(p+1)theta_p = 0.04/(3^p p!) <= 0.0134 |
| 40 | Remark (5): no good modes if abs(eps) >= W | OK. 1-theta <= 25theta, theta >= 1/26 |
| 41 | cited theorems | OK. Damanik, Theorems 2.8, 2.17, 3.2 and formula (29) say what is claimed |

### 3.7 What I tried in order to break the proof

- *Energies that depend on V.* The statements "almost surely for fixed E" are never used at an eigenvalue: they are first integrated over E (Step 5), and spectral averaging transfers "small Lebesgue measure" to "small spectral measure" (Step 6). This is the critical point of the lemma, and it is right.
- *Dependence of c_N on the same randomness as m_+.* c_N depends on V_1..V_N, m_+ on V_{N+1}, ...; independent.
- *Split eigenfunctions.* If a second well with the same energy sits outside, psi_s(0)^2 = t/2 and T_{ns} = T_{ss}; dominance is lost. I reproduced this (Section 4). The proof excludes it by |1-c_Nm_+| >= r^{N/4} and M_+ <= r^{-N/4}, not by a statement about distances of eigenvalues, and this is enough.
- *Many modes near the same place, each with a small T_{nj}.* The sum over all n of T_{nj} is sum_x psi_j^{2p}, which is larger than tau_j. In (2.2) only the modes of S' and two further modes occur, so this sum is never needed, except for i >= 2, where (Z4) contains it.
- *tau_j small.* It enters as 1/tau_j <= C(1+2L_nu)^{p+1}, a slow factor. Even a loss e^{o(L_nu)} would be harmless.

## 4. Computations rerun

All in floating point, for illustration and as a test of formulas; no step of the proof rests on them. Folder `audit6/scripts/`.

1. `code/check6_dominant.py` (author): rerun, output identical.
2. `lemma1_steps.py` (own): (A) phi, E_*, no second bound state, for eps = 0.5, 1, 2, 5. (B) identity (1.3), the bounds for a_N, c_N and the tail identity, 120 random samples, error <= 10^{-11}. (C) mean share of bad energies in J for one side: eps = 0.5: 0.65, 0.42, 0.17, 0.027, 0.0005, 0 for N = 20, 40, 80, 160, 320, 640; eps = 1: 1.0, 0.98, 0.91, 0.67, 0.24, 0.021, 0.0002 for N = 20, ..., 1280. So Step 5 is right, but N has to be large. (D) Probability, given A_{N,eta}, that no mode has psi(0)^2 >= 0.9t: eps = 0.5: 0.84, 0.22, 0.013, 0, 0; eps = 1: 1, 0.93, 0.25, 0.005, 0 for N = 2, 4, 8, 16, 32. Symmetric double well: psi_s(0)^2 = t/2, ratio T_{ns}/T_{ss} = 1.
3. `twist_dominant.py` (own; exact second derivatives of Z_1 from the generating function ((p+1)!)^2[t^{p+1}] prod_n sum_k (X_nt)^k/(k!)^2): the smallest value of the left side of (2.2), over k, n, m, s_1, s_2, random finite S' and random y, divided by p abs(lam) tau_j abs(k_j) eta_j^{p-1}, is 0.51 to 0.63 for modes found in random samples (eps = 0.1, 0.25; p = 1, 2, 3; max psi^2 between 0.71 and 0.97; none is good) and 0.88 to 1.05 for the planted configurations of Lemma 1 (eps = 1 and 2, psi(0)^2 = 0.447 and 0.243). The text claims at least 1/4 and proves 0.40 for this part.
4. The same script, p = 1, V uniform on [0,1]: the sign in (2.2) is lost for some n, m for 71 %, 93 %, 98 %, 98 % of all modes for eps = 0.1, 0.25, 0.5, 1. So a condition of this kind is needed for the argument, and the result says nothing about most modes.
5. `torus_dominant.py` (own): 9 sites, eps = 0.2, three dominant modes with max psi_s^2 <= 0.93 (theta_1-good would be 0.9992). The quasi-periodic solution exists numerically (residual of the harmonic balance at most 3 10^{-17} for p = 1, and 2 10^{-11}, 4 10^{-14}, 10^{-16} for p = 2 and delta = 0.3, 0.2, 0.14); omega_s-E_s = d_sZ_1+O(delta^{4p}) (0.47 delta^4 for p = 1, 1.04 delta^8 for p = 2, three values of delta each); the other modes are O(delta^{2p+1}); direct integration of (NLS) up to t = 400 agrees to 10^{-11}.
6. `rarity.py` (own): V uniform on [0,1], modes far from the ends of boxes of length 1000. 1-dominant: 293 of 32002 modes for eps = 0.25 (0.9 %), 29 of 200028 for eps = 0.5 (0.014 %), 43 of 199229 for eps = 1 (0.022 %). Modes with 4T_{nj} < T_{jj} for all n (the sign of (2.2) is kept): 6.5 %, 2.5 %, 2.0 %. So with any constant larger than 2(p+1) in the place of 4(p+1) in (0.1), which the proof allows if the other constants are adapted, the class of admissible modes would be about 100 times larger in these samples.

## 5. Literature check (place 6)

**Liu and Wang.** Read: arXiv:2201.00173v1 (January 2022) and the accepted version of the published paper (received April 2024, https://par.nsf.gov/servlets/purl/10580475). The published version differs from the arXiv version:
- Theorem 1.1 (d = 1, every bounded density on [0,1], hopping 1): for each b and each epsilon > 0, for L large and b sites beta_k with 10L <= |beta_k| <= L^3, |beta_k-beta_k'| >= 10L, there is a set of potentials of probability >= 1-epsilon such that **any** b eigenfunctions with centres in |l-beta_k| <= L can be excited, for amplitudes in [1,2]^b outside a set of measure e^{-|log delta|^{1/2}}, delta = strength of the nonlinearity.
- **Theorem 7.1 (new in the published version): the same for every d >= 1**, if -Delta+V has localized eigenfunctions with a semi-uniform bound (A1), a Wegner estimate (A2) and a Minami estimate (A3); Remark 16: these hold "in arbitrary dimensions at high disorder".

So the fair comparison is: Liu and Wang: finitely many frequencies, every d in the localized regime, eigenfunctions of any shape with separated centres, probability >= 1-epsilon (hence, with epsilon -> 0, some such solutions for almost every V). Here: infinitely many frequencies, one set of potentials of full probability, but only dominant modes and only lacunary sets of centres. Neither result contains the other.

**Earlier almost-periodic results for d = 1 and arbitrary disorder:** none found (arXiv and web searches on 22 December 2026, 15:43 UTC, for almost-periodic, infinite-dimensional or full-dimensional tori with random or disordered lattice equations, "arbitrary disorder", "weak disorder", "nonlinear Anderson"; and the list in `AUDIT4.md`, Section 5). Johansson, Kopidakis and Aubry (EPL 91 (2010) 50001) give arguments and numerics for infinite-dimensional tori for d = p = 1 and say that the region of such tori "shrinks to zero when the disorder strength goes to zero"; quoted correctly. The reservation about Froehlich, Spencer and Wayne (1986), Section 4.2, which nobody here could read, stays.

## 6. Verdict

**Lemma 1 and Corollary 2: VALID WITH MINOR FIXES. Lemma 3: VALID. Theorem F: VALID WITH MINOR FIXES. Corollary G: VALID WITH MINOR FIXES.** Theorem F and Corollary G are conditional on (P4); Theorem F assumes (L), which is a theorem in the setting of Corollary G.

Fixes:
1. *Measurability in Corollary 2* (no. 20): apply the ergodic theorem to the measurable event {V in A_{N,eta}, mu_0(B) < t/4}; replace "has a density, and this density is positive" by "has positive lower density".
2. *Credit* (Section 5): cite the published version of Liu and Wang with Theorem 7.1 (every d at high disorder), and say that they need no condition on the shape of the eigenfunctions. The same correction is necessary in `papers/p218-almost-periodic-solutions-random-nls.tex` (Section 1.3), in `papers/p218-almost-periodic-solutions-small-hopping.tex`, `papers/p218-eigenvalues-anderson-model-nonresonance.tex`, `SHEET-TEXT.md`, `SHEET-TEXT-4.md`, `SHEET-TEXT-5.md` and in Section 5.2 of my `AUDIT4.md`, wherever Liu-Wang is called a result for d = 1.
3. *"OPEN"*: replace "in (0.1) equality of the two sides up to a factor 2 can occur" by an exact statement (remark after no. 30).
4. *(L)*: say that the proof of Theorem 4.1 in Damanik's notes, not its statement, gives (L) (no. 37).
5. *Scope*: say after Theorem F that it is for lacunary sets only (no. 35), and give the numbers for the rarity of dominant modes.

## 7. Which part would remain if (P4) had an error? (place 7)

- **Unchanged:** Lemma 1, Corollary 2 (they use (L) and (P3) only), Lemma 3 for the leading part Z_1, Remarks (1) and (5).
- **Theorem F as a deterministic statement:** for every V with (P1)-(P4) the conclusion holds. Needed from (P4): only tuples of r = jp+1 pairs of modes with 1 <= j <= 999. The exponent tau(r) and the constant are irrelevant; as far as I can see even a lower bound e^{-o(max|x|)} would do, because all losses are compared with e^{-c|x|}. So an error in the exponents of (P4) would be harmless. An error in the qualitative statement (some k.E could be zero or exponentially small in the size of the centres for a set of V of positive probability) would not.
- **The solutions of Corollary G would be lost completely.** For d = 1 and |eps| not small there is no other proof of any almost-periodic solution in this project. What would remain for these eps are the quasi-periodic solutions of Liu and Wang. For small |eps| the independent proof in `CONSTRUCTOR5-independent.md` would remain.

## 8. Label, public sentence, and the paper

**Public sentence that I accept word for word:**

"For d = 1 and independent, identically distributed values of the potential with a bounded density of compact support we give a proof (AI-generated, checked by AI agents, not refereed) that for every hopping eps != 0, almost every V, every integer p >= 1 and every real lambda != 0 the equation i u_t = (eps Delta+V)u+lambda|u|^{2p}u on Z has small solutions that are exponentially localized in space and almost periodic in time with infinitely many rationally independent frequencies. In these solutions an infinite but very sparse set of special eigenfunctions of eps Delta+V is excited; such eigenfunctions are rare if |eps| is large. The proof depends on a lower bound for linear combinations of eigenvalues of the Anderson model, proved in a companion paper of the same project, which was checked twice but not reconstructed independently."

Not acceptable: "localization for the nonlinear equation at arbitrary disorder"; "the first solutions at arbitrary disorder" (Liu and Wang); any sentence without the dependence on the companion paper.

**Should the extension replace Corollary E in the paper as the main statement for d = 1?** No, it should be **added, not substituted.** Reasons: (a) Corollary E is about typical modes for small |eps| (the density of the good modes tends to 1) and about every d; Corollary G is about rare modes and d = 1. (b) Corollary E has a second, independent proof of its existence part, Corollary G has not. (c) Corollary E answers the question of Bourgain and Wang, Corollary G is an extension. For d = 1 the statement "for every eps != 0 there are almost-periodic solutions" is stronger than the existence part of Corollary E for d = 1, and may be called so. A separate last section, with one sentence in the introduction, is the right form.

## 9. What I could not check

- (P4) itself (outside this order; audited in `AUDIT2.md`).
- Section 4.2 of Froehlich-Spencer-Wayne (1986).
- The original paper of Kunz and Souillard (1980); I used Damanik's lecture notes.
- The final published pages of Liu-Wang; I read the accepted manuscript on the NSF server.

## 10. The blind reconstruction `BLIND8.md` (read after my first verdict)

`BLIND8.md`, sha256 `44e4119a5c2627c8a8dc0f5c48e164e52736e9c26b28f290f71f302bc29729de`, by an agent that saw only the statements. I read it completely.

**Part F** finds the same three places at which goodness was used, and the same twist inequality with the same constant (p/4)|lam| tau_j eta_j^{p-1}, by the same argument (dominance for the two normal frequencies, distances for the sum over S). "BLIND.md" in that text is `BLIND4-B.md` in this folder. I checked Lemma F1 and F.2 against Sections 2 to 6 of `BLIND4-B.md`: goodness occurs there only in the change of centres (2.2), in Lemma 4.1 and, through it, in Lemma 6.1; the new factor N^{p+1} in the measure is harmless against e^{-0.032 rho N}. (I read those sections for this purpose only, not as an audit of `BLIND4-B.md`.)

**Part G** (dominant modes exist for d = 1 and every eps != 0) is a different proof. I checked every line and found no error:

| step | result |
|---|---|
| G.1, G.2: scaling to eps = 1; two density points v_0 < v_1 of {pi > 0}; the ideal operator has exactly one l^2 solution | OK |
| Lemma G2: a normalized eigenfunction psi close to phi_0 is p-dominant, whatever V does far away | OK. Compactness: a sequence of other eigenfunctions u^k converges weakly to c phi_0, and orthogonality to psi^k gives c = 0. Replaces Steps 2 and 8 of Lemma 1 |
| Lemma G3: law of M_L independent of L; P(abs(e_1z-e_2) < beta) <= 6D beta | OK. abs(t) <= (1+beta)/(z-beta) < 2, abs(t-1/z) < 3beta, V_{L+1} is independent of b and of z |
| Lemma G4: distance of psi^+ from e^{-kappa(E)x} | OK. Wronskian u(0) = s(L)(e_1z-e_2); 2cosh kappa-Delta_L >= g; all three terms of the bound recomputed |
| Lemma G5 (b): v(E)-v(E') = (E-E')<psi_E,psi_{E'}> | OK. This exact identity replaces spectral averaging; the scalar product is >= 1-4bC_1^{1/2}-4b^2 >= 1/2, where b <= 1/(16C_1) is the bound of Lemma G4 |
| Prop. G6: order of the choices tau_p, r, T, beta, eta, L; positive probability | OK. T and beta do not depend on L; abs(v(G)) >= r/2 and abs(J minus {pi > 0}) <= r/4 |
| G.8: ergodic theorem | OK. It is applied to a compact set, so the measurability problem of no. 20 does not occur |

It needs less than Lemma 1 and Corollary 2 of `CONSTRUCTOR6.md`: no localization bound with a polynomial factor, no passage from sites to centres (the centre is the site itself), no measurability remark. So this is the better proof for the paper. With it, Theorem F and the existence of dominant modes have now been audited and reconstructed; only (P4) has been audited but not reconstructed. The public sentence of Section 8 stays correct.
