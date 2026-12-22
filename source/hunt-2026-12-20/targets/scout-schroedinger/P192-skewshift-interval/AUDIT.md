# AUDIT of P192: gaps in the spectrum of the skew-shift operator with cosine potential

Auditor: audit agent (Cursor agent, AI). Date: 22 December 2026. First version 12:51 UTC. Final version: 14:09 UTC. It covers version 3 of the paper (13:48 UTC), NOTE.md (13:49 UTC) and SHEET-TEXT.md (13:51 UTC); see Section 11.8. The version of 13:40 UTC covered the paper of 12:58 UTC.
Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`. I worked alone. I did not change any file of the author.

| Text | sha256 | Verdict |
| --- | --- | --- |
| `CONSTRUCTOR.md` (frozen, 11:53 UTC), copy `audit/CONSTRUCTOR_as_audited.md` | `d7411233f3c7e1c069233ceff09cdc1c6871b67523214d21a55dfb0e215f97c5` | **VALID WITH MINOR FIXES** (Sections 1 to 9). All fixes are made in NOTE.md, part C, and in the paper. |
| `NOTE.md` (13:49 UTC). Parts A to C are the same as in the copy `audit/NOTE_as_audited.md` (`464783df...`); part D is new. | `bc0bd6832e567ad58291d046a2301223d0c50a545bb5c9c9ec681c9b9f7e613a` | **VALID** (Section 10): B1, B2, B3 and their proofs are right. The two corrections that I asked for are in part D. |
| **Paper, version 3**, `papers/p192-skew-shift-spectral-gaps.tex` (13:48 UTC), copy `audit/paper_v1348_as_audited.tex` | `2e0c45285ec6949514ea04677da3d15727b25194ccde777dd1ee2203f514eeed` | **VALID WITH MINOR FIXES** (Section 11). Every statement and every proof is right. The only required fix is a credit: P13 in Section 11.8. |
| **The same with the patch `audit/paper_fix_P13_P14.diff`** | `8f99dddb6b76e70b5376292a5795ef1dc75459c5dcd3ce83dba6ccbddf09ec5d` | **VALID.** No required fix is open. |

NOTE.md is by the author. I opened it only after the coordinator said so (12:54 UTC), so Sections 1 to 9 were written without it, except for the places that name it.

## Verdict: VALID. Version 3 of the paper still needs one credit (fix P13); with my patch no required fix is open

In the words of the protocol: version 3 as it stands is VALID WITH MINOR FIXES, and version 3 with the patch is VALID.

Theorem 1, Corollary 2, the additions B1 to B3 and all other statements of the paper are correct. I derived every step again. I found no gap and no error in the proofs. Lemma 1 (Proposition 3 of the paper), the computer part, is proved a second time, with my own program and a different method. A test of the full operator with up to 6 * 10^9 sites and with q up to 1009 shows the gap at the predicted place, with the predicted number of states below it.

The three most serious issues are these. None of them concerns the mathematics.

1. **Credit and novelty: Bourgain's paper of 2002, Part I, is missing in version 3.** (Found after my report of 13:40 UTC.) J. Anal. Math. 87 (2002), 37-75, treats this very operator at small coupling: Theorem 2 gives some point spectrum for every lambda > 0 and a set of frequencies of positive measure. Page 37 also says: "some of the results below (assuming omega small) do imply the presence of gaps in the spectrum (see Section 6)". By the context and by three later papers this seems to concern the almost Mathieu operator, not the skew-shift (Section 6.2). But only the first two pages are free, and I could not read Section 6. The paper must cite Part I and say this (fix P13, Section 11.8). A person with access to a library should read Section 6 of Part I. Until then every claim of novelty needs the words "as far as we know".
2. **Status.** There is one audit. There is no reconstruction from the statement, and no human has checked the proof. Bourgain's page was read only in a machine-made text. Every public text must say this. By the rule of the README there is no green disk (Section 8.1).
3. **Scope.** The theorem refutes the statement "for every lambda =/= 0". It gives gaps at small couplings only, and it says nothing about large coupling, the golden mean, or most pairs (alpha, lambda). The constant eta_0 is not explicit. The paper and the sheet say this correctly. A shorter public text can easily become wrong here (Section 8.3).

The issues of the earlier versions of this report are settled: the statement of the scope, the primary source and the author of arXiv:1309.0560 (12:51 UTC), and the two wrong remarks on numerical work and the credits to Takase and Krueger (13:40 UTC).

## 1. Claim as stated (my words)

Operator on l^2(Z): (H psi)(n) = psi(n+1) + psi(n-1) + lambda cos(2 pi (y + nx + n(n-1) alpha/2)) psi(n).

*Theorem 1.* There is an absolute eta_0 > 0. Let p/q be reduced, 0 < eps = |alpha - p/q| <= eta_0/q^2 and lambda = (9 pi/2) sqrt(q) eps. Then for every (x,y) the interval [-2 - 0.077 pi eps, -2 - 0.073 pi eps] contains no spectrum of H, and there is spectrum on both sides of it.

*Corollary 2.* (a) For every irrational alpha with unbounded partial quotients (so for Lebesgue almost every alpha) there are lambda_j -> 0 such that the spectrum of H has a gap. (b) The set of the alpha for which some lambda > 0 gives a gap contains an open dense set. (c) For every alpha in (0, eta_0] the coupling (9 pi/2) alpha gives a gap.

The proof has one part that uses a computer (Lemma 1: the operators -d^2/ds^2 + (9/2) cos(s^2 + phi), all phi, have a common gap between the second and the third eigenvalue). The rest is pen and paper. eta_0 is not explicit (compactness).

## 2. Does it answer the question of the sheet?

### 2.1 Side by side

| | text |
| --- | --- |
| Sheet, question | "Is the spectrum of a quasi-periodic model from Chapter 15 an interval?" |
| Sheet, what remains | "the skew-shift operator at every coupling lambda>0" |
| Bourgain's book, end of Chapter 15, Remark 3 (p. 114), operator (15.53) = lambda cos(x_1 + n x_2 + n(n-1)/2 omega) delta_nn' + Delta | "(we assume omega diophantine and make statements x a.e.) [...] the "conjectured" behavior for (15.53) is as follows (i) If lambda =/= 0, then L(E) > 0 for all energies (ii) For all lambda =/= 0, (15.41) has p.p. spectrum with Anderson localization (iii) There are no gaps in the spectrum. Based on the weakly mixing properties of the skew shift, the expected behavior is thus that of the random case." |
| Damanik, survey, Skew-Shift-Problem | "Show the following statements for every lambda > 0: The spectrum is an interval. [...]" |
| Theorem | For almost every alpha (so also for almost every Diophantine alpha) there are arbitrarily small lambda > 0 for which the spectrum is not an interval, for every (x,y). |

The normalisation is the same in all four places: Delta has entries 1 for |n-n'| = 1 and 0 on the diagonal (book, after (1.7)); lambda stands in front of the cosine (Damanik: 2 lambda); omega = 2 pi alpha. The condition of the book, ||k omega|| > c|k|^{-2} for all k =/= 0 (15.0), holds with some c > 0 for almost every omega. So almost every omega with (15.0) is a counterexample to (iii), if (iii) is read for all lambda =/= 0. This is the natural reading, because (i) and (ii) have this quantifier and lambda = 0 is trivial.

So the answer is **yes: it is a negative answer to the question as Bourgain and Damanik stated it.**

How I read the book: a machine-read text on a document web site (`audit/refs/bourgain_book_ch15_remark3_excerpt.txt`, with the source; the text loses the stroke of "=/="). It agrees with K. Tao's list (i), (ii), (iii) (arXiv:1712.07900, Introduction), with S. Klein (arXiv:1204.3086, Section 2: "one expects no gaps in the spectrum [...] see the comments at the end of Chapter 15"), and with the quotation of p. 114 in Boshernitzan and Damanik. A person should compare it once with the printed page.

### 2.2 A trap in the sheet

The sheet quotes H. Krueger (Math. Model. Nat. Phenom. 5 (2010), 256-268): "Showing that the spectrum of this model is actually an interval is an open problem". I read that paper. "This model" stands after a theorem for f(x,y) = cos(2 pi x) + A cos(2 pi y), A > 0, with the rotation replaced by the skew-shift (x,y) -> (x+alpha, x+y). Read literally, for small A the answer is trivially no: Krueger says so himself in arXiv:1009.0913, Section 2.1 (for small A it is a small perturbation of the almost Mathieu operator, which has gaps). The model of Chapter 15 is the pure cosine of the second coordinate, (15.53). So the sheet should quote the book, not this sentence.

### 2.3 What exactly is refuted, and what is not

Refuted (by the audited theorem):
* "For every Diophantine omega and every lambda =/= 0 there are no gaps" (Bourgain's (iii); Boshernitzan-Damanik; Krueger 2012, "for all h > 0"; E. Bourgain-Chang, "also for small lambda"; Tao; Klein; Damanik-Strungaru 2026, lambda in R \ {0}; Damanik-Fillman, arXiv:2204.03543, every irrational alpha).
* "For every lambda > 0 the spectrum is an interval" (Damanik), also if only almost every alpha is asked for.
* The same for frequencies of constant type: alpha = [0; N, 1, 1, 1, ...] with N >= 1/eta_0 is a noble number and has a gap at lambda = (9 pi/2) alpha. So no Diophantine condition that allows small constants can save the statement.
* "For one fixed small lambda and almost every alpha the spectrum is an interval", and "for almost every pair (alpha, lambda)" (Section 5.1; CONSTRUCTOR.md does not say this, the paper does).

Not refuted, and open:
* large coupling, for example lambda >= lambda_0(alpha);
* a given pair (alpha, lambda) outside the sets above; in particular the golden mean at any coupling, and every alpha for which all partial quotients are below 1/eta_0;
* "for almost every alpha there are arbitrarily small (or: most small) couplings without a gap". The expectation may be true for most couplings. By the mechanism of this proof only a small share of the pairs has a gap (about one in a thousand, a numerical estimate, Section 5.3);
* localization and positivity of the Lyapunov exponent (P185, items (i) and (ii) of Bourgain): not touched.

The numerical papers are not in conflict with the theorem. Krueger 2012 and Bourgain-Chang used the potential 2 cos(2 pi omega n^2), that is alpha = 2 omega and lambda = 2, with omega = sqrt(2) or the golden mean. There q^2|alpha - p/q| is never below 0.17, and the coupling is not small. (The first version of this report said alpha = sqrt(2) and alpha = golden mean. That was the same mistake as in fix P2 of Section 11.6.)

## 3. Step-by-step check of CONSTRUCTOR.md

Each item gives my own derivation in short form. mu = 9/2 is fixed, eta = q^2 eps, L = D*D.

**3.1 Symmetry, phases. OK.** cos is even, so (alpha,x,y) and (-alpha,-x,-y) give the same operator. psi -> (-1)^n psi turns H + 2 into L + V. For irrational alpha the skew-shift is minimal, so the spectrum does not depend on (x,y). The theorem is proved for every (x,y) directly, so rational alpha is covered too.

**3.2 Essential spectrum of h_phi, (3.1). OK.** With z = r^2, int_s^oo cos(r^2+phi) dr = -sin(s^2+phi)/(2s) + (1/4) int_{s^2}^oo sin(z+phi) z^{-3/2} dz, and the last integral is at most 2 s^{-3} in absolute value (second mean value theorem). This is (3.1). With v = Sigma', |int_{s>R} v|f|^2| <= sup|Sigma| (|f(R)|^2 + 2||f|| ||f'||) <= (C/R)||f||_{H^1}^2. So v is form compact relative to -d^2/ds^2, and the essential spectrum is [0,oo). (Also known: I. Sasaki 2004 and Integral Equations Operator Theory 58 (2007), potentials such as cos(x^2).)

**3.3 Counting formula (3.2). OK.** (u' d_e u - u d_e u')' = u^2, and the bracket vanishes at infinity. So d_e(u'/u)(0) = int_0^oo u^2/u(0)^2 > 0: M increases, its zeros (even eigenvalues) and poles (odd eigenvalues) alternate. For e < -mu: v - e > 0, u is convex and positive, M < 0. So the first event is a zero of M, and the number of events below e is 2 #poles + [M(e) > 0]. For a zero t(e) of u, dt/de = int_t^oo u^2/u'(t)^2 > 0, so zeros enter only through t = 0, one at each pole of M. Hence Z = #poles. The count is right also for the case M(e) > 0 (an even eigenvalue was passed, the odd one not yet).

**3.4 The tail (3.3), signs. OK.** For N = M - Sigma: N' = k^2 - (N+Sigma)^2. At N = -k+sg: N + Sigma lies in [-k, -k+2sg], so |N+Sigma| <= k because sg <= k, and N' >= 0; backwards in s the solution goes down, into the strip. At N = -k-sg: N + Sigma <= -k, N' <= 0; backwards it goes up, into the strip. So the strip is invariant backwards. The limit solution has u = exp(int M) with int M <= -(k-sg)(s-S) + C log s, so it decays; the decaying solution is unique up to a factor. At S = 18: sg = 0.12539, and k >= 0.26 in all calls. The program stops if sg >= k.

**3.5 Propagation from 18 to 0. OK.** u'(S)/u(S) lies between the two bounds, so u is a convex combination of u_1 and u_2, also at every other point, because the equation is linear. Majorant: w(x) = mu cos(s^2+phi-2sx+x^2) - e has sum |w_n| r^n <= mu exp(2sr+r^2) + |e|. From (n+1)(n+2)U_{n+2} = sum w_i U_{n-i} one gets |U_{n+2}| r^{n+2} <= r^2 W A/((n+1)(n+2)) <= A if W r^2 <= K(K+1) and n+2 > K. With r = 10h the tails are at most 2A 10^{-(K+1)} for U and 2(K+1)A 10^{-(K+1)}/h for U'. The program uses these factors and checks the condition at each step. Zeros of a solution are at least pi/sqrt(mu) = 1.481 apart (Sturm comparison with u'' + mu u = 0); the program uses 1.4.

**3.6 Covering of all phases. OK.** |v_phi - v_phi'| <= mu|phi-phi'| and the min-max principle give the step from a grid phase to an interval of phases, with the energies moved by mu d in the right direction (down for E_-, up for E_+). The intervals are closed, have rational ends and overlap or touch. They cover [0, 6.285958], and 2 pi = 6.283185...

**3.7 The number rho. OK.** phi -> h_phi is continuous in norm (up to the bounded difference) and periodic, so the distance of spec(h_phi) to [E_-,E_+] has a positive minimum.

**3.8 Gauss sums (4.1), q even and odd, all real x. OK.** (n+q)(n+q-1) - n(n-1) = 2nq + q(q-1), so b(n+q)/b(n) = e(qx + np + (q-1)p/2) = e(kap), for q even and odd. b(n+h)/b(n) = e(hx + h(h-1)p/(2q)) e(nhp/q). So |beta_k|^2 = q^{-2} sum_h c_h sum_m e(mhp/q), and the inner sum is 0 unless q | h, because (p,q) = 1. Hence |beta_k|^2 = 1/q, for every k and every real x. My program asserts this for all q used (error below 1e-12).

**3.9 Resonance centres (4.2). OK.** (eps/2)(n-c_K)^2 = eps n^2/2 - eps n/2 + n(kap+K)/q + eps c_K^2/2 exactly if c_K = 1/2 - (kap+K)/(q eps). The set J contains each class mod q once, so V = V_K + V_K' for every K. lambda |beta_K| = pi mu eps, and 2 pi (eps/2)(n-c_K)^2 = s_n^2.

**3.10 Lemma 2: distance of om_j to Z. OK.** On W: |eps(n-c_K+1/2)| <= (3/4 + eta + eta/2)/q <= 7/(8q) for eta <= 1/12. So |om_j| >= (|j|-7/8)/q >= |j|/(8q). At the other end, |j| <= q/2 and q >= 2 give 1 - |om_j| >= 1/2 - 7/(8q) >= 1/16 >= |j|/(8q). This is the dangerous place (j near q/2), and it is right. |e(om)-1| >= 4 dist(om,Z) gives |a_j| <= 2q/|j|. The difference bound follows from |e(om_j(n+1)) - e(om_j(n))| <= 2 pi eps.

**3.11 Lemma 2: summation by parts and (4.5). OK.** DP - Q = sum beta_{K+j} a_j(n)(e(psi_j(n+1)) - e(psi_j(n))) = sum beta_{K+j} e(psi_j(n)). |Q| <= q^{-1/2} sum_j 8 pi eps q^2/j^2 <= C q^{3/2} eps. In a block of q sites the factor e((eps/2)(n-c_K)^2) is common to all j and has modulus 1, the numbers nj/q run over a full period, and the j are different mod q; so Parseval gives sum_I |P_0|^2 = q sum_j |beta|^2 |a_j(n_0)|^2 <= C q^2. |P_1| <= q^{-1/2} q 8 pi eps q^2 sum j^{-2} = C eta q^{1/2}. The blocks that cover W_0 end at most at c_K + 3 ell/4 + q, inside W; also n+1 is in W for n in W_0 since q >= 2.

**3.12 Lemma 2: the four products. OK.** (4.6) follows from (4.5) and max_I|f|^2 <= (2/q)||f||_I^2 + 2q||Df||_I^2. With lambda sqrt(q) = pi mu q eps the products are q eps, q^2 eps, q^2 eps^2, q^3 eps^2, that is sqrt(eta) sqrt(eps), eta, eta eps, eta^{3/2} sqrt(eps). The term with Q: lambda q^{3/2} eps = pi mu eta eps. No constant depends on q, p, x, y, K: these enter only through c_K, phases of modulus 1, and |beta| = q^{-1/2}.

**3.13 Lemma 3. OK, one condition is not written.** The lower bound |om_0| >= R sqrt(eps)/2 for |s_n| >= R - sqrt(pi eps) needs R sqrt(eps)(1/sqrt(pi) - 1/2) >= 3 eps/2, that is sqrt(eps) <= 0.0428 R. This holds if eta <= 1/600, because eps <= eta and R >= 1. The lemma assumes eta <= 1/C, so it is covered; it should be said. Upper bound 7/8 also for q = 1; then dist(om_0,Z) >= |om_0|/7. The three terms are at most (C/R)(||Df||^2 + eps||f||^2), because q sqrt(eps) <= 1 and R >= 1. The sum runs over the two sides s >= R and s <= -R separately, so nothing is needed near the centre.

**3.14 Step 1 (one window, compactness). OK.**
* *Which parameters go to a limit.* eta -> 0 and q >= 1 give eps <= eta -> 0, for bounded and for unbounded q. x, y, p, q, K enter only through c_K, phi_K and Lemmas 2 and 3. So the contradiction argument is uniform in all of them.
* *Eigenvalue.* zeta_K V has finite support, so the essential spectrum of A_K is [0,4] and pi eps e < 0 is an eigenvalue.
* *(i)* |zeta_K V_K| <= pi mu eps, and (4.3) gives at most 2C sqrt(eta)(||Df||^2 + eps||f||^2).
* *(ii)* The localization identity is right: both sides expand to sum (om_{n+1}^2 |psi_{n+1}|^2 + om_n^2 |psi_n|^2) and the cross terms differ by (om_{n+1}-om_n)^2 Re(psi_{n+1} conj psi_n). The remainder is at most (sqrt(pi eps)/R)^2.
* *(iii)* Cells have length sqrt(pi eps), so ||u'||^2 = ||D psi||^2/(pi eps) and the kinetic term is exact. ||u||^2 = 1 - ||D psi||^2/6 -> 1. The mass outside |s| <= 2R is at most C/R^2 + o(1), so u_0 is not 0. The term with V_K' is at most C sqrt(eta) sqrt(eps) sqrt(eps)/eps -> 0 after division by pi eps. The limit is an eigenfunction of h_phi in H^1 with eigenvalue in I. Contradiction.
* *Is zeta_K V the right object?* Yes. Step 2 uses only (L+V)chi_K = A_K chi_K, and this needs zeta_K = 1 on supp chi_K, nothing else. The full V (with V_K') is in A_K, so no error term is dropped in Step 2.

**3.15 Step 2 (gluing). OK.** ||R_K|| <= 1/(pi rho eps), uniform in E in the closed interval. From (i), ||D R_K chi_K f|| <= C eps^{-1/2}||chi_K f||. [L,chi]psi(n) = -(D chi)(n) psi(n+1) + (D chi)(n-1) psi(n-1), which is the formula of the text. |D chi_K| <= C q eps, second difference <= C (q eps)^2. So ||T_K f|| <= C(q sqrt(eps) + q^2 eps)||chi_K f||. At most three windows meet at a site, so ||Tf||^2 <= 3 sum_K ||T_K f||^2 <= C eta ||f||^2. (L+V-E)G = 1+T is invertible, so L+V-E is onto; a self-adjoint operator that is onto has trivial kernel, so E is in the resolvent set. A bounded operator G is enough, no symmetry of G is needed.

**3.16 Step 3 (spectrum on both sides). OK.** Finitely many trial functions suffice (compactness in phi), one of them in the window K = 0 gives inf spec(L+V) < pi eps E_-. <delta_0,(L+V)delta_0> = 2 + lambda cos(2 pi y) >= 2 - lambda > 0 gives spectrum above 0. Both hold for every (x,y) and every real alpha.

**3.17 Corollary 2. OK.** 0 < |alpha - p_n/q_n| < 1/(a_{n+1} q_n^2). If a_{n+1} >= 1/eta_0 the theorem applies and lambda_n <= (9 pi/2) eta_0 q_n^{-3/2} -> 0. lambda_n > 0 because alpha is irrational. Almost every alpha has unbounded partial quotients (Borel-Bernstein), and almost every alpha satisfies (15.0) with some c > 0; so almost every Diophantine alpha is covered. The normalisations alpha n(n-1) and alpha n^2 change alpha to 2 alpha and shift x; alpha -> 2 alpha preserves null sets and "unbounded partial quotients". An explicit example is alpha = e (partial quotients 2, 4, 6, ...).

**3.18 Remarks in Section 1. OK.** The gap is stable, and the second gap near +2 follows from cos(2 pi(y+1/2)) = -cos(2 pi y) and psi -> (-1)^n psi.

## 4. Computations

### 4.1 The author's programs, run again

I ran both programs again on this machine, unchanged, from 12:30 to 12:51 UTC (Python 3.12.3, python-flint 0.9.0, FLINT 3.6.0).

* `proof/verify_lemma1.py`: 954 seconds, exit code 0. The output agrees with the stored file `proof/verify_lemma1_out.txt` in every line except the times. The last line is "VERIFIED: [0.0, 6.285958] covered by 1191 intervals (1883 tries), smallest half-length 0.000219". Output: `audit/rerun_verify_lemma1_out.txt`.
* `proof/check_lattice.py`: 96 seconds, exit code 0. The output agrees with the stored file in all digits. Output: `audit/rerun_check_lattice_out.txt`.

I also read `verify_lemma1.py` line by line. It does what Section 3 of the text says. In particular it stops if sg >= k, it checks W r^2 <= K(K+1) in each step, it uses every sign only if the ball does not contain 0, and it goes on only if the new interval of phases touches the old one.

### 4.2 My own proof of Lemma 1 (`audit/lemma1_bracket.c`)

The method has nothing in common with the author's (no Taylor series, no ball arithmetic, no solution that decays at infinity).

* On a cell of length H with midpoint m let W' = v - mean(v), W = 0 at both ends, |W| <= w. Then |int (v - mean)|f|^2| = |int W (|f|^2)'| <= del int|f'|^2 + (w^2/del) int|f|^2. So h_phi lies between (1-del)(-d^2/ds^2) + step function - X and (1+del)(-d^2/ds^2) + step function + X, with explicit X.
* Upper operator: Dirichlet conditions at +-S (this raises eigenvalues). Lower operator: Neumann conditions at +-S (this lowers them); the two outer parts are at least -4 sg^2 = -0.051 at S = 20, above the energies used, so they do not count.
* The eigenvalues of the two step-function operators below an energy are counted with the Pruefer angle. The map of the angle through a cell is monotone, so upper and lower bounds are propagated with directed rounding. sin and cos are computed in 128 bits and compared with libquadmath (800000 arguments, largest difference 1.2e-31; 1e-20 is added in the program).
* All phases: |v_phi - v_phi'| <= mu |phi-phi'|, 12868 intervals of phases.

Result: `CERTIFIED for every real phi: exactly two eigenvalues below Em, no spectrum in [Em,Ep]` for Em = -0.077, Ep = -0.073, in 15 seconds. A longer run (51472 phase intervals, 132 seconds) proves the stronger statement that **[-0.0790, -0.0716] is a common gap**, with exactly two eigenvalues below it. Tests that must fail do fail: with Em = -0.0797 near phi = 3.597 the program finds only one eigenvalue for sure, with Ep = -0.0709 near phi = 3.985 it finds up to three. This fits the true extrema -0.07969 and -0.07098.

A third, floating point method (finite elements of high order, `audit/float_eigs.py`, `audit/float_scan.py`) gives max E_2 = -0.07969 near phi = 3.597 and min E_3 = -0.07098 near phi = 3.985. The author's values are -0.0796884 and -0.0709827.

### 4.3 The full operator (`audit/lattice_ids.c`)

I counted eigenvalues of H on boxes of 10^8 to 10^9 sites (Sturm sequence, phases exact mod 1, alpha with denominator about 2^63). The number of states below E = -2 + pi eps e, divided by q eps N:

| p/q | eta | e = -0.082 | e from -0.081 to -0.073 | e = -0.072 |
| --- | --- | --- | --- | --- |
| 0/1 | 0.000618 | 1.9737 | 1.99999 (constant) | 2.0195 |
| 1/2 | 0.000618 | 1.9755 | 2.00002 (constant) | 2.0186 |
| 1/3 | 0.000618 | 1.9741 | 1.99999 (constant) | 2.0189 |
| 2/5 | 0.000618 | 1.9743 | 1.99997 (constant) | 2.0187 |
| 3/8 | 0.000618 | 1.9737 | 2.00002 (constant) | 2.0192 |
| 4/9 | 0.000618 | 1.9767 | 1.99999 (constant) | 2.0191 |
| 34/55 | 0.000618 | 1.9728 | 1.99994 (constant) | 2.0215 |
| 1/64 | 0.000618 | 1.9746 | 1.99989 (constant) | 2.0211 |
| 49/100 (alpha < p/q) | 0.000618 | 1.9745 | 2.00021 (constant) | 2.0201 |
| 37/101 | 0.000618 | 1.9764 | 1.99995 (constant) | 2.0186 |

"Constant" means that the count (12 000 to 250 000 states, depending on q) does not change by one single state between these energies. So the gap is there, at the same place for all q, and the integrated density of states in it is 2|q alpha - p|, as the author says in Section 6, item 5. This is an allowed gap label (Z + alpha Z for the skew-shift, Damanik-Fillman arXiv:2203.03696).

**Large q** (`audit/run_bigq.sh`, `audit/lattice_bigq_out.txt`). This is the hardest test for the uniformity in q. The same method, eta = 0.000618034, boxes of 3 * 10^9 to 6 * 10^9 sites:

| p/q | sites | e = -0.082 | e from -0.081 to -0.073 | e = -0.072 | predicted 2 q eps N |
| --- | --- | --- | --- | --- | --- |
| 233/377 (alpha < p/q) | 3e9 | 9715 | 9836 (constant) | 9929 | 9836.1 |
| 333/1000 | 6e9 | 7330 | 7418 (constant) | 7490 | 7416.4 |
| 382/1009 | 6e9 | 7268 | 7351 (constant) | 7433 | 7350.3 |

The ends of the box can add or remove up to two states. So the prediction is met for every q.

**Where the gap closes** (`audit/lattice_extra_out.txt`, part A; mu = 9/2, q = 1, boxes of 10^8 sites). For alpha = 0.00618034 = 1/161.8 the count is 1236067 for all e from -0.096 to -0.093 (predicted 1236068), so there is a gap. For alpha = 0.00706 there is at most a tiny gap near e = -0.098, for 0.00803 I see none, for 0.01001 the count grows everywhere. Near p/q = 1/3 with eta = 0.00748 (practically alpha = 134/401) there is no gap. This agrees with the author's line for 134/401.

**A fixed coupling** (`audit/lattice_extra_out.txt`, part B; lambda = 0.001). This is an illustration of Section 5.1 and of Corollary 2(b) of the paper: one lambda, and frequencies near 0/1, 1/2, 1/3, 2/5, 3/7, 5/8 at the distance eps = lambda/(pi mu sqrt(q)), with mu = 4.2 and mu = 4.8. In all twelve cases there is a gap at the place predicted by the limit operators, with the predicted count. Example, mu = 4.2, p/q = 3/7: 240620 states for all e from -0.059 to -0.051, predicted 240619.7. Example, mu = 4.8, p/q = 2/5: 177940 for e from -0.111 to -0.106, predicted 177940.6.

**Band edges for periodic frequencies** (`audit/lattice_bands.c`, transfer matrices, 1600 values of y; outputs `audit/lattice_bands_out.txt`, `audit/lattice_bands2_out.txt`). This is a second check of the author's lattice table (Table 1 of the paper). t2 is the top of the second band and b3 the bottom of the third band, over all y, in the unit pi eps.

| alpha | t2 | b3 | | alpha | t2 | b3 |
| --- | --- | --- | --- | --- | --- | --- |
| 1/400 | -0.08641 | -0.07818 | | 1/6400 | -0.08010 | -0.07140 |
| 401/801 | -0.08644 | -0.07819 | | 1/1300 | -0.08174 | -0.07304 |
| 401/1202 | -0.08645 | -0.07824 | | 4801/11202 (3/7) | -0.0814 | -0.0727 |
| 801/2002 | -0.08645 | -0.07819 | | 8002/12803 (5/8) | -0.0814 | -0.0727 |
| 1/1600 | -0.08135 | -0.07265 | | 1601/20814 (1/13) | -0.0814 | -0.0727 |
| 1601/3201 | -0.08136 | -0.07266 | | 1/180 | -0.09192 | -0.09101 |
| 1601/4802 | -0.08137 | -0.07267 | | 1/160 | -0.09242 | -0.09450 (no gap) |
| 3201/8002 | -0.08136 | -0.07266 | | 134/401 | -0.09333 | -0.10359 (no gap) |

All values agree with the author's within 0.0005; the largest difference is at 134/401, where there is no gap. The interval [-0.077,-0.073] of Theorem 1 is free for alpha = 1/N only if N is at least about 1330: b3 = -0.07304 for N = 1300, -0.07301 for N = 1320, -0.07297 for N = 1350. A gap at this place exists for all tested N >= 183 and for N = 176, 177, 180, 181, and for no other tested N from 140 to 182. For alpha = 1/(a + r/s) with r/s not an integer the gap was open for all tested 1/eta >= 135. So for larger eta the answer depends on more than eta, and alpha = 1/N is the worst case that I saw.

### 4.4 Constants in Lemmas 2 and 3 (`audit/lemma23_constants.py`)

I computed the best constant in (4.3) as the norm of a matrix, for q = 2, 3, 4, 5, 8, 13, 21, 32, 45, 64, several p, random x and K, and eta = 0.05, 0.01, 0.002. The norm divided by sqrt(eta) lies between 3.2 and 4.6 in all cases, with no growth in q. For Lemma 3, R times the norm is at most 1.7 for q >= 3 and R = 2, 4, 8 (at most 3.4 for q = 1 and 2). So the uniformity in q, the most delicate claim of Section 4, is also confirmed by numbers.

## 5. The result is stronger than the text says

These remarks are not needed for the verdict. 5.1 is needed for a correct description of the result.

### 5.1 Every fixed small coupling (from Theorem 1 as stated)

*For every lambda in (0, 4.498 pi eta_0] there is an open interval of frequencies alpha for which the spectrum has a gap, for every (x,y).*

Proof. ||H_{alpha,lambda,x,y} - H_{alpha,lambda',x,y}|| <= |lambda - lambda'|. Let 0 < alpha <= eta_0 and lambda' = (9 pi/2) alpha. If |lambda - lambda'| < (2 pi/1000) alpha, then the point -2 - (75 pi/1000) alpha is not in the spectrum for lambda, and there is spectrum on both sides of it. The condition is lambda/(4.502 pi) < alpha < lambda/(4.498 pi). QED

So "for this one small lambda and almost every alpha the spectrum is an interval" is false for each small lambda.

### 5.2 Positive measure and positive density (same proof, one more remark)

*Theorem 1'.* Theorem 1 holds for all lambda = pi mu sqrt(q) eps with |mu - 9/2| <= 1/1000, with the interval -2 + pi eps [-0.076, -0.074] and one common eta_0.
Reason: |v_{mu,phi} - v_{9/2,phi}| <= 1/1000, so by Lemma 1 each h_{mu,phi} has exactly two eigenvalues below -0.076 and no spectrum in [-0.076,-0.074]. Sections 4 and 5 use mu only through an upper bound; in Step 1 pass to a subsequence with mu -> mu_*, in Step 3 use compactness in (mu,phi).

*(A) There are lambda_1 > 0 and c_0 > 0 such that for every lambda in (0,lambda_1] the set of the alpha in [0,1] with a gap has measure at least c_0.*
Proof. Let X = 4.499 pi eta_0/lambda. For a reduced p/q with q^{3/2} <= X all alpha with |alpha - p/q| = lambda/(pi mu sqrt(q)), |mu - 9/2| <= 1/1000, satisfy eps <= eta_0/q^2. These are two intervals of length c lambda/sqrt(q). For different fractions they are disjoint: eps <= eta_0/(X sqrt(q)), so q q'(eps + eps') <= (eta_0/X)(sqrt(q) q' + q sqrt(q')) <= 2 eta_0 < 1 <= q q'|p/q - p'/q'|. The total measure is c lambda sum_{q <= X^{2/3}} phi(q) q^{-1/2} >= c' lambda X = c''. QED

*(B) For almost every alpha the set of the lambda > 0 with a gap has positive lower logarithmic density at lambda = 0.*
Proof. Let A be an integer, A >= 16 and A >= 1/eta_0. For almost every alpha the n with a_{n+1} >= A have the frequency log_2(1+1/A) > 0 (ergodicity of the Gauss map), and log q_n ~ (pi^2/(12 log 2)) n (Levy). Each such n gives the interval of couplings pi sqrt(q_n) eps_n [4.499, 4.501], of fixed logarithmic length, at height at least of order q_{n+1}^{-2}. For m > n, sqrt(q_m) eps_m < q_m^{-3/2} <= q_{n+1}^{-3/2} and sqrt(q_n) eps_n > 1/(2 sqrt(q_n) q_{n+1}). So the ratio is at most 2 A^{-1/2} <= 1/2, and the intervals are disjoint. QED

These two proofs are my addition. The coordinator has checked them line by line (message of 12:54 UTC). The author found the same two statements independently of this report; his proofs are in NOTE.md, part B, and in Section 6 of the paper, with explicit constants. I audited them in Sections 10 and 11.

### 5.3 How large is the exceptional set? (floating point only)

`audit/float_mu_window.py`: the operators h_{mu,phi} have a common gap above the second eigenvalue for all mu from 3.8 (or lower) to 5.0; it closes between 5.0 and 5.2. In the full operator the gap needs eta below about 1/180 for alpha = 1/N, and below about 0.005 to 0.007 in the other tests (Section 4.3). With these numbers (A) gives about one in a thousand frequencies for each small coupling, and (B) about the same share of the couplings. So "special couplings" is not a good description, but "most couplings" would be wrong too.

## 6. Literature check

### 6.1 Quotations

I read all places quoted in Section 7 of the claim. The quotations in items 0, 1, 2 and 4 are right word for word, and the descriptions in items 6 and 7 are right. Item 3 is right as a quotation, but the author is wrong (fix 3 below). The proof itself cites only textbook facts (Weyl-Titchmarsh solutions, Sturm comparison, min-max, Riccati comparison, Parseval, Borel-Bernstein); their hypotheses are met.

### 6.2 Is the result new?

Searches on 22 December 2026: arXiv (API list of all papers with "skew-shift" and "operator", "spectrum", "gap" or "Schrodinger"), zbMATH (26 papers for "skew-shift Schroedinger"), the lists of citing papers in OpenAlex (of Bourgain's book, filtered by "skew-shift", "gaps", "small coupling", "pseudorandom"; of Bourgain 2002 I and II; of Krueger 2009, 2010, 2011, 2012; Bourgain-Chang 2014; Tao 2019; Kielstra-Lemm 2020; Avila-Bochi-Damanik 2009; Boshernitzan-Damanik 2008; Griniasty-Fishman 1988), web search with the words skew-shift, quadratic phase, chirp, pseudorandom potential, cos(alpha n^2), kicked rotor, magnetic field with a gradient, Harper equation, MathOverflow. **I found no earlier proof and no earlier announcement of a gap for the skew-shift cosine model at an irrational frequency.**

Near earlier work:
* J. Bourgain, *On the spectrum of lattice Schroedinger operators with deterministic potential II*, J. Anal. Math. 88 (2002), 221-254. For two-frequency operators with potential lambda(cos(x_1 + n omega_1) + cos(x_2 + n omega_2)) and small lambda he proves gaps. zbMATH review: "The existence of spectral gaps is proved for H_omega(0) when lambda = tau > 0 and small." Goldstein-Schlag-Voda (arXiv:1610.00380): "Bourgain [Bou02] proved existence of gaps for small potential and atypical frequencies." Krueger (arXiv:1009.0913): "these models also exhibit gaps for arbitrary h > 0 but extreme frequencies". A. Takase, Ann. Henri Poincare 22 (2021), 3747-3761, arXiv:2012.11827, Section 1, item (e), is more precise: "This complements a result by J. Bourgain [8] establishing that for fixed small coupling the 1D operator with potential V_{lambda,1,alpha} has gaps in its spectrum for some (positive measure) Diophantine frequencies." So the idea that a small coupling and suitable frequencies open gaps, and even the form "fixed small lambda, a set of frequencies of positive measure", are due to Bourgain for two-frequency shifts. For the skew-shift I did not find it. Of the paper itself I read only the first two pages (free preview of the publisher). They name gaps as one of the topics, and the models on them are shifts with two frequencies.
* **J. Bourgain, "On the spectrum of lattice Schroedinger operators with deterministic potential", J. Anal. Math. 87 (2002), 37-75 (Part I).** I found this after my report of 13:40 UTC. Version 3 of the paper does not cite it (fix P13, Section 11.8). I read the first two pages (free preview of the publisher).
  * Theorem 2 (p. 38) treats this very operator with x = y = 0: for every lambda > 0 there is a set of frequencies omega of positive measure for which the operator has some point spectrum, whose closure has positive measure. On the same page: "it is conjectured that (0.4) has pure point spectrum for all lambda > 0", and (0.4) is the skew-shift operator. So there is an earlier theorem on this operator at small coupling. It is about the type of the spectrum, not about gaps.
  * Page 37, after some sentences on the Cantor structure of the spectrum of the almost Mathieu operator: "This question is not our primary concern in the paper, but some of the results below (assuming omega small) do imply the presence of gaps in the spectrum (see Section 6)."
  * I could not read Section 6. The risk is real: Part II (p. 221) says that the proof of Theorem 2 for the skew-shift also works with small frequencies. So the remark on page 37 could in principle include the skew-shift. Six facts speak against this.
    1. The context. "This question" is the Cantor structure of the almost Mathieu spectrum.
    2. Two later papers describe the result. Takase, Theorem 1.3 ("J. Bourgain [7]", which is Part I): separable operators on Z^d built from almost Mathieu operators have gaps for frequencies in sets of positive measure, inside [0, eps] for any eps > 0. B. Helffer, Q. Liu, Y. Qu, Q. Zhou, Forum Math. Sigma 14 (2026), e90, arXiv:2506.03577, Remark 1.2(3): "Bourgain [14] proved the existence of a positive measure set [...] such that for any lambda =/= 0, the operator M_{lambda cos, alpha} possesses spectral gaps", where M is the multidimensional almost Mathieu operator. Neither paper speaks of the skew-shift in this context.
    3. H. Krueger, J. Funct. Anal. 262 (2012), 773-810, Section 1, works on the skew-shift, compares his method with Part I and Part II, quotes only Part II for gaps, and only for two frequencies. For the skew-shift he writes: "It is expected that for all h > 0 the spectrum of the operator H_h is an interval" (arXiv:1009.0913). R. Han, M. Lemm and W. Schlag (arXiv:1803.02034) describe Theorem 2 of Part I in their introduction and name no gaps.
    4. The review of Part I in zbMATH (Zbl 1022.47024) names no gaps at all.
    5. Bourgain's later book (2005), whose Chapter 15 has Part I in its list of references, still says that the expected behavior is that there are no gaps. His surveys of 2004 (Discrete Contin. Dyn. Syst. 10, 75-88, Theorem 5.4; Uspekhi Mat. Nauk 59:2, 37-52, Section 2) repeat Theorem 2 and say nothing on gaps for the skew-shift.
    6. "omega small and lambda fixed" means mu large in the notation of the claim. There my scan finds no common gap next to the first four eigenvalues, for mu from 5.2 to 16 (`audit/float_other_gaps_out.txt`).
  * This is strong evidence, but not a proof. It is the main remaining risk for the novelty. It is no risk for the correctness.
* H. Krueger, Comm. Math. Phys. 290 (2009), 935-939, arXiv:0809.3434: for V(n) = f(alpha n^rho + theta), f continuous, rho > 0 not an integer, the spectrum is [min f - 2, max f + 2]. He asks: "It is an interesting question if Theorem 1.1 holds for rho >= 2 an integer. In the particular case of f(x) = 2 lambda cos(2 pi x), rho = 2, this would follow from Bourgain's conjecture." He then names the generic Cantor spectrum of Avila, Bochi and Damanik as "negative evidence" and says: "it is not clear what to expect in this case." The potential lambda cos(2 pi (a n^2 + theta)) is the potential of this claim with alpha = 2a and x = a. So the theorem answers this question of Krueger too: no, for almost every a and some small lambda. (His operators act on the half line. The essential spectrum is the same.)
* H. Krueger, DCDS Suppl. 2011, 874-880: described correctly in the claim (item 7).
* H. Krueger, Math. Model. Nat. Phenom. 5 (2010): no gaps of leading order at large coupling, also for the skew-shift.
* M. Griniasty, S. Fishman, Phys. Rev. Lett. 60 (1988), 1334: physics paper on V_n = lambda cos(pi alpha n^nu), weak coupling, "generic values of alpha", localization length. The word "gap" does not occur in the (machine-read) text.

Sources for the conjecture that the claim does not list: Bourgain's book itself; H. Krueger, Comm. Math. Phys. 290 (2009), 935-939, arXiv:0809.3434 (refereed), Section 1: "Bourgain conjectured in [4], that if one considers the potential V(n) = lambda cos(n(n-1)/2 alpha + nx + y) with lambda > 0, alpha not in Q, the spectrum [...] is an interval", where [4] is the book (exact text in Section 11.6, fix P11); D. Damanik, N. Strungaru, arXiv:2608.28917 (28 August 2026), Introduction, for exactly the operator of the claim, with lambda in R \ {0}: "the conjectures for this model described in [Bourgain's book, Section XV] also include the positivity of the Lyapunov exponent and the absence of gaps in the spectrum of H"; D. Damanik, J. Fillman, arXiv:2204.03543 ("the (almost sure) spectrum of [the skew-shift model] is conjectured to be an interval", alpha irrational); P. Kielstra, M. Lemm, arXiv:1904.08871 ("another standing conjecture that the skew-shift Schroedinger operator H [...] has no gaps in the spectrum"); R. Han, M. Lemm, W. Schlag, arXiv:1807.00233; S. Klein, arXiv:1204.3086.

The 2026 papers that I found (Wang-Peng-Piao arXiv:2606.23316, large coupling; C. Wang, Commun. Math. Res. 2026, doi 10.4208/cmr.2026-0041; Shi-Yuan arXiv:2611.18320; Han-Schlag-Yang arXiv:2611.31904, one-frequency shift) do not treat gaps of skew-shift operators.

## 7. Required fixes for CONSTRUCTOR.md (exact old and new text)

State at 13:30 UTC: CONSTRUCTOR.md is frozen. The author has made all fixes of this section in NOTE.md, part C, and in the paper. The fixes for the paper itself are in Section 11.6.

**Fix 1 (Section 1, last sentence of "What this says about P192").**
Old: "The theorem says nothing about a fixed coupling, about large coupling, or about frequencies with small partial quotients such as the golden mean."
New: "By Corollary 2(d) the expected statement also fails for every fixed small coupling: there is then an open set of frequencies with a gap. The theorem says nothing about large coupling, about a given pair (alpha, lambda) outside the sets described here, or about frequencies all of whose partial quotients are small, such as the golden mean. It does not say that gaps occur for most small couplings."

**Fix 2 (Section 1, add to Corollary 2, and its proof in Section 5).**
New: "(d) For every lambda with 0 < lambda <= 4.498 pi eta_0 and every alpha with lambda/(4.502 pi) < alpha < lambda/(4.498 pi) the spectrum of H_{alpha,lambda,x,y} has a gap, for every (x,y)."
New, in the proof: "(d) ||H_{alpha,lambda,x,y} - H_{alpha,lambda',x,y}|| <= |lambda - lambda'|. With lambda' = (9 pi/2) alpha we have |lambda - lambda'| < (2 pi/1000) alpha. So by Theorem 1 with p/q = 0/1 the point -2 - (75 pi/1000) alpha is not in the spectrum of H_{alpha,lambda,x,y}, and there is spectrum on both sides of it."
(Optional: Theorem 1' and (A), (B) of Section 5.2 of this audit, after a check by a second reader.)

**Fix 3 (Section 7, item 3, wrong author).**
Old: "3. J. Bourgain, M.-C. Chang, *Spectral aspects of the skew-shift operator: a numerical perspective*, arXiv:1309.0560, Section 2:" and "(The journal version was not checked.)"
New: "3. E. Bourgain-Chang, *Spectral aspects of the skew-shift operator: a numerical perspective*, Commun. Comput. Phys. 15 (2014), 712-732, arXiv:1309.0560, Section 2:" and "(Refereed. Quoted from the arXiv version.)"
Checked in the TeX source, on arXiv and at Crossref. The same name should be looked at in the sheets of P192 and P185.

**Fix 4 (Section 7, item 5, the primary source).**
Old: "5. Bourgain's book (Ann. of Math. Studies 158, 2005, Chapter 15) is the original source. I did not have access to it and quote it only through 1 to 4."
New: "5. J. Bourgain, *Green's function estimates for lattice Schroedinger operators and applications*, Ann. of Math. Studies 158, 2005, end of Chapter 15, Remark 3 (p. 114), is the original source. For the operator (15.53), lambda cos(x_1 + n x_2 + (n(n-1)/2) omega) delta_nn' + Delta, "(we assume omega diophantine and make statements x a.e.)", it says: "the "conjectured" behavior for (15.53) is as follows (i) If lambda =/= 0, then L(E) > 0 for all energies (ii) For all lambda =/= 0, [the operator] has p.p. spectrum with Anderson localization (iii) There are no gaps in the spectrum. Based on the weakly mixing properties of the skew shift, the expected behavior is thus that of the random case." (Read in a machine-made text of the book; to be compared with the printed page.) Item (iii) is the statement that Theorem 1 refutes for almost every omega."

**Fix 5 (Section 7, last paragraph).**
Old: "The most recent paper found on the question, arXiv:2408.12724 (Lett. Math. Phys. 2025), proves the absence of gaps for a related CMV model and calls the absence of gaps for skew-shift models a conjecture."
New: "The most recent paper found that states the conjecture is D. Damanik, N. Strungaru, arXiv:2608.28917 (28 August 2026). F. Yang, arXiv:2408.12724 (Lett. Math. Phys. 2025), proves the absence of gaps for a related CMV model and calls the absence of gaps for skew-shift models a conjecture. The closest earlier idea is due to Bourgain: in J. Anal. Math. 88 (2002), 221-254, he proves gaps for two-frequency operators at small coupling and atypical frequencies (quoted from the zbMATH review and from arXiv:1610.00380 (Vietnam J. Math. 52 (2024), 915-966) and arXiv:1009.0913; the paper was not read)."

**Fix 6 (Section 8, first item).**
Old: "The gaps occur at special small couplings."
New: "For almost every frequency they occur in infinitely many open intervals of small couplings; for every small coupling they occur for an open set of frequencies."

**Fix 7 (Section 8, second item).**
Old: "* **Not settled:** whether the spectrum is an interval for a fixed coupling, for all large couplings, or for frequencies with small partial quotients (golden mean); for how many lambda gaps occur;"
New: "* **Not settled:** whether the spectrum is an interval for a given pair (alpha, lambda) outside the sets described here, for all large couplings, or for frequencies with small partial quotients (golden mean); whether for a typical frequency most small couplings give an interval;"

**Small corrections (recommended).**
* Lemma 3, after "then R sqrt(eps)/2 <= |om_0(n)|": add "(for sqrt(eps) <= R/24, which holds for eta <= 1/600)".
* Section 8, last item. Old: "It should be repeated with independent code." New: "It was repeated by the audit with independent code and another method (`audit/lemma1_bracket.c`)."
* Section 3.1: cite I. Sasaki, Integral Equations Operator Theory 58 (2007), for the essential spectrum with potentials such as cos(x^2).
* Section 6, item 1: the output file also contains alpha = 134/401 (eta = 0.0075) with no gap. Say so.
* Section 6, item 3. Old: "So numerically a common gap at this place needs eta below about 1/200, and the exact interval of Theorem 1 needs eta below about 1/1400." New: "So numerically, for alpha = 1/N, a common gap at this place needs eta below about 1/180, and the exact interval of Theorem 1 needs eta below about 1/1330." (From `audit/lattice_bands2_out.txt`.)

**The sheet (not part of the claim).** Replace the "verbatim quotation" from Krueger 2010 by Bourgain's own words (fix 4); see the trap in Section 2.2. Correct "Bourgain-Chang" to "E. Bourgain-Chang".

## 8. Label, public sentence, sentences not accepted

### 8.1 Which label may the project use?

**No green disk.** The README gives the green disk to "a full solution or disproof that passed a hostile audit and a blind reconstruction". There is one audit. There is no reconstruction, and none is planned (message of the coordinator, 12:54 UTC). So P192 belongs to the list `partial`.

**The words for it.** "Negative answer to the question as it is stated; passed one hostile audit with independent computations; not reconstructed independently; refined questions open." As far as the content is concerned, the theorem is a full negative answer to the question, for these reasons.
* Bourgain's sentence is a statement for all Diophantine omega and all lambda =/= 0. The theorem disproves it, not at one odd point, but for almost every omega, on open sets of parameters, and on a set of couplings of positive logarithmic density near lambda = 0.
* It is not a change of the question. The operator, the class of frequencies, the set of phases and the quantifier over lambda are those of the book.

So the half disk without this explanation would say too little, and the green disk would claim a check that was not made.

The sheet must list the refined questions as open: "Is the spectrum an interval for large lambda? For the golden mean? For most couplings?"

### 8.2 Accepted public sentence

"An AI-generated, computer-assisted proof shows that a statement listed as 'conjectured' in Bourgain's 2005 book is false as stated: the spectrum of the skew-shift Schroedinger operator with potential lambda cos is not an interval for every coupling lambda, since for Lebesgue almost every frequency there are arbitrarily small couplings for which it has a gap; for large coupling, and for given frequencies such as the golden mean, the question stays open. The proof was checked in one audit by another AI agent with its own code; it was not reconstructed independently, and no human expert has checked it."

One may add: "For every sufficiently small fixed coupling there is an open set of frequencies, of measure bounded from below, with a gap." If this is added, it is good to add also: "Bourgain proved a result of this kind for quasi-periodic operators with two frequencies in 2002."

**One sentence for the section Provenance of the paper:**

"The proof passed one audit by a second AI agent, which derived every step again, proved Proposition 3 a second time with its own program and a different method, and tested the gap numerically in the full operator H; the proof was not reconstructed independently."

### 8.3 Sentences that must not be used

* "Bourgain's conjecture is false" without "as stated" and without the quantifier over the couplings. (He lists three items; two of them are not touched. He writes "conjectured" in quotation marks and "expected behavior". Refereed papers write "Bourgain conjectured" for exactly this statement: Krueger, Comm. Math. Phys. 290 (2009), and K. Tao. So "the statement that Bourgain expected, and that is quoted as his conjecture, is false as stated" is correct.)
* "The spectrum of the skew-shift operator is not an interval" (no quantifiers).
* "The spectrum has gaps for every small coupling" or "for almost every coupling".
* "The spectrum is a Cantor set" or "has infinitely many gaps". (One gap near each end is proved.)
* "The spectrum has a gap for the golden mean", "for large coupling", "for typical parameters".
* "The skew-shift does not behave like a random potential", "localization fails", "the Lyapunov exponent vanishes".
* "Earlier numerical work was wrong". (It treated other frequencies.)
* "Proved without a computer", "with an explicit constant", "checked by experts", "published".
* "Independently reconstructed", "independently verified" or "verified (passed hostile audit and blind reconstruction)". There was one audit and no reconstruction. Only Proposition 3 of the paper (Lemma 1) has two independent proofs.
* "The first gaps at a fixed small coupling for a set of frequencies of positive measure", without the words "for the skew-shift". (Bourgain 2002 has a result of this kind for two-frequency shifts, Section 6.2.)
* "The first theorem on the skew-shift operator at small coupling". (Bourgain, J. Anal. Math. 87 (2002), Theorem 2, is earlier; Section 6.2.) "The first proof of a gap for this operator" is allowed only with the words "as far as we know".
* "First example of a gap for operators over the skew-shift". (Gaps for other sampling functions are known: Avila-Bochi-Damanik; Krueger, arXiv:1009.0913, Section 2.1.)

## 9. What I did not check

* The printed page of Bourgain's book. I read a machine-made text and four independent descriptions (Boshernitzan-Damanik, K. Tao, Klein, Krueger 2009).
* The papers Bourgain, J. Anal. Math. 87 and 88 (2002), except for their first two pages. A person with access should read Section 6 of Part I (gaps for small frequencies) and look whether Part I or Part II says anything on gaps for the skew-shift. See Section 6.2.
* The inside of python-flint/Arb, of the C compiler and of the processor. The two proofs of Lemma 1 use different libraries (Arb; plain IEEE double arithmetic with directed rounding and my own sine and cosine), so a common fault is unlikely.
* An explicit value of eta_0. The proof gives none.
* The exploration programs of the author. They are not used in the proof.
* Physics literature behind paywalls (I read abstracts only). One paper that I could not see at all: Brenner and Fishman, Nonlinearity 5 (1992), 211-235. Bourgain (Discrete Contin. Dyn. Syst. 10 (2004), p. 80) quotes it for evidence of localization at all couplings, not for gaps.
* Author and auditor are both AI agents on the same platform. The programs, the methods and the derivations are different, but common blind spots are possible. A human reader should look first at Lemma 9 (summation by parts, uniform in q), at Lemma 11 (compactness) and at the page of the book.

## 10. NOTE.md (parts A, B, C)

Audited: version of 13:00 UTC, sha256 `464783df...`, copy `audit/NOTE_as_audited.md`. A first version of 12:33 UTC had the check sum `8f1da9c5...`.

**A (sources and credit). OK.** A1 to A5 agree with what I found on my own (Section 6). The bound 5.708 * 10^-4 is (5.5) of arXiv:1309.0560.

**B1 (all mu near 9/2). OK.** ||h_{mu,phi} - h_{mu',phi'}|| <= |mu - mu'| + min(mu,mu')|phi - phi'| is right: write mu cos a - mu' cos b as (mu - mu') cos a + mu' (cos a - cos b), or with the other splitting. The min-max values e_2 and e_3 are then continuous in (mu,phi) and periodic in phi. With rho <= 1/100 and kappa = rho, a change of mu by at most rho moves e_2 and e_3 by at most rho. So two eigenvalues stay below E_- - rho, and nothing enters [E_- - rho, E_+ + rho]. In the compactness argument one more parameter, mu, lies in a compact set and may be passed to the limit. Lemmas 2 and 3 use mu only through mu <= 5. The trial functions for Step 3 need compactness in (mu,phi) in place of phi; the paper says this.

**B2(a) (logarithmic density). OK.**
* For consecutive denominators 1/(2 q_n q_{n+1}) < eps_n < 1/(q_n q_{n+1}). If a_{n+1} >= 1/eta_0, then eps_n < 1/(a_{n+1} q_n^2) <= eta_0/q_n^2.
* J_n lies between 2 pi/(sqrt(q_n) q_{n+1}) and 5 pi/(sqrt(q_n) q_{n+1}), since 4 <= mu <= 5.
* For n < m, both in the index set: q_m >= q_{n+1} and q_{m+1} >= q_m/eta_0 >= 16 q_{n+1}. So J_m is below (5 pi/16) q_{n+1}^{-3/2} = 0.982 q_{n+1}^{-3/2}, and J_n is above 2 pi q_{n+1}^{-3/2}. They are disjoint.
* The logarithmic length is log((9/2+kappa)/(9/2-kappa)) >= 4 kappa/9.
* J_n is in (t,1) if q_{n+1} <= t^{-2/3}, because 2 pi q_{n+1}^{-3/2} >= 2 pi t.
* Birkhoff's theorem gives the density delta = log_2(1 + 1/ceil(1/eta_0)) of the index set, and log q_n <= sum log(1 + a_i) gives limsup (1/n) log q_n <= gamma. The function log(1 + a_1) is integrable for the Gauss measure. So the number of good n is at least (2 delta/(3 gamma) - o(1)) log(1/t), and c_1 = (4 kappa/9)(2 delta/(3 gamma)) = 8 kappa delta/(27 gamma).

My own version in Section 5.2 (B) used Levy's constant in place of gamma. Both are right; the author's is simpler, because an upper bound for q_n is enough.

**B2(b) (fixed coupling). OK.** With Q = (4 pi eta_0/lambda)^{2/3}, q <= Q and mu >= 4: q^2 eps = lambda q^{3/2}/(pi mu) <= eta_0. The length of one interval is (lambda/(pi sqrt q)) * 2 kappa/(81/4 - kappa^2) >= (lambda/(pi sqrt Q)) * 8 kappa/81. From q > Q/2 one gets eps <= eta_0/q^2 < 4 eta_0/Q^2 <= 1/(4 Q^2). Two different fractions have distance at least 1/Q^2, so the balls are disjoint. The number of fractions with Q/2 < q <= Q is (9/(4 pi^2) + o(1)) Q^2 = 0.228 Q^2. So the measure is at least (Q^2/5) * 2 * (lambda/(pi sqrt Q)) * (8 kappa/81) = (16 kappa/(405 pi)) lambda Q^{3/2} = 64 kappa eta_0/405. This is c_0. The balls lie in (0,1), because 1/Q > 1/(4 Q^2).

**B2(c). OK.** A union of punctured intervals around all rational numbers is open and dense. The case p/q = 0/1 gives 0 < |alpha| <= eta_0.

**B3 (label). OK.**
* (i) At most two eigenvalues of A_K below pi eps (E_+ + rho): three orthonormal eigenvectors have limits that are orthonormal, because u -> u_0 is strong in L^2 and <u,u'> = <psi,psi'> - <D psi, D psi'>/6 (polarization of an exact identity), and |<D psi, D psi'>| <= C eps. They are eigenfunctions of the same h_{mu,phi} with eigenvalues <= E_+ + rho. This contradicts B1.
* (ii) Localization with sum chi_K^2 = 1 costs at most C (q eps)^2 = C eta eps, which is small against rho pi eps. Two linear conditions for each K are enough for <Phi,(L+V)Phi> > pi eps E_+ ||Phi||^2.
* (iii) The trial functions around c_K live on |n - c_K| <= C eps^{-1/2} = C sqrt(eta) ell, so the supports for different K are far from each other.
* So the box {1,...,M} has 2M/ell + O(1) states below the gap, and the density is 2/ell = 2 q eps = 2|q alpha - p|. This is what my counts in Section 4.3 show.

**B4 (numerics). One correction.** Old: "the exact interval of Theorem 1 is in the gap for eta <= 1/1300". New: "for eta <= 1/1330". The author's own table has b3 = -0.07304 at eta = 1/1300, and this is below -0.073. "The gap closes between eta = 1/180 and 1/160" is right for alpha = 1/N.

**C (corrections after the first version of this audit). OK.** C1 to C8 are my fixes 1 to 7 and the small corrections. I checked the proof of C2 (it is the proof of fix 2). In C5 the paper of Goldstein, Schlag and Voda is called "(preprint)"; it is published: Vietnam J. Math. 52 (2024), no. 4, 915-966.

## 11. The paper `papers/p192-skew-shift-spectral-gaps.tex`

### 11.1 Versions

| Version | sha256 of the tex file | sha256 of the pdf file |
| --- | --- | --- |
| 12:37 UTC (15 pages), copy `audit/paper_v1237_as_audited.tex` | `e57b2203e1ad78e947d4f6a6f84db6677c449ef104e862c2bef677a14216269a` | `2f9a92abc7e3dce4f1090925c32995f75c603b327062bea1502fda3fdaf96d92` |
| 12:58 UTC (15 pages), announced in `PAPER-VERSION.txt`, copy `audit/paper_v1258_as_audited.tex` | `45ebd0a93747a5f8e619a93baf1d8179be89de1a3739559608fd05829178cc1f` | `6815ddbd32a53e77bc850c332f32f3286c526a44ac4462501618db297b6bccd2` |
| **Version 3**, 13:48 UTC (16 pages), copy `audit/paper_v1348_as_audited.tex` | `2e0c45285ec6949514ea04677da3d15727b25194ccde777dd1ee2203f514eeed` | `01c674b97b4215e36955cb30c31350707a5d5e7a67eed470f3553129512b3c4b` |

Ancillary files of the 12:58 version (`papers/ancillary/p192/`): `verify_lemma1.py` `0d44d21c...`, `verify_lemma1_out.txt` `987f4cc5...`, `lattice_table.py` `226c95a3...`, `lattice_table_out.txt` `9c0860c2...`, `README.md` `127e4478...`. `verify_lemma1.py` differs from the audited program `proof/verify_lemma1.py` only in the comment at the top.

I read the 12:58 version three times in full, and Sections 1.3 and 2 to 8 a fourth time, and derived every formula again. I read version 3 (13:48 UTC) once more in full and derived every formula again. Sections 11.2 to 11.7 were written for the 12:58 version. The state of version 3 is in Section 11.8. The numbering below is the one of the paper; it is the same in both versions.

### 11.2 Statements and proofs

| Place | What I checked | Result |
| --- | --- | --- |
| Theorem 1 | Quantifiers, constants eta_0 <= 1/16 and kappa <= 1/2, all real alpha (rational alpha included), all (x,y). Length of the interval 4 pi eps/1000, lambda about 14 sqrt(q) eps. Second gap near +2 for irrational alpha. | OK |
| Corollary 2(a) | See Section 10, B2(a). "Unbounded partial quotients" gives infinitely many partial quotients >= 1/eta_0. J_n is open and in Lambda(alpha). | OK |
| Corollary 2(b) | See Section 10, B2(b). The set contains an open set of measure >= c_0 = 64 kappa eta_0/405. | OK |
| Corollary 2(c) | Theorem 1 allows \|alpha - p/q\| = eta_0/q^2, so \|alpha\| = eta_0 is included. | OK |
| Proposition 3 (computer) | Section 11.3. Second proof: Section 4.2. | OK |
| Lemma 4 | Remainder 1/(2 s^3): (1/4) * 2 * s^{-3} by the second mean value theorem. Form compactness by the cut-off theta_R. | OK |
| Corollary 5 | Section 10, B1. E_+ + rho <= -0.063 < 0. | OK |
| Lemma 6 | M' = u(0)^{-2} int u^2 > 0; zeros and poles alternate; the first event is a zero, because u^2 is convex for e < -mu; zeros of u move to the right and enter only through s = 0. | OK |
| Lemma 7 | Riccati strip [-k-sigma, -k+sigma] is invariant backwards; both signs checked; the limit solution decays, because int w is bounded. | OK |
| Lemma 8 | The induction needs (n+1)(n+2) >= m(m+1), true for n+2 > m. The bound for g uses \|coefficients of cos(a+z)\| <= 1/n!. | OK |
| Section 3 | Quasi-period of b(n), \|beta_k\|^2 = 1/q for even and odd q and every real x, c_K, ell = 1/(q eps) = q/eta, exact identity (expansion) and formula for V_K. | OK |
| Lemma 9 | \|eps(n-c_K+1/2)\| <= (3/4 + 5 eta/4)/q <= 7/(8q); dist(omega_j, Z) >= \|j\|/(8q) at both ends; \|a_j\| <= 2q/\|j\|; difference 8 pi eps q^2/j^2; \|Q\| <= C q^{3/2} eps; block sum <= C q^2 by Parseval; the blocks that cover W_0 end at c_K + 3 ell/4 + q at most, so they lie in W; the four products are sqrt(eta), eta, eta eps, eta^{3/2} times the right norms. No constant depends on q. | OK |
| Lemma 10 | The lower bound for omega_0 needs sqrt(eps) <= 0.0428 R; the paper asks R/24 = 0.0417 R. The upper bound 7/8 needs eps <= 1/12. Both follow from eta <= 1/600. | OK |
| Lemma 11(a) | From \|V_K\| <= C eps and Lemma 9. | OK |
| Lemma 11(b) | Sign and size of the localization error (at most pi eps/R^2); no loss of mass; \|\|u\|\|^2 = 1 - \|\|D psi\|\|^2/6 exactly; kinetic term exact; Riemann sum for V_K; term with V_K' at most C_g sqrt(eta); the limit is a normalized eigenfunction. All parameters (p, q, eps, mu, x, y, K) may vary along the sequence. | OK |
| Lemma 11(c) | Section 10, B3(i). | OK |
| Section 5.2 (gluing) | \|\|R_K\|\| <= 1/(pi rho eps); formula for the commutator; at most two chi_K meet at a site and at most two (T_K f)(n) are not 0, because (4/3) ell + 2 < 2 ell for ell >= 16; \|\|T_K f\|\| <= C(sqrt(eta) + eta)\|\|chi_K f\|\|; onto and self-adjoint gives invertible. | OK |
| Section 5.3 (both sides) | Finitely many spaces of trial functions, by compactness in (mu,phi); \|\|(L+V)g_K\|\| involves only zeta_K = 1; lambda <= 5 pi eta <= 5 pi/16 < 2. | OK |
| Section 6 | Section 10, B2. | OK |
| Proposition 12 | Section 10, B3. The integrated density of states does not depend on (x,y), because the skew-shift is uniquely ergodic. | OK |
| Remark 13 | kappa, rho, eta_0 are not explicit: right. The number 1/1300 was wrong (fix P3). | corrected in version 3 |
| Remark 14 | The proof carries over. My counts on long boxes (`audit/float_count_out.txt`, S = 60 to 400) confirm the list: for mu = 2.5, 3, 3.5, 4, 5, 5.1 there is a common gap above the second eigenvalue (4.5 is Proposition 3), and for 5.2 there is none. The label needs irrational alpha (fix P4, made in version 3). *Correction of my own report:* the version of 13:40 UTC named the file `float_other_gaps_out.txt` here. In that file the box is too short for mu = 2.5 and 3, and no gap is seen there. The claim of the paper is right. | OK |
| Section 8 | Not a part of the proof. One sentence was wrong (fix P2). | corrected in version 3 |

### 11.3 The description of the computer part (Section 2.5)

I compared it with the program line by line and recomputed the numbers.
* sigma(18) = 0.12539. Steps: 640 + 128 + 64 = 832. Degree 32, r = 10 h. The largest value of G r^2 that occurs is about 385, below 1056.
* The two error sums are 1.11 * 10^{-33} and 36.8 * 10^{-33}. The paper gives the upper bounds 2 * 10^{-33} and 66 * 10^{-33}, which are the factors in the program.
* pi/sqrt(4.5) = 1.481, and the program uses 1.4. The start s = 18 is a decided point, because u_+(18) = u_-(18) = 1.
* The step from one phase to an interval of phases is right: E_- - mu d and E_+ + mu d, with E_+ + mu d < 0.
* 1191 intervals, cover of [0, 6.285958], smallest half-length 0.000219, 976 seconds in the ancillary output; my run took 954 seconds with the same intervals.
* The description of my second proof is right. The interval [-0.0790, -0.0716] is in `audit/lemma1_bracket_strong_out.txt`.
* `lattice_table.py` (Table 1) is not a part of the proof. I ran it again: all 13 lines of its output agree in all digits (`audit/rerun_lattice_table_out.txt`; only the times differ). My own program gives the same numbers (Section 4.3).

### 11.4 Section 1.3, "What is refuted and what is not"

Right and complete. In detail:
* "false for almost every alpha, in particular for almost every Diophantine alpha, for each of the usual Diophantine conditions that hold almost everywhere": follows from Corollary 2(a), because the intersection of two sets of full measure has full measure.
* "false for some badly approximable alpha, for example [0; N, 1, 1, 1, ...] with N >= 1/eta_0": then 0 < alpha < 1/N <= eta_0, and Corollary 2(c) applies.
* "not exceptional in the logarithmic scale": this is (logdensity), a lower density. The words are fair.
* "If one fixes a small lambda > 0 first, then it is also false that the spectrum is an interval for every, or for almost every, Diophantine alpha": follows from (b), since a set of measure c_0 > 0 contains a set of positive measure of Diophantine alpha.
* The limits (large lambda, golden mean, a single pair, most pairs, only the cosine, items (i) and (ii)) are all stated.

The abstract is right too: the length of the gap is at least 4 pi eps/1000 >= eps/100.

### 11.5 Quotations, credits, figure, table

* The quotation from the book agrees word for word with the machine-made text that I have. The paper says openly how it was read, that the signs =/= are restored, and that (15.41) must mean (15.53). (15.0) is right.
* I compared all other quotations with the sources (Boshernitzan-Damanik; Damanik's survey, Section 9.1; Krueger 2012, Sections 1 and 2.1, Theorem 2.2; Bourgain-Chang; K. Tao; Kielstra-Lemm; Damanik-Fillman; Yang; Damanik-Strungaru; Goldstein-Schlag-Voda; the zbMATH review of Bourgain 2002). They are right. The journal data agree with Crossref, except for the two entries in fixes P7 and P8.
* Missing in the 12:58 version: Krueger 2009 and Takase 2021 (fixes P11, P12, made in version 3). Still missing in version 3: Bourgain 2002, Part I (fix P13, Section 11.8).
* Figure 1: I compared all 412 points of the curves with an own program (zero counting, `audit/float_figure.c`, `audit/check_figure.py`). The largest difference is 0.0014, on a steep part of a curve. Values above -0.003 are too high by up to 0.0007 (finite box of the author); this cannot be seen in the figure. The extrema in the caption are right.
* Table 1: right (Section 4.3).

### 11.6 Fixes for the 12:58 version, exact old and new text

**All fixes of this section are made in version 3 of the paper, without a change.** They are in the file `audit/paper_fixes_v1258.diff`. I applied it to a copy of the 12:58 version: every old text occurs exactly once, and the result compiles without a warning about references (16 pages). To apply it in the main folder of the repository: `patch -p0 < source/hunt-2026-12-20/targets/scout-schroedinger/P192-skewshift-interval/audit/paper_fixes_v1258.diff`. (There is no P1, P6 or P9; I dropped these after a second look.)

**Required.**

**P2 (Section 8, third paragraph).** The earlier computations used the potential 2 cos(2 pi omega n^2). This is H with alpha = 2 omega, not alpha = omega. For the golden mean omega the number q^2|alpha - p/q| has the minimum 0.2229 (at 13/4), not 0.38; for omega = sqrt(2) it is 0.1716 (at 3/1).
Old: `This may explain why gaps have not been seen in numerical work at the golden mean: there $q^2|\alpha-\frac pq|$ is never smaller than $0.38$.`
New: `This may explain why gaps have not been seen in the numerical work cited in Section~\ref{subsec:known}: the potential $2\cos(2\pi\omega n^2)$ corresponds to $\alpha=2\omega$, and the minimum of $q^2|\alpha-\frac pq|$ over all $\frac pq$ is then about $0.22$ if $\omega$ is the golden mean and about $0.17$ if $\omega=\sqrt2$.`

**P3 (Remark 13).** The author's own output has b3 = -0.07304 for alpha = 1/1300, so the interval is not free there.
Old: `is below about $\frac1{1300}$, and that a gap at a slightly different position exists for values up to about $\frac1{180}$.`
New: `is below about $\frac1{1330}$, and that a gap at a slightly different position exists for values up to about $\frac1{180}$ (for $\alpha=\frac1N$).`

**P5 (Provenance).** Remove `\gate{GATE: audit, final wording}` and the definition of `\gate`. The rest of the paragraph is accurate, and I accept it as it is. If one sentence is preferred, take the sentence in Section 8.2.

**P7 (bibliography, GSV16).** Old: `preprint, 2016; arXiv:1610.00380.` New: `Vietnam J. Math. \textbf{52} (2024), no.~4, 915--966; arXiv:1610.00380. We use the arXiv version.`

**P8 (bibliography, Ya25).** Old: `\textbf{115} (2025), no.~3; arXiv:2408.12724.` New: `\textbf{115} (2025), no.~3, Paper No.~49; arXiv:2408.12724.`

**P11 (Krueger 2009).**
* Section 1.1, after the quotation from \cite{BD08} (after "its spectrum has no gaps''."). New: `Kr\"uger \cite[Section~1]{Kr09} states it for every irrational $\alpha$: ``Bourgain conjectured in [4], that if one considers the potential [\dots] with $\lambda>0$, $\alpha\notin\mathbb Q$, the spectrum [\dots] is an interval''; there [4] is the book \cite{Bo05}, and the operators act on $\ell^2(\N)$.`
* Section 1.5, at the start of "Intervals". New: `If $f$ is continuous on $\T$, $\alpha\ne0$, and $\rho>0$ is not an integer, then the operator on $\ell^2(\N)$ with the potential $f(\alpha n^\rho+\theta)$ has the spectrum $[\min f-2,\max f+2]$ \cite[Theorem~1.1]{Kr09}. The same paper asks what happens for integers $\rho\ge2$; for $x=\alpha/2$ the potentials \eqref{eq:H} have this form with $\rho=2$.`
* Bibliography. New: `\bibitem[Kr09]{Kr09} H.~Kr\"uger, \emph{A family of Schr\"odinger operators whose spectrum is an interval}, Comm. Math. Phys. \textbf{290} (2009), no.~3, 935--939; arXiv:0809.3434. We use the numbering of the arXiv version.`
* Optional: one may add that Corollary 2(a) answers this question of Krueger in the negative for rho = 2, almost every alpha and suitable small couplings. (For irrational alpha the half-line operator has the essential spectrum Sigma(alpha,lambda), and an eigenvalue in the gap cannot fill the gap.)

