# AUDIT 2 of P192: many gaps of the skew-shift operator at small coupling

Auditor: audit agent (Cursor agent, AI). Date: 22 December 2026. First complete version: 16:17 UTC.
Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`. I worked alone. I did not change any file of the author.
Label: **audit only**. There is no reconstruction from the statement, and none is planned.

| Text | sha256 | Verdict |
| --- | --- | --- |
| `CONSTRUCTOR-2-many-gaps.md`, second version, saved 14:47 UTC, frozen by the author; copy `audit-2/CONSTRUCTOR-2_1447.md` | `7c2624db2d56f22faecac1d340b579b84fbd55c13e73edf75d2a1659e9eff530` | **VALID WITH MINOR FIXES** (Section 7). Every statement and every proof is right. |
| The same with the patch `audit-2/many_gaps_fixes.diff` | `ae662d05df7dc6874f62e99d6aacc814c1395b83bedf9c4ed92c94d954f693bd` | **VALID**. No required fix is open. |
| Paper `papers/p192-many-gaps-skew-shift.tex`, version 2, 15:49 UTC; copy `audit-2/paper_v1549.tex` (Section 10) | tex `d1036e601f2340ee9e26085b9c002d397ee9e123c4aa613accceedfac0f72db9`, pdf `8af83195ca90f36dc410470186c4bc75bad9a34acb5193276a387aa6359c6c0e` | **VALID**. The fixes of this report are in it. No required fix is open. |

In this report **[P]** is the audited paper `papers/p192-skew-shift-spectral-gaps.tex` (sha256 `8f99dddb6b76e70b5376292a5795ef1dc75459c5dcd3ce83dba6ccbddf09ec5d`), as in the text.

The task came with the first version (14:27 UTC, `6527cad8...`, copy `audit-2/CONSTRUCTOR-2_1427.md`). Its theorem said: at least N gaps for every N, without a rate. The frozen version is stronger: at least c log(1/eta) - C gaps, eta = q^2 |alpha - p/q|. Its Lemma 8 is not the Lemma 8 of the first version. The list of changes in the old Lemma 8 is not used any more; I checked it too (Section 3.11).

## Verdict: VALID WITH MINOR FIXES

Theorem 1 and Corollary 2 (a) to (d) are correct. I derived every step again and found no gap. Proposition 5, the computer part, is proved a second time for all four rows, with my own program and a different method. Floating point tests of the full operator show two common gaps for mu = 4 (q = 1, 2, 3, 5) and three for mu = 9/2 (q = 1, 3, 5) at the predicted places, with the predicted numbers of states.

The three most serious issues are these. None of them is an error in the mathematics. Version 2 of the paper says all of this correctly; the author took the fixes from the unfinished version of this report. The frozen text needs the fixes of Section 7.

1. **Credit.** Section 11 of the frozen text does not say that the logarithmic law for the eigenvalues of one model operator is known. L. Read (Ann. Henri Poincare 26 (2025), 81-97; Theorem 1 with d = 1, alpha = 2) has the same law with the same constant nu/pi, for the phases phi = +-pi/2; his proof works for every phase. Willett, Wong, Sasaki and Raikov came earlier. New in the text is that the gaps are common to all phases, and the transfer to H with a rate. Fix M1.
2. **How the statement can be misread.** "The number of gaps is unbounded for lambda -> 0" is true along a sequence of couplings. It does not say that the number of gaps tends to infinity. The rate is very slow: by the proof one more gap costs a factor exp(10 pi/nu) in 1/eta. This is about 2 * 10^27 for mu = 2, the value that is used for Corollary 2, and about 10^9 for mu = 9/2. The text must say this. Fix M4, and Section 8 for public texts.
3. **Status.** The result rests on [P] (Lemma 4, Section 3, Lemmas 9 and 10 there) and on a computer calculation. [P] is unrefereed and AI-generated, and so is this text. There is one audit, no reconstruction, and no human has checked it. Fix M3.

## 1. Claim as stated (my words)

H is the skew-shift operator with cosine potential, (H psi)(n) = psi(n+1) + psi(n-1) + lambda cos(2 pi (y + nx + n(n-1) alpha/2)) psi(n). A gap is a bounded component of the complement of the spectrum.

*Theorem 1.* Let mu_0 be 2, 3, 4 or 9/2. There are constants kappa > 0, c > 0 and C such that for every reduced fraction p/q, every alpha with 0 < eta = q^2 |alpha - p/q| < 1, every mu with |mu - mu_0| <= kappa, and lambda = pi mu sqrt(q) |alpha - p/q|: for every (x,y) the spectrum of H has at least c log(1/eta) - C gaps that meet (-2 - 5 pi |alpha - p/q|, -2). For irrational alpha the integrated density of states is n_j |q alpha - p| in these gaps, with n_{j+1} = n_j + 2, and there are as many gaps near +2.

*Corollary 2.* Let G(alpha,lambda) be the number of gaps for irrational alpha. The set {lambda > 0 : G >= N} is open. (a) If the partial quotients of alpha are unbounded (almost every alpha), then for every N this set contains open intervals that converge to 0. (b) For almost every alpha its lower logarithmic density at 0 is at least c_N > 0, and limsup G/loglog(1/lambda) >= c'. (c) For all alpha with q_{n+1} >= q_n^2 infinitely often (a dense G_delta set) limsup G/log(1/lambda) >= c''. (d) For every N and every fixed lambda <= lambda_N the set of irrational alpha in (0,1) with G >= N has measure at least c_N'.

*What it means for the question of P192.* The question ("is the spectrum an interval for every lambda > 0?") was already answered in the negative by [P]. The new text makes the negative answer stronger. It does not decide whether there can be infinitely many gaps, it says nothing about the golden mean or other alpha with small partial quotients, and nothing about large coupling. Section 12 of the text says this correctly.

## 2. The idea in five lines

Near -2, H is glued from copies of pi eps h, h = -d^2/ds^2 + mu cos(s^2 + phi), eps = |alpha - p/q|, one for each stationary point, with all phases phi. For large s the potential acts like -mu^2/(8 s^2). For mu > sqrt 2 this is supercritical, so h has infinitely many negative eigenvalues, and they accumulate at 0 like a geometric sequence. The position of the small eigenvalues is given by two angles (even and odd solution at energy 0). If the angles of all phases together leave an arc of the circle R/pi Z free, and if half of the arc is longer than the error E_S, then the operators h of all phases have infinitely many common gaps. A quantitative gluing argument gives those gaps to H that are not too small compared with a power of eta.

## 3. Step-by-step check

### 3.1 Lemma 3 (the function w): right

My derivation. We look for w with w' + w^2 = v + mu^2/(8 s^2) + O(s^-4), theta' = 2s.
- First term: w1 = mu sin(theta)/(2s) has w1' = v - mu sin(theta)/(2 s^2). The term w2 = -mu cos(theta)/(4 s^3) has w2' = mu sin(theta)/(2 s^2) + 3 mu cos(theta)/(4 s^4). So (w1 + w2)' = v + 3 mu cos(theta)/(4 s^4).
- w1^2 = mu^2/(8 s^2) - mu^2 cos(2 theta)/(8 s^2). The oscillating part is cancelled by w3 = mu^2 sin(2 theta)/(32 s^3), since w3' = mu^2 cos(2 theta)/(8 s^2) - 3 mu^2 sin(2 theta)/(32 s^4).
- What is left: 3 mu cos(theta)/4 - 3 mu^2 sin(2 theta)/32 from the derivatives, 2 w1 (w2 + w3) s^4 = -mu^2 sin(2 theta)/8 + mu^3 sin(theta) sin(2 theta)/32, and (w2 + w3)^2. The coefficient of sin(2 theta) is -3/32 - 4/32 = -7/32. The maximum of |sin(theta) sin(2 theta)| is 4/(3 sqrt 3). So |r| <= c_1/s^4 + c_3/s^6 with the c_1 and c_3 of the text.
- (b): w - (-mu cos(theta)/(4 s^2))' = -3 mu cos(theta)/(4 s^3) + mu^2 sin(2 theta)/(32 s^3). With z = r^2 and the second mean value theorem the integrals of cos(theta)/r^3 and sin(2 theta)/r^3 from s to infinity are at most 1/s^4 and 1/(2 s^4). This gives c_2 = 3 mu/4 + mu^2/64.
- (c) is the product rule. The matrix of the system has trace 0.

All identities were also checked by computer algebra: every difference is 0 (`audit-2/check_lemma34.py`).

### 3.2 The logarithmic variable and Lemma 4: right

For Phi = r = k = 0 the equation is Euler's equation s^2 g'' + (mu^2/8) g = 0. With g = sqrt(s) x1(log s) it becomes x1'' = -(mu^2/8 - 1/4) x1 = -nu^2 x1. So the pair (x1, x1') turns with the constant speed nu. The two full equations for x1' and x2' in the text are right (computer algebra).

The angle: nu rho^2 psi' = x1' x2 - x1 x2'. The main part is nu^2 rho^2, the part with k^2 is -A k^2 s^2 x1^2, A = exp(2 Phi). The rest is (1/A - 1)(x2 + x1/2)^2 + (A - 1)(mu^2/8) x1^2 + A s^2 r x1^2. By Cauchy's inequality (x2 + x1/2)^2 <= (nu^2 + 1/4) rho^2 = mu^2 rho^2/8. The first two terms have opposite signs, so the modulus of their sum is at most the larger one, (exp(2|Phi|) - 1) mu^2 rho^2/8. This proves (a). The bound does not depend on k and on the solution; Lemma 6 needs this.

(b): |Phi| <= F(s) <= F_S for s >= S, exp(2|Phi|) - 1 <= 2 F exp(2 F_S), and the integrals of s^-2 and s^-4 against ds/s are 1/(2 S^2) and 1/(4 S^4). The sum is E_S. My values:

| mu | S | nu | E_S (mine) | text: below | gamma |
| --- | --- | --- | --- | --- | --- |
| 2 | 8 | 0.500000 | 0.0489632 | 0.04898 | 0.0625 |
| 3 | 8 | 0.935414 | 0.0565480 | 0.05656 | 0.07 |
| 4 | 10 | 1.322876 | 0.0467491 | 0.04676 | 0.05 |
| 9/2 | 16 | 1.510381 | 0.0205290 | 0.02054 | 0.025 |

The hand calculation for mu = 2 in the text is right.

*The angle at S.* The map (y,y') -> (nu exp(-Phi) y, S exp(Phi)(y' - w y) - exp(-Phi) y/2) has determinant nu S > 0. It contains no k. So two solutions for the same k are proportional if and only if their angles at S agree modulo pi. This is right, and it is the reason why the continuity at k = 0 in Section 2 is harmless: only the compact interval [0,S] enters.

### 3.3 Proposition 5 (the free arc): right

- *The reduction.* L_+ and L_- have the same strict sign if and only if dist(psi - beta, pi Z) > gamma, for 0 < gamma < pi/2. Right: L_+ L_- = |X|^2 (sin^2(psi - beta) - sin^2(gamma)).
- *Intervals of phases.* |mu cos(s^2+phi) - mu cos(s^2+phi_0)| <= mu d. The larger potential has the smaller Pruefer angle. So tau_a <= tau <= tau_b at S. If tau_b - tau_a < pi, the solution for phi is a combination of the two computed solutions with coefficients >= 0. The two tests in the text for tau_b - tau_a < pi (equal numbers of zeros; or one zero more and a positive Wronskian) are right. L_+ and L_- are linear, so the strict sign carries over. The map at S depends on phi through w and Phi; the program takes balls for them over the whole interval of phases.
- *Taylor steps.* The bound |U_n| <= M r^-n for all n follows by induction from r^2 G <= K(K+1). The bound for the coefficients of the potential is right, since the coefficients of cos(a+z) are at most 1/n!.
- *The program.* I read `many-gaps/verify_free_arc.py` line by line and found no error. I ran it again (Section 4.1).
- *Second proof.* My own program proves (2) for all four rows (Section 4.2).

### 3.4 Corollary 5': right

The distance is a continuous function of (mu, phi), periodic in phi; E_S is continuous in mu. Compactness gives kappa. Since kappa <= 1/4, all mu are in [7/4, 19/4]. So mu > sqrt 2 (needed for nu > 0) and mu <= 5 (needed for [P]).

### 3.5 Lemma 6 (the decaying solution, uniform in phi and mu): right

My derivation. In the variable z = ks the limit equation is G'' = (1 - mu^2/(8 z^2)) G. Its decaying solution is sqrt(z) K_{i nu}(z), because (i nu)^2 - 1/4 = -mu^2/8. So the limit angle at z is the angle of (nu K_{i nu}(z), z K'_{i nu}(z)). For z -> 0 this is nu log(z/2) - arg Gamma(1 + i nu) + O(z^2), modulo pi. So the lemma says what one expects, with theta_* close to nu log(S/2) - arg Gamma(1 + i nu).

The proof in the text does not use Bessel functions. Step by step:
- The perturbation D is O(k^2/z^2) on [x_0, infinity), with a constant that depends on x_0 but not on phi and mu: |Phi| <= C k^2/z^2, |r|/k^2 <= C k^2/z^4. Right.
- The propagator bound exp(|z - zeta|): in the coordinates G + Q, G - Q the matrix is diag(1,-1) + O(z^-2), and the integral of z^-2 over [x_0, infinity) is finite. Right.
- The solution Y_0 of the limit system: the sign in the integral equation is right (I differentiated it). The contraction constant is 1/4 by the choice of z_1. The lower bound |Y_0| >= (2/3) sqrt(2) exp(-z) follows from (4/3)(1/4) = 1/3. Then Y_0 is continued to [x_0, z_1]; it stays away from 0 uniformly by the bound for the propagator.
- The second contraction works backwards from infinity, so the growing factor exp(zeta - z) is compensated by exp(-zeta). The fixed point is not 0, decays like exp(-z), and is the L^2 solution because that solution is unique.
- Order of the constants: first x_0 (with C x_0^2 <= delta/2, C independent of x_0), then k_*. There is no circle.
- From s_0 to S: Lemma 4. E_S contains the integral up to infinity. So the bound is uniform for k -> 0.

Numerical test (`audit-2/lemma6.py`, 8 phases, k = 0.1 to 0.00625): the angle of the decaying solution at S minus the exact Bessel angle is at most 3.3e-4 (mu = 2), 2.6e-4 (mu = 3), 1.5e-4 (mu = 4), 5.0e-5 (mu = 9/2). The proved error E_S + delta is larger by a factor of more than 100.

### 3.6 Proposition 7 (common gaps, n_{j+1} = n_j + 2): right

- -k^2 is an eigenvalue if and only if the decaying solution on the half-line is proportional to the even or to the odd solution. By Section 3.2 this is equality of angles at S.
- (4) follows from Corollary 5' by continuity at k = 0 and compactness. For log k within delta/nu of a centre the decaying angle is within E_S + 2 delta <= gamma of beta. So no angle of the even or odd solution can be equal to it.
- sigma, k_1 and kappa_0 do not depend on mu in a bad way: k_1 >= exp(-sigma/2 - pi/nu) k_**. Disjointness needs 2 sigma < 2 pi/nu; the text has 2 sigma <= pi/nu.
- n_j does not depend on phi: min-max values are continuous in phi and never enter [a_j, b_j].
- n_{j+1} = n_j + 2. Let e = -k^2. For the decaying solution d/de (u'/u)(S) = u(S)^-2 * integral of u^2 over (S, infinity) > 0. For the even solution d/de (y'/y)(S) = -y(S)^-2 * integral of y^2 over (0,S) < 0. (Both follow from (y' dy/de - y d y'/de)' = y^2 with the right boundary terms.) So with growing k the angle of u_k grows and the angle of y_+ falls. The difference Psi - Psi_+ is strictly increasing, it lies in (0,pi) at k_j and in (-pi,0) at k_{j+1}, so it has exactly one zero and takes no other multiple of pi. The same holds for the odd solution. An eigenvalue is simple, so there are exactly two eigenvalues between.
- The lift Psi: Psi - nu log k - theta_* cannot jump between the intervals m pi + [-E_S - delta, E_S + delta], since they are disjoint. Right.

### 3.7 Lemma 8 (comparison of A_K with h, with the loss delta = eta^(1/5)): right

This lemma is new in the frozen version. It replaces the compactness argument of [P, Lemma 11]. I checked:
- The scales. R = eta^(-1/4), eps <= eta, so 1/R = eta^(1/4), sqrt(eps) R <= eta^(1/4). |s_n| <= 2R means |n - c_K| <= (2/sqrt(pi)) eta^(1/4) ell. For eta <= 1/600 this is at most 0.23 ell < (2/3) ell. So the cut-off zeta_K is 1 there.
- (alpha): integration by parts with the primitive w_0 of v, |w_0| <= C/R for |s| >= R; |tau'| <= 2/R. Right.
- (beta): on one interval of the grid the difference is at most h_* times the integral of |F'|. Right.
- Second inequality. For psi in the spectral space of A_K below pi eps e, e < 0, (6) gives ||D psi||^2 <= C eps. The norm of the piecewise linear function is ||u||^2 = 1 - ||D psi||^2/6; I checked the factor 1/6: on one interval the integral of a linear function squared is (a^2 + ab + b^2)/3, and sum (a^2 + ab + b^2)/3 = sum a^2 - sum (b - a)^2/6. The three error terms are C sqrt(eps) R, C/R and C sqrt(eta). Here [P, Lemma 10] is used with R = eta^(-1/4), which grows; the lemma is uniform in R >= 1 (I read its proof again for this). So the sum is at most C eta^(1/4), and this is below eta^(1/5) for small eta.
- The sign: e + delta < 0 and ||u|| <= 1 give e + delta <= (e + delta)||u||^2. This is where e < -delta is needed.
- First inequality. For e < -6 there is nothing to prove, because h >= -5. For -6 <= e < -delta: ||g'||^2 <= 5, cut-off at R to 2R, sampling. ||D g_*||^2 <= pi eps ||g_R'||^2 is Cauchy's inequality on each interval. ||g_*||^2 <= 1 + C sqrt(eps) and e < 0 give the right direction. g_* is not 0 for g not 0, so the dimension is kept.
- (6) follows from [P, Lemma 9] for small eta.

All constants are absolute for 0 < mu <= 5. They do not depend on p/q, x, y, K, and not on the dimension of the spaces.

Numerical test (`audit-2/lemma8.py`): q = 1, 2, 3, 5, 8, eta = 1e-3, 1e-4, 1e-5, random mu in [1.75, 4.75], x, y and K. The eigenvalues of A_K/(pi eps) and of h below -0.01 differ by at most 3.9 eta. So the true error is about eta, uniformly in q; the lemma allows eta^(1/5).

### 3.8 Lemma 9 (gluing with a rate): right

- d = min(a' - a, b - b') = exp(-sigma)(exp(sigma/2) - 1) k^2. Right, the second one is the smaller one.
- N(A_K, pi eps e) = n for all e in [a + delta, b - delta] implies that A_K has no spectrum in pi eps [a + delta, b - delta). Right, since N is the dimension of the spectral space for the open half-line. So the distance to the spectrum is at least pi eps (d - delta).
- ||R_K|| <= C/(eps k^2), then ||D psi|| <= C ||chi_K f||/(sqrt(eps) k^2) from (6), using k <= 1. The commutator formula is right. ||T_K|| <= C (sqrt(eta) + eta)/k^2, because q eps/sqrt(eps) = sqrt(eta) and (q eps)^2/eps = eta. At each point at most two T_K f are not 0. So ||T|| <= C sqrt(eta)/k^2 <= (C/C_sigma) eta^(3/10) < 1. A bounded self-adjoint operator that is onto is invertible.
- (ii), upper bound: the localisation formula has the error C (q eps)^2 = C eta eps, and b - delta - b' >= d - delta >= 3 delta is larger than C eta. The number of conditions is n for each K, and the number of K is M/ell + O(1). Right.
- (ii), lower bound: the spaces W_K have dimension at least n, their elements live in |n - c_K| < ell/4, where zeta_K = 1. Different K have distance at least ell/2 >= 8, so there are no mixed terms, also not from L. Right.
- Irrationality of alpha is not used. The constant C_sigma does not depend on n. Both points are needed in Section 7 of the text.

### 3.9 Proof of Theorem 1: right

- J >= (nu/(10 pi)) log(1/eta) - C from k_j^2 >= kappa_0^2 exp(-2 pi (j-1)/nu) and the condition C_sigma eta^(1/5) <= k_J^2. The constant C is uniform for mu in the compact set.
- The first interval is dropped, because n_1 = 0 is not excluded. For j >= 2 we have n_j >= 2(j-1) >= 2. Right.
- *Spectrum between I_j and I_{j+1}* (the rank argument). H' = H without the two bonds at the ends of the box; H' - H has rank at most 4 (in fact 2 conditions are enough for functions in the box). If H_M has 5 eigenvalues in the open interval (E_1, E_2), a combination f of the eigenvectors is in the kernel of H' - H, and ||(H - E) f|| < ((E_2 - E_1)/2) ||f|| with the midpoint E. This contradicts the gap [E_1, E_2]. So the counting function of H_M grows by at most 5 from E_1 to E_2, but by Lemma 9(ii) it grows by 2 q eps M + O(1). Right. The eigenvalues of a Jacobi matrix are simple, so the endpoint E_2 adds at most 1.
- *Below I_2*: n_2 >= 2, so H_M has eigenvalues there, and H_M >= inf spec(H). *Above I_J*: the spectrum of H has a point within lambda < 1 of 0. Right.
- The gaps meet (-2 - 5 pi eps, -2): h >= -mu, and h has an eigenvalue below a_2, so a_2 > -mu > -5. Right.
- Density of states and symmetry: right. *Remark.* The sentence on the gaps near +2 is true for rational alpha too, because the theorem holds for every (x,y), and H_{x,y} is unitarily equivalent to -H_{x,y+1/2}.

### 3.10 Corollary 2: right

- *Openness.* N gaps are fixed by N points outside the spectrum and N+1 points of the spectrum in alternating order. Both kinds of points survive a small perturbation in norm. Right.
- *(a).* a_{n+1} >= 1/eta_N gives eta_n^* < eta_N. The interval of couplings goes to 0. Right.
- *(b), density.* The intervals are disjoint: elements of the later one are below (9 pi/64) q_{n+1}^(-3/2), those of the earlier one are above (7 pi/8) q_{n+1}^(-3/2). Each has the logarithmic length log((2+kappa)/(2-kappa)) >= kappa. The set of the n has positive density by Birkhoff's theorem, and log q_n <= C_0 n. Right. One can take c_N = 2 kappa delta_N/(3 C_0).
- *(b), limsup.* Borel-Bernstein: a_{n+1} >= n infinitely often and a_{n+1} <= n^2 eventually, for almost every alpha (sum 1/n diverges, sum 1/n^2 converges). lambda_n >= pi/((n^2+1) q_n^(3/2)) >= 1/(n^2 q_n^(3/2)). Then log(1/lambda_n) <= (3 C_0/2 + 1) n and G >= c log n - C. Right.
- *(c).* eta_n^* <= q_n/q_{n+1} <= q_{n+1}^(-1/2), lambda_n >= q_{n+1}^(-5/4). The quotient of the logarithms is at least 2/5. The set is a countable intersection of open dense sets in the irrational numbers: near every rational number p/q there are irrational alpha with a very large next partial quotient. Right.
- *(d).* I recomputed all constants: eta <= lambda Q^(3/2)/(pi mu) <= eta_N; two intervals of length at least kappa lambda/(2 pi sqrt(Q)) for each fraction; the number of the fractions is (9/(4 pi^2) + o(1)) Q^2 = 0.228 Q^2 >= Q^2/5; the product is (3/10) kappa eta_N. The intervals of different fractions are disjoint, since 2/(4 Q^2) < 1/Q^2. Right.

### 3.11 The table of all places of [P] (Section 9), and the list in the first version

The coordinator asked for this above all. I went through [P] line by line.

*Frozen version.* The table is complete, and all numbers of lemmas and sections are right (compared with a fresh compile of the source). In [P] the parameter mu enters
- in Section 3 only through lambda q^(-1/2) = pi eps mu (algebra);
- in Lemma 9 only through lambda <= C sqrt(q) eps, at one place (the last multiplication);
- in Lemma 10 only through |V_K| <= C eps;
- in Lemma 4, in (2.1) and in Section 2.2 for all mu >= 0.

So 0 < mu <= 5 is enough, with absolute constants. The lower bound mu >= 4 is used in [P] only in Sections 6.1 and 6.2; these two calculations are done again in Section 8 of the text with mu >= 7/4. [P, Corollary 5], [P, Lemma 11(b),(c)] and [P, Section 5.3] are not used any more. [P, Section 5.2] and [P, Proposition 12] are not quoted but proved again (Lemma 9).

*First version, Lemma 8.* The list of six changes (Corollary 5; Section 3; Lemma 11 with n+1 sequences in place of three; Section 5.2; trial spaces (5.7), (5.8) of dimension n; Proposition 12 with n conditions, and no use of irrationality) is complete too. The remaining place, the bound lambda <= 5 pi eta < 2 in [P, Section 5.3] for the spectrum above the gap, was replaced there by a counting argument. So also the weaker theorem of the first version was proved.

## 4. Computations

All my runs used one core. Programs and outputs are in `audit-2/`.

### 4.1 The author's program for Proposition 5, run again

`many-gaps/verify_free_arc.py`, sha256 `18d70c2ec6ff6b8b27c43c98b48de5927e30786e6c5132cd56b22d32a2e764e3`.

| mu | intervals (tries) in the text or output | my run | result |
| --- | --- | --- | --- |
| 2 | 1230 (1851) | 1230 (1851), 75 s | VERIFIED |
| 3 | 1064 (1568) | 1064 (1568), 63 s | VERIFIED |
| 4 | 767 (1049) | 767 (1049), 63 s | VERIFIED |
| 9/2 | 7156 (10899) | 7156 (10899), 1330 s | VERIFIED |

My outputs `rerun_author_mu*.txt` agree with the author's outputs in every line, apart from the times.

### 4.2 My own proof of Proposition 5 (`audit-2/free_arc_bracket.c`)

I wrote this program before I opened the author's program. It has no Taylor expansion of the solutions and does not use Arb or FLINT.

*Method.* [0,S] is divided into cells of length H. In a cell let vb be the mean of the potential for the central phase, and W(s) the integral of (potential - vb) from the left end of the cell. Then W = 0 at both ends and |W| <= mu (t+H) H^2/4. For p = y' - W y we get y' = p + W y, p' = (v - v_0 + vb - W^2) y - W p. The Pruefer angle of (y,p) satisfies differential inequalities with constant coefficients on the cell. The solutions of the two comparison systems are explicit (cos, sin, or cosh, sinh). So the program follows one vector for the lower bound and one for the upper bound of the angle, for a whole interval of phases of length 2d. At S the condition (2) is tested with the signs of L_+ and L_- at both vectors, for all values of w and Phi of the interval of phases. All operations have directed rounding (interval arithmetic in double precision, sines and cosines of the large arguments in quadruple precision with a safety margin).

*Results.* Every row of Proposition 5 is proved, for every real phi and both solutions:

| mu | S | beta | gamma | d | H | intervals of phases | smallest distance of a bound to beta | time |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 8 | 1.177 | 0.0625 | 2^-10 | 2^-8 | 3217 | 0.1131 | 2 s |
| 3 | 8 | 2.174 | 0.07 | 2^-11 | 2^-8 | 6434 | 0.1119 | 3 s |
| 4 | 10 | 0.189 | 0.05 | 2^-12 | 2^-8 | 12868 | 0.0690 | 8 s |
| 9/2 | 16 | 1.342 | 0.025 | 2^-14 | 2^-9 | 51472 | 0.0280 | 105 s |

With a finer mesh it also proves larger arcs: gamma = 0.15 for mu = 2, 0.13 for mu = 3, 0.07 for mu = 4. So for these three values the numbers in the text are not at the edge.

*Tests that must fail, and do fail* (all phases): mu = 2 with gamma = 0.2; mu = 3 with beta = 2.6 and gamma = 0.07; mu = 4 with gamma = 0.09; mu = 9/2 with gamma = 0.045. In each case (2) is false for these numbers, and the program reports phases that are not certified (3988, 1001, 2010, 3858).

*Cross-check in floating point* (`audit-2/check_angles_fine.py`, DOP853, with Phi from incomplete Gamma functions): the smallest distance of an angle to beta modulo pi is 0.17629 (mu = 2), 0.15551 (3), 0.07990 (4), 0.04086 (9/2). The critical phases are near 3.6. The two programs and this integration agree.

### 4.3 The full operator H (`audit-2/lattice_counts.c`)

Floating point, no proof. The program counts the eigenvalues of H on a box of N sites below E = -2 + pi eps e. alpha has a denominator of about 2^63, so on the box it acts like an irrational number. The theorem predicts that the count is constant in the common gaps, and equal to n_j q eps N up to a bounded error.

*mu = 4, eta = 1.06e-6, 318.5 stationary points in the box.* The common gaps of the h are around -0.0375 and -3.2e-4.

| p/q | sites | e = -0.0425, -0.0375, -0.0335 | e = -3.6e-4, -3.2e-4, -2.9e-4 | outside: e = -0.02, -0.003, -2e-4 |
| --- | --- | --- | --- | --- |
| 0/1 | 3.0e8 | 636, 636, 636 | 1272, 1272, 1272 | 724, 1011, 1344 |
| 1/2 | 6.0e8 | 638, 638, 638 | 1276, 1276, 1276 | 716, 1001, 1335 |
| 1/3 | 9.0e8 | 636, 636, 636 | 1272, 1272, 1272 | 709, 967, 1330 |
| 2/5 | 1.5e9 | 638, 638, 638 | 1276, 1276, 1276 | 722, 991, 1340 |
| predicted | | 2 * 318.5 = 637.1 | 4 * 318.5 = 1274.2 | |

*mu = 9/2, eta = 1.06e-7: three gaps.* The common gaps of the h are around -0.0749, -1.17e-3 and -1.825e-5 (Bessel formula, Section 3.5).

| p/q | sites | stationary points | e = -0.075 | e = -1.21e-3, -1.17e-3, -1.13e-3 | e = -1.89e-5, -1.825e-5, -1.76e-5 | outside: e = -0.01, -2e-4, -1e-5 |
| --- | --- | --- | --- | --- | --- | --- |
| 0/1, alpha > p/q | 1.5e9 | 159.3 | 318 | 636, 636, 636 | 954, 954, 954 | 454, 755, 989 |
| 1/3, alpha > p/q | 4.5e9 | 159.3 | 318 | 636, 636, 636 | 954, 954, 954 | 486, 784, 1002 |
| predicted | | | 2 * 159.3 = 318.5 | 4 * 159.3 = 637.1 | 6 * 159.3 = 955.6 | |
| 2/5, alpha < p/q | 3.0e9 | 63.7 | 128 | 256, 256, 256 | 384, 384, 384 | 184, 310, 395 |
| predicted | | | 2 * 63.7 = 127.4 | 4 * 63.7 = 254.8 | 6 * 63.7 = 382.2 | |

An earlier run with a slightly different eta (7th digit) has other phases of the wells. Its counts outside the gaps are different (500 in place of 454 at e = -0.01), and its counts in the three gaps are the same.

*When do the gaps open?* For mu = 4 the first gap is there for eta = 1e-3. The second one is not there for eta = 1e-3, 3e-4, 1e-4, 3e-5; it is there for eta = 1e-5 (`lattice_mu4_eta.txt`). So the natural condition is about k^2 >= 30 eta, not k^2 >= C eta^(1/5). With it the number of gaps near -2 would be about (nu/(2 pi)) log(1/eta). The text says that its power is not optimal.

### 4.4 The other programs of the author

They are floating point programs and not a part of the proof. I ran them again (`rerun_author_other.txt`).

| Program | Text, Section 10 | My run |
| --- | --- | --- |
| `arcs.py`, `arcs2.py` | half of the largest free arc: 0.177, 0.179, 0.156, 0.120, 0.080, 0.041, 0.006 for mu = 2, 2.5, 3, 3.5, 4, 4.5, 5 | the same |
| `ode_check.py` | 0.177, 0.156, 0.080, 0.041 | 0.1769, 0.1562, 0.0799, 0.0408 on the grid of 210 phases (see S2) |
| `check_gaps.py` | below 0.0005 for k <= 0.003 | largest value 0.00048 |
| `h_eigs2.py`, mu = 4, 36 phases | e_2 <= -0.0427, e_3 >= -0.0330, e_4 <= -3.67e-4, e_5 >= -2.85e-4 | -0.04270, -0.03297, -3.675e-4; my run stopped before e_5 |
| `lattice_second_gap.c` (ancillary version of the paper, two starting points) | 2.00 and 4.00 in the two gaps | the same: 2.0000 and 4.0000 |

With 96 phases (`model_eigenvalues.py` of the paper) the common gaps are a little smaller: e_2 <= -0.0425, e_3 >= -0.0332, e_4 <= -3.66e-4, e_5 >= -2.873e-4. The text says "for all these phases", so it is right.

### 4.5 My own count for Proposition 7 (`audit-2/eigcount.c`)

This program uses another integrator (Magnus, order 4) and no angle. It counts the zeros of the even and of the odd solution with energy E. The energies E are the centres of the common gaps from the Bessel formula of Section 3.5. For each E the numbers are the same for all 24 phases:

| mu | E | eigenvalues below E: even, odd | n_j |
| --- | --- | --- | --- |
| 2 | -9.10e-6 | 1, 1 | 2 |
| 3 | -4.10e-3 | 1, 1 | 2 |
| 3 | -4.97e-6 | 2, 2 | 4 |
| 4 | -3.75e-2 | 1, 1 | 2 |
| 4 | -3.25e-4 | 2, 2 | 4 |
| 4 | -2.81e-6 | 3, 3 | 6 |
| 9/2 | -7.49e-2 | 1, 1 | 2 |
| 9/2 | -1.17e-3 | 2, 2 | 4 |
| 9/2 | -1.83e-5 | 3, 3 | 6 |

This agrees with n_{j+1} = n_j + 2. Between these gaps the numbers depend on the phase (mu = 4, E = -0.2, -0.01, -1.2e-3, -1e-4).

## 5. How large are the constants?

This is not an objection. A reader should know it.
- The proof gives c = nu/(10 pi) (minimum over the small interval of mu): 0.0159, 0.0298, 0.0421, 0.0481 for mu = 2, 3, 4, 9/2.
- So one more gap needs a smaller eta, by the factor exp(-10 pi/nu): 5e-28, 3e-15, 5e-11, 9e-10.
- Corollary 2 uses mu_0 = 2. With mu_0 = 9/2 the constants c', c'' would be three times larger. This does not matter for the statement.
- C, kappa, c_N are not explicit, because of the compactness in Corollary 5' and Proposition 7 and the constants in [P]. The other steps are explicit in principle. This is an improvement over the first version, where compactness was also used in the gluing.

## 6. Literature check

Search on 22 December 2026: arXiv, zbMATH, web search, references of [P].

- **Read (2025)**, arXiv:2309.06434; I read the source. Theorem 1: for V = lambda |x|^(a-2) sin|x|^a + o((|x| ln|x|)^-2) in R^d the number of eigenvalues of -Delta - V below -E is (2 pi)^-1 |ln E| * sum_k sqrt((lambda^2/(2a^2) - (d-2)^2/4 - Lambda_k)_+) + O(1). For d = 1, a = 2 there are two terms with Lambda = 0, and the result is (nu/pi)|ln E| + O(1) with the nu of the text. This is the law of Proposition 7: two more eigenvalues when |ln E| grows by 2 pi/nu. Corollary 2 there: the eigenvalues are comparable to exp(-k/M), M = nu/pi. The theorem is stated for sin|x|^a, so for the phases phi = +-pi/2 only; the proof works for every phase. It does not give the position of the eigenvalues, and it does not compare different phases. So Proposition 7 does not follow from it, but the credit is necessary.
- Quoted by Read, not read by me: Willett, Ann. Polon. Math. 21 (1969), 175-194; Wong, Trans. AMS 144 (1969), 197-215 (sin(x)/x, critical coupling 1/sqrt 2); Sasaki, Integral Equations Operator Theory 58 (2007), 563-571; Raikov, J. Math. Anal. Appl. 438 (2016), 551-564; Kirsch and Simon, Ann. Phys. 183 (1988), 122-130; Hassell and Marshall, Trans. AMS 360 (2008), 4145-4167.
- I found no earlier result on many gaps of the skew-shift operator with cosine potential and irrational alpha. Krueger (2011) has rational frequencies and special phases, see [P, Section 1.5]. Kachkovskiy, Parnovski and Shterenberg (Comm. Math. Phys. 2025) have infinitely many gaps for monotone quasi-periodic potentials, which is another model.

So the theorem is new as far as I can see. The method (many wells, gluing, free arc) is an extension of [P].

## 7. Fixes, exact old and new text

The patch `audit-2/many_gaps_fixes.diff` contains all of them. It applies to the frozen file (sha256 `7c2624db...`); the result has the sha256 `ae662d05df7dc6874f62e99d6aacc814c1395b83bedf9c4ed92c94d954f693bd`. M1 to M4 are required. S1 to S3 are small and optional.

**M1 (credit), Section 11.** After the sentence that ends with "Birkhoff's theorem for the Gauss map)." add a new paragraph:

```text
The logarithmic law for one model operator is not new. L. Read (Ann. Henri Poincaré 26 (2025), 81–97, arXiv:2309.06434) proved in his Theorem 1, for the potential \(\mu\sin(s^2)\) (that is \(d=1\), \(\alpha=2\) there, and \(\varphi=\pm\frac\pi2\) here), that the number of eigenvalues below \(-E\) is \(\frac\nu\pi\log\frac1E+O(1)\) for \(E\to0\) if \(\mu>\sqrt2\), and that it is bounded if \(\mu\le\sqrt2\). In his Corollary 2 he gets that the eigenvalues are comparable to a geometric sequence with the ratio \(e^{-\pi/\nu}\). His proof uses a similar transformation, and it works for every phase. Earlier results on such oscillating potentials are due to Willett (1969), Wong (1969), Sasaki (2007) and Raikov (2016); see the references in Read's paper. The new point in Sections 1 to 4 is that for some \(\mu\) the gaps between these eigenvalues are common to all phases \(\varphi\) (Propositions 5 and 7).
```

**M2 (wrong digit), Section 10, `h_eigs2.py`.** 2 pi/nu = 4.74964 for mu = 4, and exp(4.74964) = 115.543.

```text
old: The predicted ratio is \(e^{2\pi/\nu}=115.6\).
new: The predicted ratio is \(e^{2\pi/\nu}=115.5\).
```

**M3 (status), head of the text and Section 12, last item.**

```text
old: Written by an AI agent; not audited yet; no human has checked it.
new: Written by an AI agent. Audited once by another AI agent (`AUDIT-2-many-gaps.md`); there is no reconstruction from the statement, and no human has checked it.

old: The computer-assisted step is Proposition 5. It has not been repeated with an independent program.
new: The computer-assisted step is Proposition 5. The audit proved it a second time, for all four rows, with its own program and a different method (`audit-2/free_arc_bracket.c`: piecewise constant comparison potentials and directed rounding, no Taylor expansion of the solutions, no ball arithmetic).
```

**M4 (size of the constant), Section 12.**

```text
old: - The constants \(\kappa,c,C,c_N\) are not explicit. The power \(\eta^{1/5}\) is not optimal.
new: - The constants \(\kappa,C,c_N\) are not explicit. The proof gives \(c=\min_{\mathcal M}\frac\nu{10\pi}\). So one more gap costs a factor \(e^{10\pi/\nu}\) in \(\frac1\eta\); this is about \(2\cdot10^{27}\) for \(\mu=2\) and about \(10^9\) for \(\mu=\frac92\). The theorem is a statement about the limit \(\eta\to0\). The power \(\eta^{1/5}\) is not optimal.
```

**S1, Section 12, first item.** The proof of (c) gives c'' log(1/lambda) - C along a sequence, and (c) is a statement on the limsup.

```text
old: and for generic \(\alpha\) it is at least \(c''\log\frac1\lambda\) along a sequence.
new: and for generic \(\alpha\) it is at least \(\frac12c''\log\frac1\lambda\) along a sequence \(\lambda\to0\).
```

**S2, Section 10, `ode_check.py`.** 0.177 is the value on the grid of 210 phases (and half the length of the free arc). The minimum over all phases is 0.1763.

```text
old: is 0.177, 0.156, 0.080, 0.041 for \(\mu=2,3,4,\frac92\)
new: is 0.176, 0.156, 0.080, 0.041 for \(\mu=2,3,4,\frac92\)
```

**S3, Corollary 2(d).** This is what the proof gives, and it avoids the question whether the set is measurable (it is).

```text
old: the set of all irrational \(\alpha\in(0,1)\) with \(G(\alpha,\lambda)\ge N\) has measure at least \(c_N'\).
new: the set of all irrational \(\alpha\in(0,1)\) with \(G(\alpha,\lambda)\ge N\) contains all irrational points of an open set of measure at least \(c_N'\).
```

## 8. Label, public sentence, sentences not accepted

### 8.1 Label

"Audit only": one hostile audit by another AI agent, the computer part proved by two independent programs, no reconstruction, no human check. By the rule of the README this gives no green disk. The result is an addition to P192, not the solution of another problem of the list.

### 8.2 Accepted public sentence

> Addition (audit only). If q^2 |alpha - p/q| = eta is small and lambda = pi mu sqrt(q) |alpha - p/q| with mu close to 2, 3, 4 or 9/2, then the spectrum of the skew-shift operator with cosine potential has at least c log(1/eta) - C gaps, with constants c > 0 and C that do not depend on p/q and the phases. Consequently, for almost every alpha the number of gaps is unbounded as lambda -> 0: for every N there are arbitrarily small couplings for which the spectrum has at least N gaps. One step of the proof is a computer calculation in interval arithmetic; it was done with two independent programs. The proof was written by an AI agent and audited by another one. It is unrefereed, there is no independent reconstruction, and no human has checked it.

Short form: "For almost every frequency the number of spectral gaps is unbounded along a sequence of couplings lambda -> 0 (audit only)."

### 8.3 Sentences that must not be used

- "The number of gaps tends to infinity as lambda -> 0." Only the limsup is known.
- "The spectrum has infinitely many gaps", "the spectrum is a Cantor set", "all gaps are open". For fixed (alpha, lambda) the construction gives finitely many gaps.
- "For every small coupling" or "for most small couplings" with a fixed alpha. The lower logarithmic density is only shown to be positive.
- "For every alpha", "for the golden mean", "for Diophantine alpha" without "almost every". The method needs a good rational approximation.
- "Many gaps at large coupling."
- "With explicit constants." Only c is explicit.
- "Independently reconstructed", "verified", "proved by several groups", "refereed".
- "The geometric law for the eigenvalues of -d^2/ds^2 + mu cos(s^2+phi) is new." See Section 6.

## 9. What I did not check

- The interval library behind the author's program (Arb/FLINT, python-flint), the compiler and the hardware. My own program does not use the library, but it uses the same machine.
- [P] itself was not audited again. For this report I read again its Sections 2.1, 2.2, 3, 4, 5, 6 and 7.1 for the dependence on mu.
- The papers of Willett, Wong, Sasaki, Raikov, Kirsch-Simon and Hassell-Marshall. I know them only from Read's paper. Krueger (2011) and the paper on monotone potentials I know from the first audit and from abstracts.
- The floating point tests have no error bounds.
- I did not try to find the best power in place of eta^(1/5).

## 10. The paper `papers/p192-many-gaps-skew-shift.tex`

While I worked, the author wrote a paper from the frozen text, and then a second version with the fixes of this report. I audited both.

| Version | sha256 of the tex file | sha256 of the pdf file | Verdict |
| --- | --- | --- | --- |
| 1, 15:21 UTC, copy `audit-2/paper_v1521.tex` | `5c9a9685bf3e8fed75f131930969b842bf8f6a8a43526ed88312aaa6588d2c0b` | `78691a66b8e04b6cd91cc014420ca1789e27c79132aa5ae0f9222feeacafb9d1` | VALID WITH MINOR FIXES. Required: the Provenance and the size of c |
| 2, 15:49 UTC, copy `audit-2/paper_v1549.tex` | `d1036e601f2340ee9e26085b9c002d397ee9e123c4aa613accceedfac0f72db9` | `8af83195ca90f36dc410470186c4bc75bad9a34acb5193276a387aa6359c6c0e` | **VALID**. No required fix is open |

*Version 1.* I read it from the first to the last line.
- The statements 1 to 9 have the same numbers as in the frozen text. The statements, constants and proofs agree with it. I checked the constants in the proof of the corollary once more in the paper.
- New sentences that I checked: the derivation of the equations for x_1' and x_2'; the identity (u' du/de - u du'/de)' = u^2 and its two boundary values; the sentences about what the program tests; Sections 1.2 to 1.5.
- The credit to Read and to Kirsch-Simon was already there, and the number 115.5 too.
- Patch with my fixes for this version: `audit-2/paper_fixes.diff`. It is not needed any more.

*Version 2.* I compared it with version 1 word by word. Six lines are different. I checked each of them:

| Place | Change | Check |
| --- | --- | --- |
| Corollary 2(d) and the end of its proof | "contains all irrational points of an open set of measure at least c_N'" (S3) | right; the intervals are open because of the strict inequality for mu |
| Section 1.1, end | c = min nu/(10 pi), the factors 2 * 10^27 and 10^9; "we do not know whether G(alpha,lambda) tends to infinity" (M4) | right |
| Section 1.2 | the half-length of the arc is larger than the error | right |
| Section 1.3 | Willett, Wong, Sasaki, Raikov; the new point is that the gaps are common to all phases (M1) | right |
| Provenance | text of this audit (M3) | right |

The Provenance of version 2 says what the audit did, and it is correct: "It was checked in one hostile audit by another AI agent. [...] There is no independent reconstruction of the proof from the statement. [...] No human has checked the proofs."

I compiled both versions: 16 pages, no warning, no undefined reference. For both versions the text of my pdf file is identical with the text of the author's pdf file (version 2: sha256 of the text `8bc4ac1c2dab7c6ac95eb1bffdd3962d3277ec6ac9b8c24416fb688024276138`).

*Section 7 and Figure 1 of the paper* (floating point, not used in the proof).
- The four inequalities for e_2, e_3, e_4, e_5 hold for 192 phases with my integrator (`eigcount.txt`).
- Figure 1, left: I compared six phases for both solutions with my angles. The largest difference is 5e-4. This is the size of the term c_2/S^4 of Phi that the floating point program leaves out.
- Figure 1, right: I computed the 384 plotted values of the first and second even and odd eigenvalue again, and 12 values of the third ones (`figure_check.txt`). The plotted first even and first odd eigenvalues have relative errors up to 0.7 per cent, because the program interpolates a steep function on a grid in log k. All others have errors below 0.07 per cent. This cannot be seen on the logarithmic scale, and no number in the text depends on it. No change is needed.
- The ancillary programs `free_arcs.py`, `ode_check.py`, `model_eigenvalues.py` and `lattice_second_gap.c`, run again, give the outputs of the ancillary folder digit by digit. The program for Proposition 5 in this folder is the one of Section 4.1 (only the first lines of its comment are different).

## 11. Files in `audit-2/`

| File | Content |
| --- | --- |
| `CONSTRUCTOR-2_1427.md`, `CONSTRUCTOR-2_1447.md` | copies of the first and of the frozen version |
| `paper_v1521.tex`, `paper_v1549.tex` | copies of the two versions of the paper |
| `make_fixes.py`, `many_gaps_fixes.diff` | the fixes of Section 7 for the frozen text, with a test that every old string occurs exactly once |
| `make_paper_fixes.py`, `paper_fixes.diff` | the fixes for version 1 of the paper (done in version 2) |
| `free_arc_bracket.c`, `free_arc_bracket_out.txt` | my proof of Proposition 5, all four rows, larger arcs, and the tests that must fail |
| `rerun_author_mu2.txt`, `_mu3.txt`, `_mu4.txt`, `_mu9_2.txt` | the author's rigorous program, run again |
| `rerun_author_other.txt` | the other programs of the author, run again |
| `check_lemma34.py`, `.txt` | computer algebra for Lemmas 3 and 4, values of E_S |
| `check_angles.py`, `check_angles_fine.py`, `.txt` | angles at energy 0 with DOP853 |
| `lemma6.py`, `lemma6.txt`, `dec.c` | decaying solution against the Bessel function (Lemma 6) |
| `eigcount.c`, `eigcount.txt` | numbers of eigenvalues of h for many phases (Proposition 7) |
| `figure_check.c`, `figure_check.txt` | the eigenvalues in Figure 1 of the paper |
| `lemma8.py`, `lemma8.txt` | eigenvalues of A_K against those of h (Lemma 8) |
| `lattice_counts.c`, `lattice_mu4_two_gaps.txt`, `lattice_mu45_three_gaps.txt`, `lattice_mu4_eta.txt` | the full operator H |