**P12 (Takase 2021, the form of Bourgain's result of 2002).**
* Section 1.5, "Bourgain's gaps for two frequencies", after the quotation from \cite[Section~1]{Kr12}. New: `According to \cite[Section~1, item~(e)]{Tk21} he establishes that ``for fixed small coupling'' the operator ``has gaps in its spectrum for some (positive measure) Diophantine frequencies''. Corollary~\ref{cor:main}(b) is a statement of the same kind for the skew-shift.`
* Bibliography, in \cite{Bo02}: `\cite{GSV16,Kr12}` becomes `\cite{GSV16,Kr12,Tk21}`. New entry: `\bibitem[Tk21]{Tk21} A.~Takase, \emph{On the spectra of separable 2D almost Mathieu operators}, Ann. Henri Poincar\'e \textbf{22} (2021), no.~11, 3747--3761; arXiv:2012.11827.`

**Recommended.**

**P4 (Remark 14).** Old: `with label $k_0|q\alpha-p|$.` New: `with label $k_0|q\alpha-p|$ if $\alpha$ is irrational.`

**P10 (programs of the audit).** The paper describes my second proof and my numerical test, but a reader cannot find the programs. Copy `audit/lemma1_bracket.c`, `audit/lemma1_bracket_strong_out.txt`, `audit/lattice_ids.c`, `audit/lattice_ids_out.txt`, `audit/lattice_ids_largeq_out.txt` and `audit/lattice_bigq_out.txt` to `papers/ancillary/p192/`.
* Section 2.5, end of "A second proof". New: `The program \texttt{lemma1\_bracket.c} and its output are in the same directory.`
* Section 8. Old: `The audit described below made a second test with another method.` New: `The audit described below made a second test with another method (see \texttt{lattice\_ids.c} in the ancillary files).`
* README of the ancillary files. New: "`lemma1_bracket.c`, `lemma1_bracket_strong_out.txt`: the second proof of Proposition 3, made by the audit (comparison with step functions, Pruefer angles, directed rounding), for the larger interval [-0.0790, -0.0716]. How to run: `gcc -O2 -frounding-math -ffp-contract=off -o lemma1_bracket lemma1_bracket.c -lm`, then `./lemma1_bracket -79000 -71600 14 9 15 22` (x86-64, GCC, about 2 minutes on one core). The last line must start with `CERTIFIED`. `lattice_ids.c` and its three output files: the second numerical test of Section 8 (floating point, not a part of the proof)."

### 11.7 The text for the sheet, the status file and the README (`SHEET-TEXT.md`, 12:59 UTC, sha256 `951b2d5f...`)

The mathematics, the label (list `partial`, no green disk) and the list of open questions are right. The four changes S1 to S4 are made in the version of 13:49 UTC. A fifth change, S5, is in Section 11.8.

* **S1.** "no independent reconstruction yet" occurs in the label line, in the line for `project_status.yaml`, in the README status text and in the README paragraph. Replace it everywhere by "not reconstructed independently" (in the README paragraph: "it was not reconstructed independently"). In the last paragraph of part (a), old: "There is no independent reconstruction yet: an attempt was stopped by a platform error." New: "There is no independent reconstruction: an attempt was stopped by a platform error and was not repeated." The page number changes to 16 pages if the fixes above are made.
* **S2.** Part (a), "What is not refuted". Old: `Numerical work that saw no gaps used \(\alpha=\sqrt2\) or the golden mean and couplings that are not small, so there is no conflict.` New: `Numerical work that saw no gaps used the potential \(2\cos(2\pi\omega n^2)\), that is \(\alpha=2\omega\), with \(\omega=\sqrt2\) or the golden mean. There the coupling is not small and all partial quotients are small, so there is no conflict.`
* **S3.** Part (a), "What was known". Old: `quasi-periodic operators with two frequencies can have gaps at small coupling for special frequencies. (We know this paper only through its review and through later papers.)` New: `quasi-periodic operators with two frequencies and a fixed small coupling have gaps for some set of Diophantine frequencies of positive measure. (We know this paper only through its review and through later papers; this description follows A.~Takase, Ann. Henri Poincar\'e 22 (2021), 3747--3761, Section~1.)`
* **S4.** Part (b), item 6, further sources for the expectation. Add: `H.~Kr\"uger, Comm. Math. Phys. 290 (2009), 935--939, arXiv:0809.3434, Section~1: "Bourgain conjectured in [4], that if one considers the potential [...] with \(\lambda>0\), \(\alpha\notin\mathbb Q\), the spectrum [...] is an interval" ([4] is the book).`

### 11.8 Final check of version 3 (message of the coordinator, 13:52 UTC)

**The paper, by diff.** I applied my patch `audit/paper_fixes_v1258.diff` to the 12:58 version and compared the result with version 3. Exactly one line differs: the new sentence in Section 1.5, "Intervals". So P2, P3, P4, P5, P7, P8, P10, P11 and P12 are made without a change. I compiled version 3. The text of my pdf and the text of the author's pdf are identical (16 pages, no warnings). I also read version 3 once more from the first to the last line and derived every formula again. I found no error and no gap.

**The new sentence is right.** It says: for x = alpha/2, irrational alpha and lambda in Lambda(alpha), the spectrum of the operator on l^2(N) with the same potential is not an interval either. My proof:
* The operator on l^2(Z) differs from H_+ + H_- (two half lines) by an operator of finite rank. So the essential spectrum of H_+ is contained in Sigma(alpha,lambda).
* The skew-shift with irrational alpha is minimal, so every forward orbit is dense. Take E in Sigma(alpha,lambda) and a finitely supported approximate eigenfunction of some H_{x',y'}. By density the potential on the half line repeats every finite piece of the potential of H_{x',y'} up to any small error, and infinitely often. So the approximate eigenfunction can be moved to infinity, and E is in the essential spectrum of H_+.
* Hence the essential spectrum of H_+ is Sigma(alpha,lambda). In a gap of Sigma(alpha,lambda) the operator H_+ has only isolated eigenvalues. They cannot fill the gap, and Sigma(alpha,lambda) has points on both sides.

**NOTE.md.** Only part D is new. Both corrections in it (B4 and C5) are right.

**README of the ancillary files, and the programs.** The README is right. I ran its commands with the published files: `lemma1_bracket` gives `CERTIFIED` for [-0.077, -0.073] (17 seconds) and for [-0.0790, -0.0716] (2 minutes 13 seconds); `lattice_ids` gives the predicted number of states; `verify_lemma1.py 3.5 3.6` gives `VERIFIED` (105 intervals). The two C files differ from my originals only in comments. The four output files are identical to mine. The numbers in Section 8 of the paper agree with these outputs: ten fractions with 1 <= q <= 101, boxes of 2 * 10^8 to 10^9 sites, constant count for all tested t from -0.081 to -0.073, relative error at most 1.1 * 10^{-4}.

**SHEET-TEXT.md.** S1 to S4 are made. The mathematics, the label, the quotations and the open questions are right. The LaTeX pieces compile with the preamble of the present sheet. The file that the coordinator announced has the sha256 `faeed4c4...`. At 13:51:59 UTC it was saved again: one time stamp in line 3 changed ("13:55 UTC" became "13:49 UTC"), nothing else. The table below has the new value.

**What is still open: one credit (P13).** After my report of 13:40 UTC I found Bourgain, J. Anal. Math. 87 (2002), 37-75 (Part I). It has a theorem on this very operator at small coupling, and a remark on gaps for small frequencies. See Section 6.2. A reader who knows this paper will ask about it, so the paper must answer. I should have found it for my first version.

The patch is `audit/paper_fix_P13_P14.diff` (sha256 `ea30c575fde0d5f3e3821649ab4dbef9a5612aa6913ebba2f1b2284d743fc3ef`). It is made for version 3. I tested it: every old text occurs once, and the result compiles without warnings (16 pages, same numbering of sections, theorems and equations). In the main folder of the repository: `patch -p0 < source/hunt-2026-12-20/targets/scout-schroedinger/P192-skewshift-interval/audit/paper_fix_P13_P14.diff`

*Before the author applies it,* he must open the two free previews himself, because the text says "We read only the first two pages". They are in `audit/refs/later/` (`bourgain_2002_part1_first_two_pages.pdf`, `bourgain_2002_part2_first_two_pages.pdf`; not committed) or at `https://page-one.springer.com/pdf/preview/10.1007/BF02868469` and `https://page-one.springer.com/pdf/preview/10.1007/BF02786578`.

**P13 (required, credit).**
* Section 1.5, end of "Gaps". Old: `gives the first examples of gaps for the potentials \eqref{eq:H} with irrational $\alpha$.` New: `gives the first examples of gaps for the potentials \eqref{eq:H} with irrational $\alpha$; see also the remark on \cite{Bo02a} below.`
* Section 1.5, "Bourgain's gaps for two frequencies". Old: `We did not see the paper \cite{Bo02} itself and know it from these remarks and from its review in zbMATH (Zbl~1058.47002).` New: `Of \cite{Bo02} we read only the first two pages; for the rest we rely on these remarks and on its review in zbMATH (Zbl~1058.47002).`
* Section 1.5, new paragraph before "Numerical work":

```latex
\emph{Bourgain's result for small frequencies.} For the skew-shift with the cosine and small coupling there is an earlier theorem of Bourgain, on the type of the spectrum \cite[Theorem~2]{Bo02a}: for every $\lambda>0$ there is a set of frequencies $\omega$ of positive measure for which the operator with the potential $\lambda\cos(\frac{n(n-1)}2\omega)$ has some point spectrum, whose closure has positive measure. The introduction of \cite{Bo02a} also contains a remark on gaps. It follows some sentences on the Cantor structure of the spectrum of the almost Mathieu operator, and it says that ``some of the results below (assuming $\omega$ small) do imply the presence of gaps in the spectrum (see Section 6)'' \cite[p.~37]{Bo02a}. We read only the first two pages of this paper, not its Section~6. By the context the remark seems to concern the almost Mathieu operator. This agrees with \cite[Theorem~1.3]{Tk21}, where the following is quoted from \cite{Bo02a}: separable operators on $\ell^2(\Z^d)$ that are built from almost Mathieu operators have gaps for small frequencies in certain sets of positive measure; see also \cite[Remark~1.2(3)]{HLQZ26}. Also \cite[Section~1]{Kr12}, which compares its method with both papers of Bourgain, quotes only \cite{Bo02} for gaps, and only for two frequencies. In the later book \cite[p.~114]{Bo05} the absence of gaps is still the expected behavior for the skew-shift.
```

* Bibliography. New entries `[Bo02a]` (Part I) and `[HLQZ26]`; Part II gets the label `[Bo02b]` (its key stays `Bo02`) and the words "We read only the first two pages, in the free preview of the publisher"; Takase gets "We use the numbering of the arXiv version." The exact text is in the patch.

**P14 (optional, style; in the same patch).** Section 1.5, "Intervals". Old: `so its essential spectrum is $\Sigma(\alpha,\lambda)$, and in a gap of $\Sigma(\alpha,\lambda)$ it has only isolated eigenvalues.` New: `so the essential spectrum of this operator is $\Sigma(\alpha,\lambda)$, and in a gap of $\Sigma(\alpha,\lambda)$ it has only isolated eigenvalues.` ("its" can be read as "of the skew-shift".)

**S5 (SHEET-TEXT.md, part (a), "What was known"; the same credit).** Patch: `audit/sheet_fix_S5.diff` (sha256 `90e86563902e39bd48f2ee5131248901dca9fd1459c4fdb147a847cef2d96b07`), applied like the patch above.
Old: `(We know this paper only through its review and through later papers; this description follows A.~Takase, Ann. Henri Poincar\'e 22 (2021), 3747--3761, Section~1.)`
New: `(We read only the first two pages of this paper; this description follows its review in zbMATH and A.~Takase, Ann. Henri Poincar\'e 22 (2021), 3747--3761, Section~1.) For the skew-shift with the cosine and every \(\lambda>0\) Bourgain (J. Anal. Math. 87 (2002), 37--75, Theorem~2) proved that for a set of frequencies of positive measure there is some point spectrum, whose closure has positive measure. The introduction of that paper also says that some of its results for small frequencies imply gaps (see its Section~6). We read only its first two pages. By the context and by Takase's Theorem~1.3 this seems to concern the almost Mathieu operator and separable operators built from it, not the skew-shift.`
The README texts in SHEET-TEXT.md need no change.

**Final verdict and the files to which it applies**

| Text | sha256 | Verdict |
| --- | --- | --- |
| Version 3, tex (13:48 UTC) | `2e0c45285ec6949514ea04677da3d15727b25194ccde777dd1ee2203f514eeed` | **VALID WITH MINOR FIXES.** The mathematics is valid. The only required fix is the credit P13. |
| Version 3, pdf (16 pages) | `01c674b97b4215e36955cb30c31350707a5d5e7a67eed470f3553129512b3c4b` | The same text as the tex file. |
| **Version 3 with `paper_fix_P13_P14.diff`, tex** | `8f99dddb6b76e70b5376292a5795ef1dc75459c5dcd3ce83dba6ccbddf09ec5d` | **VALID.** No required fix is open. The pdf must be compiled from exactly this file. Test: 16 pages, and `pdftotext -layout FILE.pdf - \| sha256sum` gives `92805732756f48f890a0cb5bf7d908d489ff9e85a5f916bbd65c24e7b43467b9` (pdftotext 24.02.0; for version 3 the author's pdf and mine agree in this test). |
| NOTE.md (13:49 UTC) | `bc0bd6832e567ad58291d046a2301223d0c50a545bb5c9c9ec681c9b9f7e613a` | **VALID.** |
| SHEET-TEXT.md (saved 13:51:59 UTC) | `1e2943bec58cc7e593c03d2c9f0da59952672827ce22b7d81ead21151f8e269d` | Right; one credit to add (S5). |
| SHEET-TEXT.md with `sheet_fix_S5.diff` | `f24a33a21b187562108d92310af7592a11e71ec80a60d1e1658c20dee5ee296a` | Right. No fix is open. |

Ancillary files of version 3 (`papers/ancillary/p192/`), all right:

| File | sha256 |
| --- | --- |
| `README.md` | `f0c23a459f5c55e16c5d41a87578ae1eef61cd5793bf2468d3545b63d52056be` |
| `verify_lemma1.py` | `0d44d21cf513640b9830d71b9f0d7f2d56512c359a20ee59fb9032871919a8d5` |
| `verify_lemma1_out.txt` | `987f4cc5722e5be3cd432f86c58c6fb32c0b1b928157831601af6e3ac30fcd75` |
| `lemma1_bracket.c` | `d5ec04fb5efce917ce92b3c2fcce9956b6af1719776a9395f9edb09479c8471c` |
| `lemma1_bracket_strong_out.txt` | `76d1af1cc4234dfb926ba3da80c77531e38faced92ae283104fb9cff78bc7025` |
| `lattice_table.py` | `226c95a3ee980b00a27cad5dc49f61b649a7204467a9847d821c77ff15889550` |
| `lattice_table_out.txt` | `9c0860c2f330cef1a827805cc52f72221a0c2f50c2f20039983fd04f9f38960e` |
| `lattice_ids.c` | `5479653efba363ccfcdb91214d503770084b2ec09205fc25132a8427fddff14a` |
| `lattice_ids_out.txt` | `485f68db262e9e54126d2b49ab4e2bc4247ecb13e9803ae77ea6e5328e066765` |
| `lattice_ids_largeq_out.txt` | `c90037b0f3c60f0823c3561f2d8093e88fa1cdf3a413169f94b9b71e10c9139c` |
| `lattice_bigq_out.txt` | `29a117d45635a9f71513c86cc0c8a8f220c46e3a81fe5e965f6e5d29b77c9198` |

The verdict applies to these files only. If a file changes, the changed lines must be checked again.

## 12. Files in `audit/`

Copies of the audited texts: `CONSTRUCTOR_as_audited.md`, `NOTE_as_audited.md`, `paper_v1237_as_audited.tex`, `paper_v1258_as_audited.tex`, `paper_v1348_as_audited.tex`. `sha256_at_start.txt`: check sums of the author's files at the start (still the same at the end).

The author's programs, run again: `rerun_verify_lemma1_out.txt`, `rerun_check_lattice_out.txt`, `rerun_lattice_table_out.txt` (program of Table 1 of the paper).

Second proof of Lemma 1 (rigorous): `lemma1_bracket.c`; `lemma1_bracket_out.txt` (the interval of the paper); `lemma1_bracket_strong_out.txt` (the interval [-0.0790, -0.0716]); `lemma1_bracket_tests_out.txt` (tests that must fail, and other parameters); `trig_check.c`, `trig_check_out.txt` (sine and cosine against libquadmath); `bracket_vs_fem.py`, `bracket_vs_fem_out.txt` (comparison with finite elements).

Limit operators (floating point): `float_eigs.py`, `float_scan.py`, `float_scan_out.txt` (extrema of the eigenvalues); `float_mu_window.py`, `float_mu_window_out.txt` (window of mu); `float_count.c`, `run_count.sh`, `float_count_out.txt` (Remark 14); `float_other_gaps.py`, `float_other_gaps_out.txt` (first four eigenvalues for mu from 1 to 16; the box is too short for energies above about -0.02, so for mu below 3.5 only `float_count_out.txt` counts); `float_figure.c`, `check_figure.py`, `check_figure_out.txt` (Figure 1).

Full operator (floating point): `lattice_ids.c` (count of states on long boxes); `lattice_ids_out.txt`, `lattice_ids_largeq_out.txt` (table in Section 4.3); `run_extra_lattice.sh`, `lattice_extra_out.txt` (larger eta, fixed coupling); `run_bigq.sh`, `lattice_bigq_out.txt` (q up to 1009); `lattice_bands.c`, `run_bands.sh`, `lattice_bands_out.txt`, `run_bands2.sh`, `lattice_bands2_out.txt` (band edges for periodic frequencies).

Constants of Lemmas 2 and 3: `lemma23_constants.py`, `lemma23_constants_out.txt`.

Fixes: `paper_fixes_v1258.diff` (P2 to P12, made in version 3 of the paper), `paper_fix_P13_P14.diff` (for version 3 of the paper), `sheet_fix_S5.diff` (for SHEET-TEXT.md, saved 13:51:59 UTC).

`refs/`: downloaded sources and text extracts (not committed). In `refs/later/` are the free first two pages of Bourgain's two papers of 2002, his survey of 2004 in Discrete Contin. Dyn. Syst., and the arXiv versions of Krueger (2009), Takase (2021) and Helffer-Liu-Qu-Zhou (2026).
