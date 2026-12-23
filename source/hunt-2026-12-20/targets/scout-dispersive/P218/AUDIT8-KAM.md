# AUDIT8-KAM: independent hostile audit of Theorem G (all modes, every power p >= 1, every nonconstant analytic nonlinearity)

Independent sub-agent, 22 December 2026. AI audit of an AI-generated proof; no person has checked this text. FINAL VERSION. (The first version, sent at 19:18 by the clock of this machine, which is about 23 minutes behind the clock of the coordinator, is kept as `audit8-kam/AUDIT8-KAM.first-version.md`; the verdict is the same. The changes are listed in Section 11.)

Audited text: `audit8/CONSTRUCTOR5-section13-all-powers-frozen-1830.md` (sha256 b6e47cfe694f9b576061706f602b064f6f790ddfbae33267fc4add6f1255ca95), Section 13, read four times completely; every estimate was derived again by hand.
Section 13 is a list of changes. So I also went once more through Section 12 (`audit7/CONSTRUCTOR5-section12-frozen-1732.md`) line by line and asked at every line: does it use p = 1, and if so, does Section 13 say what replaces it? I used my audits of Sections 1, 2, 5, 10, 11 (AUDIT5D-KAM.md, AUDIT5E-KAM.md) and of Section 12 (AUDIT7-KAM.md), and read again the proofs of Lemma 5, Prop. 24 and Lemma 23 for the new norm.

Before the first version I had not read `AUDIT8.md`, any other file AUDIT8-*, or Sections 14, 16, 17. After it was sent I read `AUDIT8.md` (Section 11). My scripts and outputs are in `audit8-kam/scripts/`, the literature notes in `audit8-kam/refs/LITERATURE-G.md`. No file of the author was changed.

## 0. Verdict in short

**Theorem G is VALID WITH MINOR FIXES**, given (P5) and the audited Sections 1, 2, 5, 10, 11, 12. I found no error and no gap. The five fixes (Section 7) are missing sentences about measurability, about f(0), about what depends on what, and the presentation. None of them changes the statement or a step of the proof.

The three most serious points (none is an error):
1. **Everything rests on (P5)**, now for linear forms in up to 2J+2 eigenvalues: 6002 for p = 1, 48002 for p = 2, 180002 for p = 3. This theorem and Sections 1 to 12 are AI-generated and audited only by AI agents. Section 13 is moreover a list of changes against two other texts. A paper needs one complete proof for general p.
2. **The scope is the one of Theorem F**: |eps| <= eps_0, almost every V, extremely small solutions, existence only, no statement about typical initial data. The constants are even larger (A^beta >= 6*10^8 for p = 1, 1.5*10^{10} for p = 2).
3. **Priority needs a person**: the same two sources as for Theorem F. Section 4.2 of Froehlich-Spencer-Wayne (1986) treats the random nonlinear Schroedinger equation, and the secondary sources contradict each other about what is proved there (Section 8). The other one is Cong-Liu-Zhang-Zhao 2026.

What is gained over Theorem F: the equation of Bourgain and Wang (2008), i u_t = (eps Delta+V)u+delta|u|^{2p}u, is now covered for every p, for small hopping. This is the equation of the question P218.

## 1. Claim as stated (shortened)

Let f be real analytic near 0 in R, f(t) = lam t^p+O(t^{p+1}), lam != 0, p in {1,2,3,...}. Then Theorem F holds with the same text for
i du_x/dt = eps(Delta u)_x+V_xu_x+f(|u_x|^2)u_x on Z^d.
So: V_x independent, density <= D_0, |V_x| <= V_*; 0 < |eps| <= eps_0(d,D_0,V_*) (the same eps_0 for all p and f); beta in (0,1); almost every V; all large L = 2^i. There are an orthonormal basis (psi_n)_{n in S} of l^2(Z^d), exponentially close to ALL eigenfunctions of H = eps Delta+V, and for most tau in [1,2]^S (measure >= 1-L^{-1/2}) and rho_n = tau_n exp(-R_m^beta), n in S^{(m)}, a continuous injective U : T^S -> l^2 and rationally independent omega in R^S such that U(theta+t omega) solves the equation, is Bohr almost periodic, and has the Fourier-Bohr coefficient rho_n^{1/2}e^{-i theta_n} (up to 1%) at the frequency omega_n for every n. A = A(beta,p) depends also on p, L(V) also on f.
A constant f(0) != 0 is added to V, so all nonconstant f are covered.

## 2. Does it answer the question? Wording that I accept

| Question | Theorem G |
|---|---|
| P218: Bourgain-Wang, J. Eur. Math. Soc. 10 (2008), equation i u_t = (eps Delta+V)u+delta abs(u)^{2p}u; they construct quasi-periodic solutions; "the present method, as it stands, does not yet extend to the construction of almost-periodic solutions" | **Positive answer for every p >= 1 and small hopping**, in the strongest form: tori of full dimension, one independent frequency and one positive action for every eigenfunction of H |
| Bourgain 2006, problem (b), last item, for his equation (1.1) (cubic, d = 1) | p = 1; already Theorem F |
| Bourgain's general model (1.2) (finite-range interactions, not on-site) | not answered: the proof uses the averaged on-site term, (13.2) |
| Large eps in d = 1 | not answered here |
| Nonlinearities that are not functions of abs(u_x)^2 at one site, or not analytic at 0 (e.g. abs(u)^q u, q not an even integer) | not covered |

**The public sentence that I accept** (both auditors have now given a positive final verdict; nothing may be added that claims priority, "first" or "open since", until a person has read Section 4.2 of Froehlich-Spencer-Wayne 1986):

> Let p >= 1 be an integer, and let the V_x be independent and bounded with bounded densities. For small hopping 0 < |eps| <= eps_0, lambda != 0 and almost every V, the equation i du/dt = (eps Delta+V)u+lambda|u|^{2p}u on Z^d has exact solutions, very small and almost periodic in time, on invariant tori of full dimension: every eigenfunction of H = eps Delta+V has a positive action and its own frequency, the frequencies are rationally independent, and the actions decay like exp(-c|x|^beta), where beta < 1 can be chosen. The same holds for every nonconstant real analytic f(|u|^2)u in place of lambda|u|^{2p}u. This is the equation for which Bourgain and Wang (2008) constructed quasi-periodic solutions and left almost-periodic solutions open. The proof was found and checked by AI systems; no mathematician has checked it. It uses another result of this project, a quantitative non-resonance theorem for the eigenvalues of the Anderson model.

The sentences that were not acceptable for Theorem F stay so, with one exception (the restriction p = 1 is gone): no "for every hopping", no "for Bourgain's model (1.2)", no "typical", "generic" or "all" initial data, no "positive measure in phase space", no "nonlinear Anderson localization", no "all solutions stay localized", no "|<phi_n,u(t)>| stays bounded below", no "first full-dimensional tori". New: do not say "for almost every V and all f at once" (the null set depends on f), and not "for every nonlinearity" without "on-site, analytic, gauge invariant".

## 3. The main points of the order

**Point 1. The norm with divided differences (Lemma 36, Lemma 23'); is every operation controlled in it? Yes.**
- *Submultiplicative.* |F|^* is the maximum of a V-part (sup+Lip in every single V_x) and of one part for each tau_n (sum of the sups of the divided differences of the orders 0,...,p). Each part is submultiplicative by itself: for tau_n by Leibniz' rule (FG)[t_0..t_i] = sum_h F[t_0..t_h]G[t_h..t_i], which uses only points of Pi. So the maximum is.
- *Inverse.* With x := a|F|^* >= 1 the recursion gives sum_{h<=p}sup|(1/F)[h]| <= a(1+x+...+x^p) <= a(1+x)^p. OK.
- *Which operations occur?* Products, sums, brackets, exponentials X^1_F (Lemmas 5, 5'), inverses of divisors, the contour integrals for the block 𝔅, the function (rho tau_c+y_c)^{1/2}, limits. I read Section 2 again: Lemmas 5 and 5' use only sums of absolute values of coefficients, |FG|^* <= |F|^*|G|^* and sup|F| <= |F|^*. For the square root one needs |(rho tau)^{1/2-i}|^* <= C_p(1+i)^p rho^{1/2-i}: true, since divided differences are derivatives at intermediate points divided by i!.
- *Divisors.* |1/d|^* <= (W_k/gam)^{p+1}(3Q(1+|k|))^p. The loss gam^{-(p+1)} = eh^{-1/50} is the same as for p = 1; W_k^{p+1} and (1+|k|)^p are paid by the strips. The bound 𝓛_m <= exp(R_m^{beta/2}) holds for every fixed exponent: only the rings with R_q <= (Cm^2 log m)^{1/beta} can give factors larger than 1.
- *Lemma 23'.* I derived it again. Signs are right: with P_c = -(1/2 pi i)∮(𝔅-E)^{-1}dE the first order term of mu_c is sum_a D_a eta_c^0(a)^2 (one integration by parts in E), and the circle of radius g_{m+1}/8 contains exactly one eigenvalue. The remainder R_{m+1}^C del^2 contains the divided differences of products such as D_aD_b. Test with p = 3 (script b): |eta-eta^0|^*/del = 0.42, second order error/del^2 = 0.026.
- *What |.|^* does not contain* is a comparison of two points that differ in two parameters. The proof never needs it: all statements about variation on a cell (D_x, psi_n(x)^2, c(a)) concern functions of V alone, which are defined on the whole cell; for functions defined only on Pi the text uses only points that differ in one parameter. But measurability has to be said (fix 1).
- *Lemma 36(d).* Right: between two of the p+1 chosen points lies a part of measure |E|/(2p+1). It is a form of Pyartli's lemma, for an arbitrary measurable set E (remark 8).

**Point 2. The spread norm (Lemma 37, (13.6)) in place of w^{3/2}: OK.**
- For a bracket term the value sets of h on the variables of M and of M' have a common element: h(n) for a common variable q_n, and 0 if theta_l is in M and y_l in M'. All variables of the result come from M or M'. Two intervals with a common point: the spreads add. Then the majorant proof of Lemma 5 applies to e^{sp}. Script b: 15373 result monomials, no violation.
- (13.6): for h(x) = 0 one has max h(n_j) <= Sig, so sp <= Sig, g <= Sig. For h(x) > 0 without shell modes: sp <= Sig, and g <= Sig because a monomial has at least 4 factors, so the two weights in the numerator meet two in the denominator. With a shell mode: sp+g <= 3 max h <= C ell_{m+1} against e^{-R_{m+1}/2}. So sp+g <= 2Sig, and the decay e^{-4Sig} leaves e^{-2Sig} for the sums over the n_j. (The text writes 4Sig, which is weaker.)
- P^{sm} is needed only without the factor e^{sp}: it is transformed separately from K, and in Lemma 39 only its norms with w = 1 and w = w_{m+1} occur. So the estimate of 12.4, made there even for w_{m+1}^{3/2}, applies without change. (My first version said that e^{sp} is needed for P^{sm} too. That was wrong; nothing depends on it.)
- *What it is good for.* Class (C) of Lemma 39: by (b') such a monomial has degree >= 2p+2, and j <= 2p+1, so it contains a y_l or a q_c^± with h = 0, together with an inactive variable with h >= ell_{m+1}/2. So e^{sp} >= e^{ell_{m+1}/2}, and this beats (r_f/r)^2. For p >= 2 the old argument (three weights) would not be enough, because up to 2p+1 factors z_a can occur. The new argument is right, and simpler.

**Point 3. Prop. 38 (terms of the degrees 3,...,2p+1; coefficients in degree 2p+2): OK.**
- *(b').* K_new starts in degree 2p+2, K_old contains only old variables. chi_D with D <= 2p+1 contains only old variables, by induction. A bracket of chi_D with a term of degree D'' has degree D+D''-2; so only D'' <= 2p+4-D <= 2p+1 contributes to the degrees <= 2p+2, that is, again only old variables. For D >= 2p+2 the brackets have degree >= 2p+3. This also proves the last statement of (e): the part of degree 2p+2 with a new variable is exactly the one of K_new minus the removed monomials.
- *Losses.* One step costs rho_m^{-(p+2)(p+1)} = rho_m^{-P_0} for the divisor and its p divided differences, plus rho_m^{-0.1}; it gains rho_m^{b_0(D-2)} from the radius; b_0 = P_0+4 gives |chi_D| <= rho_m^{3.5} already for D = 3.
- *Size of X_D.* kap_{D+1} <= kap_D+rho_m^{-P_0-0.4}(rho_m^{M/2-0.1}+kap_D), kap_3 = 0. So kap_{2p+2} <= rho_m^{M/2-(2p-1)(P_0+1)-0.1}, and the coefficients in degree 2p+2 are <= this times rhob_{2p+2}^{-2p} <= rho_m^{M/2-2p(P_0+1)-4p^2b_0} (exponent 246 for p = 1, larger for larger p; 1 is needed). The terms with |l| >= 2 of low degree (such as y_cy_{c'} for p >= 2) are not removed, but their brackets with chi_D are contained in kap_D, because the whole K^{(D)} enters in the estimate.
- *Where (c1) is used.* The removed part K'_D of degree D <= 2p+1 comes from (Z_D+Err_D)∘Rot. After the rotation an active z_a is ±q_{c(a)} up to e^{-ell_m} in the norm |.|^* (strong form of Lemma 28(b), which I checked: the row of an active a is decoupled up to e^{-2ell_m}). So Z_D becomes a function of y and |q|^2, and K'_D is <= rho_m^{M/2-0.1}. Without (c1) one would divide terms of size rho_m^{p-1} by rho_m^{p+2}. The statement (c1) is reproduced at the next stage (point 4).
- *Coefficients.* From (c2), (c3), K_new and (13.2): lam(p+1-p delta_{nn_0})T^{(p)}_{nn_0}+O(rho_m^{0.65}). I derived (13.2) independently: for gam = p e_{n_0}+e_n the square of the multinomial coefficient is (p+1)^2 for n != n_0, and 1 for n = n_0. The two halves of T (sites in B_m and in B_{m+1}) come from (c3) and from K_new. 𝒜_1, 𝒜_2 contribute only O(e^{-ell_m}) because a -> c(a) is injective.

**Point 4. Lemma 39(b), (c): OK.**
- *Classes.* (A) |l| >= 2, (B) j >= 2p+2, (C), (D), (E) are disjoint and complete. (E): degree >= 2J+3 and 2|l|+j <= 2p+3 give nu >= 2J-2p, so the factor is rho^{3.7M}, enough for both radii.
- *(c).* d_n is a polynomial in the rho tau_c whose coefficients do not depend on tau_c, c in S^{(m+1)}. A term with |gam| <= p has degree p in tau_{n_0} only for gam = p e_{n_0}; all others, also the large ones of size rho_{m+1}rho_m^{p-1} for p >= 2, have degree < p in tau_{n_0} and are annihilated by Delta^p. The terms with |gam| >= p+1 are <= rho^{p+0.9} in |.|^*, and |.|^* contains Delta^p. So Delta^p d_n = rho^pC_{nn_0}+O(rho^{p+0.9}).
- *The bound rho^{p-0.04} for n in out_{m+1}* follows from (b') and is necessary: in Lemma 23' the second order error at the next stage is del^2 = rho^{2p-0.1}, and it must be below rho^{p+0.8}. With the weaker bound del <= rho^{0.95} this would fail for p >= 2. The text has seen this.
- *(b).* (c1): only (D) gives terms of degree <= 2p+1 with |l| <= 1 that are not tiny, and they have the form of Z_D. (c2): the coefficient of y_lI^gam, |gam| = p, comes from I_lI^gam in K^f; the combinatorial factor is lam(p+1)(p!/gam!)^2 on both sides. (c3): only (B) with j = 2p+2, nu = 0; for nu >= 1 at least two factors q_c^± are needed. The KAM steps change these coefficients by <= rho^{0.84M-2p-1}.

**Point 5. The dichotomy (13.9) and Prop. 40: OK.**
- For n_0 in S^{(q)}: E_n and delta_{q''}(n), q'' < q, do not depend on tau_{n_0}; delta_q(n) is known by (13.5); for q'' > q one has |Delta^p delta_{q''}(n)| <= |delta_{q''}(n)|^* <= rho_{q''}^{0.9}, far below rho_q^prho_{q-1}^{1/2}. All modes n with T^{(p)}_{nn_0} != 0 have q(n) <= q+1, and the normal modes in X enter through D_x. So (13.9) is an identity up to kap rho_q^prho_{q-1}^{0.4}.
- If all |D_x| <= kap/(3.9|Bh_q|^p), then |[...]| >= p kap T^{(p)}_{n_0n_0}-(p+1)kap/(3.9|Bh_q|^p) >= kap|Bh_q|^{-p}(p-(p+1)/3.9). This is 0.487 for p = 1, 1.23 for p = 2, and grows with p. It uses Hoelder, T^{(p)}_{n_0n_0} >= |Bh_q|^{-p}, and sum_x psi_{n_0}^{2p} <= 1. Both are right.
- The variation of D_x on a cell is <= kap R_q^{-(p+2)d-1}, below |Bh_q|^{-p}; this is why the exponent -(p+4)d-10 is needed in Lemmas 20(a), 23(b). The case and the site x depend only on the cell and (k,j).

**Point 6. The measure with the power 1/p (Prop. 41): OK.** thr <= 2rho_m^{p+2} (for the KAM steps M/(50(p+1)) = 2p^2(p+2) >= p+2). For fixed V and fixed other tau the set E of all tau_{n_0} with the point in Pi and |d| < thr/W_k satisfies Lemma 36(d) with c = |lam|rho_q^p/(3|Bh_q|^p); so |E| <= R_m^Crho_m^{2/p}W_k^{-1/p}. sum_kW_k^{-1/p} = prod_n sum_{k_n}(1+k_n^2R^{d+1})^{-1} <= 2. This is why W_k is a p-th power. No structure of Pi is used. Independence of all frequencies: |k.omega| >= rho_m^{p+2}/W_k-2|k|rho_{m+1}^{0.9} > 0 for m large, for every fixed k.

**Point 7. The constants (13.2 of the text): OK.** Script a checks all inequalities between exponents for p = 1,...,60; none fails. There is no circle: p, then P_0, b_0, M, J; then A, N (depend on beta, p); then the exponents of (P5) for tuples of length 2J+2; then kap_2, kap_3, kap_1, kap_0; then L_0. The tightest are:

| statement | room in the exponent |
|---|---|
| dichotomy: p-(p+1)/3.9 >= 0.48 | 0.007 (p = 1) |
| q_*/r_f <= rho^{0.39} | 0.0089 (p = 1) |
| out-modes: rho^{p-0.04}+2rho^M <= rho^{p-0.05} | 0.009 |
| (c3): r_f^{-2p}(q_*/r_f)^2 <= rho^{0.76} | 0.019 (p = 1) |
| r_f = rho_m^{2Jb_0+2} >= rho_{m+1}^{1/(10^4p)} | 0 (it is the definition of A) |
| M/2 >= 300, M/5 >= 120 (used in 13.9) | 0 for p = 1 |

Powers R^C and the constant factors are absorbed for L >= L_0, where L_0 depends also on p (fix 3).

| p | M | J | 2J+2 | A^beta >= |
|---|---|---|---|---|
| 1 | 600 | 3000 | 6002 | 6.0*10^8 |
| 2 | 4800 | 24000 | 48002 | 1.54*10^{10} |
| 3 | 18000 | 90000 | 180002 | 1.30*10^{11} |

## 4. Step-by-step check

| # | Step | Result |
|---|---|---|
| 1 | Reduction to f(0) = 0 | OK, fix 2 |
| 2 | (13.2), (13.3), Hoelder | OK (exact check for p = 1,...,4) |
| 3 | 13.2, constants; strips: 2N+4J+2 = 2N_* | OK (script a) |
| 4 | Lemma 36(a)-(d) | OK |
| 5 | Prop. 24 and 29 with the new norm | OK |
| 6 | Lemma 23' | OK |
| 7 | Lemma 28(b), strong form; (13.4) | OK: the terms a != b vanish up to e^{-ell_m}: if one of them is inactive by the supports, if both are active because one of eta_c(a), eta_c(b) is small |
| 8 | Lemma 37 | OK |
| 9 | (E_0), and the new (E_m)(a)-(d) | OK; (E_0) is empty for (c1)-(c3) |
| 10 | (d) for delta_m(n), shell modes | OK: del^2 <= rho_m^{2p-0.1}, and 2p-0.1 > p+0.8 for all p >= 1 |
| 11 | (13.6) | OK |
| 12 | Prop. 38(a), (b), (d), (13.8) | OK |
| 13 | Prop. 38(b'), (c), size of X_D | OK |
| 14 | Prop. 38(e) | OK |
| 15 | Lemma 39, classes, (a) | OK |
| 16 | Lemma 39(c) | OK |
| 17 | Lemma 39(b) | OK |
| 18 | KAM steps, eh_N <= rho_{m+2}^{9M}, (E_{m+1}) | OK |
| 19 | Prop. 40 | OK |
| 20 | Prop. 41 | OK, fixes 1 and 3 |
| 21 | 13.9: chi_* = rho_m^{M/5}rho_{m+1}^{1/2}, dd_m = rho_m^{M/2} in all places of 12.7 | OK: checked place by place (domains, (12.9)-(12.12), convergence, equation, independence, Fourier coefficients, injectivity) |
| 22 | 12.8 (all eigenfunctions of H) | unchanged, concerns only H |
| 23 | Everything in Section 12 that Section 13 does not mention | OK: I found no place that uses p = 1 and is not listed |

## 5. Attempts to break the claim

1. *Large p.* The lower bound for the twist is |Bh_q|^{-p}, still a power of R. All losses are powers of rho_m that A beats. L_0 grows with p, nothing else.
2. *A derivative of k.omega that vanishes.* For p >= 2 this really happens in the case (tau). Example (script d) with p = 2, four orthonormal functions on four sites, k = (1,-1,1,-1): all |D_x| are below the threshold kap/(3.9B^p) of Prop. 40 (0.41 times the threshold), and at the actions (1.206, 1.812, 1.425, 2.000)rho the derivative of k.omega in the chosen amplitude is 9*10^{-10} times kap T, while its second divided difference is -1.98 times kap T. So a Lipschitz twist is false for p >= 2, the change of strategy is necessary, and the author's remark 2 is right. (For two modes on a resonant pair this does not happen: there omega_1-omega_2 = (lam/2)(I_2^2-I_1^2), with zero slope only at I_1 = 0.)
3. *Large terms of low degree.* For p >= 2 the old torus shifts omega_n by about rho_{m+1}rho_m^{p-1}, much more than the twist rho_{m+1}^p. They are harmless only because they are polynomials of degree < p in each new amplitude. I looked for terms of these sizes with a square root or another dependence: none; every term of degree <= 2p+1 that is not a polynomial in the actions is <= rho_m^{M/2} by (c1).
4. *Higher terms of f.* f = lam t^p+c t^{p+1}+...: they enter in degree >= 2p+4. So they give terms with |gam| >= p+1 in d_n, or terms that contain also an old action; the latter change the coefficient of I_{n_0}^p itself, but only by a factor <= rho_{q-1}^{0.7} (they are part of Err, Err' in (c2), (c3)). Both are inside the error in (13.5). Tested numerically with c = 10 (Section 6, run A3). (The first version mentioned only the terms of the first kind.)
5. *Focusing or defocusing.* The sign of lam plays no role; the solutions are small.
6. *V = 0.* For V = 0, d >= 3 and p >= 1 small solutions disperse. No contradiction: such V form a null set, (G1) and (G2') fail.
7. *Non-analytic f, for example |u|^q with q not even.* Not claimed. (Then K would not be a power series in q, conj(q).)
8. *Constant f.* Excluded, and it must be: then the equation is linear, and the proof has no twist in tau. (The statement itself is trivially true there for almost every V.)

## 6. Computations (all my own; 1 core)

| Script | What | Result |
|---|---|---|
| a_constants.py | all inequalities between exponents of Section 13, for p = 1,...,60 | none fails; the smallest rooms are in the table of point 7 |
| b_lemmas.py | (13.2), (13.3) by exact expansion, p <= 4; Lemma 36(a), (b) for rough random functions, p <= 3; Lemma 36(d), p <= 6; Lemma 37; Lemma 23' with p = 3; (13.6) | exact equality; all ratios <= 1 (0.998 for 1/F, p = 1, so (b) is nearly sharp there); at most 0.33 of the bound; 15373 result monomials, no violation; 0.42 and 0.026; sp+g <= 2Sig in all cases |
| d_slope.py | slope of k.omega in one amplitude, p = 2 | vanishes inside the case (tau): Section 5, item 2 |
| c_scheme_p.cpp, .py | the scheme of the text itself (normal form, opening, KAM steps) for any p, f = lam t^p+c t^{p+1}, on chains of 6 sites (rings 3+3), 8 (4+4), 9 (3+3+3) or 10 sites (5+5), eps = 0.02 (0.005 in G2), with a resonant pair in every shell (eta_c(a)^2 about 0.54/0.46; 0.64/0.36 in G2), all modes opened. The torus is then compared with a direct integration of the equation up to t = 3000, and in A1, A2, P1, P3t the p-th divided differences of all 6 frequencies in all 6 amplitudes are formed | next table |
| e_truncation.py | one oscillator with a small constant force: error of the frequency if (rho+y)^{1/2} is expanded up to y^2, y^3, y^4 | explains the error of G1 (below) |
| f_removed_terms.py | data of C1: exact contribution of the monomials 𝒜_2 of (c3), after the rotation, to the coefficients C_{nn_0} | largest entry 1.930*10^{-4}; this is the whole deviation 1.93*10^{-4} that C1 and C1b show in Prop. 38(e) |

| Run | p, c | actions rho_n | error of the torus at t = 3000, worst mode, relative to rho_n^{1/2}; in brackets the same for the linear flow | largest difference between Delta^p omega_n/rho_{n_0}^p and lam(p+1-p delta)T^{(p)}_{nn_0}, over all n, n_0 |
|---|---|---|---|---|
| A1 | 2, 0 | 1.8*10^{-2} to 1.0*10^{-4} | 4.1*10^{-8} (0.93) | 2.3*10^{-3} (entries up to 1) |
| A2 | 2, 0 | 5.4*10^{-3} to 3.1*10^{-4} | 2.5*10^{-8} (0.1) | 2.0*10^{-4}; and 8.5*10^{-7} if T is formed with the exact eigenfunctions of H |
| A3 | 2, 10 | as A1 | 1.5*10^{-6} (1.1) | not computed |
| P1 | 1, 0 | 1.8*10^{-3} to 1.0*10^{-5} | 7.3*10^{-5} (1.9), truncation at degree 8 | 2.3*10^{-3} |
| P1b | 1, 0 | as P1 | 1.2*10^{-7} (1.9), truncation at degree 10 | not computed |
| P3 | 3, 0 | 5.4*10^{-2} to 9.4*10^{-4} | 9.4*10^{-7} (0.46) | not computed |
| P3t | 3, 0 | 1.8*10^{-2} to 1.0*10^{-3} | 1.1*10^{-9} (0.013) | 2.6*10^{-4}; and 2.7*10^{-5} with the exact eigenfunctions (rounding: rho^3 is about 10^{-9}) |
| B1, B1b, B1c, three rings, 9 modes | 2, 0 | 1.8*10^{-2} to 9.5*10^{-6} | B1: 1.1*10^{-5}; B1c, higher truncation: 3.3*10^{-9} (0.93) | not computed |
| G1, G1b, 10 modes (rings 5+5) | 2, 0 | ring 1: 4*10^{-2}, 5*10^{-2}; ring 2: about 10^{-10} | G1: 2.9*10^{-4}; G1b, one degree more in the actions: 9.0*10^{-6} (3.7) | below the rounding |
| G2, eps = 0.005 | 2, 0 | ring 1 as G1; ring 2: about 10^{-13} | 2.2*10^{-5} for the mode with g_n = 28.6 rho_n^{1/2}, at most 1.1*10^{-7} for all others (29) | below the rounding |
| C1, C1b, 8 modes (rings 4+4), a resonant pair in ring 1, 4 modes in the shell block | 2, 0 | 5.4*10^{-3} to 3.2*10^{-4} | C1: 2.4*10^{-5} for the pair of ring 1, at most 2.8*10^{-8} for the others; C1b, degree 10 instead of 8 in stage 1: 3.1*10^{-8} (0.2) | not computed |
| C1n = C1 without the normal form of stage 1 (control) | 2, 0 | as C1 | 2.0*10^{-9} (0.2) | not computed |

What the runs show:
- *The twist (13.5).* In A1, A2, P3t the terms of lower degree are visible: max_n |omega_n(tau_{n_0} = 2)-omega_n(tau_{n_0} = 1)|/rho_{n_0}^p is up to 5.5 in A1 and 4.7 in A2 for the resonant pair (3 would be the value without them), and 13.8 and 18.7 in P3t (7 without them). They disappear completely in the p-th divided difference. This is the main new mechanism of the proof, and it works for p = 2 and p = 3. (In the toy the rings are only 3 sites wide. So the psi_n of the text are eigenfunctions only up to a linear coupling of 6*10^{-4}; this explains the difference 2.0*10^{-4} in A2 and 2.6*10^{-4} in P3t. In the theorem this coupling is e^{-ell}.)
- *(c1).* At the end of stage 1 the terms of degree 3, 4, 5 with |l| <= 1 that are not functions of y and |z_a|^2 have norm <= 1.8*10^{-8} (A1); the terms that are such functions are present in degree 4 (1.8*10^{-7}). For p = 3 also in degree 6. In B1, B1b, B1c the statement is reproduced at the end of stage 2 (norm 3.1*10^{-6} in degree 3, 1.3*10^{-11} in degree 4), and stage 3 starts from it. In C1b (two modes wait for stage 2) the forbidden coefficients of degree 3, 4, 5 are <= 1.8*10^{-7}.
- *Control for (c1)-(c3).* C1n has the same data, but the normal form of stage 1 is left out. Then the forbidden coefficients are 1.5*10^{-5} in degree 3 and 1.1*10^{-3} in degree 5, and in degree 6 the monomials with k = 0, alpha != beta have coefficients up to 3.9*10^{-2} (3.1*10^{-8} in C1b). So the test is sensitive, and the normal form does what the text says. (The torus of C1n is correct too: in the toy the next actions are not small enough to make the normal form necessary.)
- *(c2), (c3).* Errors of the coefficients 1.8*10^{-5} and 6.0*10^{-6} in A1 (largest coefficients 4.7*10^{-3} and 0.33); in B1 at the end of stage 2: 4.9*10^{-7} and 0.
- *Prop. 38(e).* Exact in stage 1 (4*10^{-16}, also for p = 1, 3); in stage 2 the errors are <= 8*10^{-6} (A1), 2*10^{-8} (A2), 4*10^{-5} (P1), 7*10^{-7} (P3), 1.9*10^{-7} (B1); in stage 3 of B1, B1b, B1c 1.4*10^{-7} for n in S_2 (largest coefficient 1.2*10^{-4}) and <= 2*10^{-6} for new n. In C1, C1b the error is 1.93*10^{-4} (coefficients up to 1). This is exactly the term 𝒜_2: script f computes from the data of C1 what the removed monomials contribute after the rotation, and gets 1.930*10^{-4}; in C1n, where nothing was removed, the error is 1.8*10^{-7}. The contribution is proportional to the small entries of eta, here up to 1.7*10^{-2}, in the theorem <= e^{-ell_m}. So the proof of (e) names the right error term.
- *Prop. 38(b').* No term of degree <= 2p+1 contains a new variable: exactly 0 in all runs and stages.
- *Higher terms of f* (A3): the identities stay; the new terms appear only in the errors, for example 1.1*10^{-3} in (c3) and 1.36*10^{-3} in Prop. 38(e). They come from the terms of degree 8 of the Hamiltonian that contain one old action rho_l; a calculation by hand, (c/4)*144*rho_l*psi_l(x)^2*0.54^2*0.46 with c = 10, rho_l = 1.8*10^{-2}, psi_l(x)^2 = 1.6*10^{-3}, gives 1.4*10^{-3} for the second number.
- *The next actions far below rho_m^{p+2}, as in the theorem* (G1b, G2). The torus exists, and (12.12) holds: in G2 one shell mode has the forced oscillation g_n = 28.6 rho_n^{1/2}, but its Fourier coefficient at its own frequency is rho_n^{1/2} up to 6*10^{-9}, and h_n <= 5*10^{-7} for it.
- *(12.12)* in all runs: |c_n/rho_n^{1/2}-1| <= 1.3*10^{-6}, h_n <= 5.6*10^{-4}.

*Where the errors come from.* From the truncation of the expansions, not from the scheme. I checked this in all runs with an error above 10^{-5}:
- P1: the error grows linearly in t, as an error of a frequency does; with the degree 10 instead of 8 it falls from 7.3*10^{-5} to 1.2*10^{-7}.
- C1: with the degree 10 instead of 8 in stage 1 it falls from 2.4*10^{-5} to 3.1*10^{-8}.
- G1: the frequencies of the resonant pair in ring 2 are wrong by 3*10^{-8} and 10^{-7}. The reason is that (rho_n+y_n)^{1/2} was expanded only up to y_n^3, while a linear coupling (in the theorem e^{-ell_m/2}, here not small) drives these modes with 1.6% of their amplitude; a model with one oscillator (script e) gives the error -5*10^{-8} for this. With one more power of y_n (G1b) the errors of the two modes fall from 1.0*10^{-4} and 2.9*10^{-4} to 6*10^{-8} and 3*10^{-7}.
- B1: with the degree 10 instead of 8 in the normal forms of the stages 1 and 2 (B1b) the errors of the two modes of stage 1 fall from 2.8*10^{-7} and 2.7*10^{-6} to 2.3*10^{-10} and 4.7*10^{-8}. The errors of the resonant pair of the first shell, 4.8*10^{-6} and 1.1*10^{-5}, fall only when also one more power of y_n is kept, as in G1. Then (B1c) the largest error of all nine modes is 3.3*10^{-9}.
- G2: the number 2.2*10^{-5} belongs to the mode whose forced oscillation is 28.6 times larger than rho_n^{1/2}; relative to its real amplitude it is 8*10^{-7}.

*What the runs do not show.* The theorem needs rho_{m+1} = rho_m^{A^beta} with A^beta >= 6*10^8, and ell_m much larger than R_m^beta. No computer can reach this. The runs test the algebra: which terms occur, their signs and coefficients, and that the composition of the transformations is right. They say nothing about the estimates for L >= L_0.

## 7. Fixes and remarks for the author

*Fixes:*
1. **Measurability.** The new |.|^* compares only parameters that differ in one coordinate. On an arbitrary set Pi a bound of |.|^* does not give joint continuity, and the argument of Section 12 ("Lipschitz functions, closed conditions") is gone. Say once (this is the formulation of `AUDIT8.md`, better than mine): on every admissible cell the eigenvalues and eigenvectors of the finite blocks are continuous; sums, products, inverses of functions bounded below, contour integrals and uniformly convergent series of continuous functions are continuous; so all coefficients and frequencies are continuous on Pi, the conditions |d| >= thr/W_k are relatively closed, and all parameter sets are Borel. This is needed for Lemma 36(d) and for Fubini.
2. **f(0) != 0.** Say: V_x+f(0) has the same density bound; the localization estimates do not change under a shift by a constant, so eps_0 is the same (Lemma 2 needs only 2d(1+4D_0)|eps|^{1/2} <= e^{-5}, without V_*); V_* is replaced by V_*+|f(0)| in the later constants. (The gauge transformation e^{-if(0)t} would shift all omega_n by f(0), and then the independence would need an argument. Adding f(0) to V needs none.)
3. **Dependence.** The null set of V depends on eps, f, beta; A on beta, p; L_0 on all of these. Prop. 41 needs R_{m+1}^C <= rho_m^{-1/p}, while the convention of 12.1 gives only rho_m^{-1/1000}; so for p > 1000 the convention must be changed to rho_m^{-1/(1000p)}. This is harmless.
4. **Presentation.** A list of changes to a text that is itself a list of changes to Section 11 cannot be refereed by a person. Write one proof for general p. It contains Theorem F (with J = 3000 in place of 1300) and replaces Remark 3 of 12.9.
5. **The fixes for Theorem F carry over** (AUDIT7-KAM.md, Section 7), above all "almost surely H_{B_m} and H_{Bh_m} have simple spectrum" before (P5) is applied to tuples of different indices.

*Remarks:*
6. In (13.6) one has sp+g <= 2Sig; this is clearer than the bound with 4Sig, and it shows that a factor e^{-2Sig} is left for the summation.
7. (Withdrawn. The first version asked for the estimate of P^{sm} with e^{sp}; it is not needed, see point 2, third item.)
8. Lemma 36(d) is a form of Pyartli's lemma (1969), a standard tool under Ruessmann's non-degeneracy condition. K. Rogers, "Sharp van der Corput estimates and minimal divided differences" (arXiv:math/0311013), proves it with divided differences; his proof works for a measurable set E and gives the better bound |E| <= (2^{2p-1}delta/c)^{1/p}. In KAM theory see also J. Xu, J. You, Q. Qiu, Math. Z. 226 (1997), 375-387, Lemma 2.1 (found by the other auditor). Cite them.
9. Tell the reader why |delta_q(a)|^* <= rho_q^{p-0.05} is needed for a in out_q (point 4, third item). It is easy to overlook.
10. The name 𝒜_i, E (energy, set in Lemma 36(d)), kap (max|k_n|, |X_D|, constants kap_i) and (13.2) (formula and section) have several meanings.
11. Small corrections of `AUDIT8.md` that I checked and support: in the proof of Prop. 38 "Lemma 28(b) (13.3)" means Section 13.3; put sp := 0 for a monomial without variables, and replace g by max(g,0) in (13.6), since the weight factor is 1 for w = 1; say in (c1) and Prop. 38(b) that monomials with |l| >= 2 are not restricted, also in the degrees 4,...,2p+1, and that they go to class (A).

## 8. Literature

Table with what I read: `audit8-kam/refs/LITERATURE-G.md`. Summary:
- *The class of equations.* Bourgain-Wang 2008; Geng-Sun-Wang, J. Math. Phys. 64 (2023) 032701 (fixed V, amplitudes as parameters); Geng-Sun-Wang, Potential Anal. (2026) (hopping eps_n with |eps_n| <= eps e^{-rho|n|}); Liu-Wang, arXiv:2201.00173 (d = 1, every disorder): all treat delta|u|^{2p}u for every integer p >= 1, with finitely many frequencies. So "every p" is the natural generality, and Theorem G has it for tori of full dimension.
- *Full dimension.* As for Theorem F (`audit7-kam/refs/LITERATURE-F.md`): the results that I could read have no hopping, or a linear part that is diagonal in given variables. Poeschel (1990) and Froehlich-Spencer-Wayne (1986) allow general short-range nonlinear couplings there; in this respect they are more general than Theorem G.
- *The most important open point* is the same as for Theorem F (AUDIT7-KAM.md, Section 8): Section 4.2 of Froehlich-Spencer-Wayne 1986. Yuan (arXiv:1212.4559) writes that their theorem "can also be applied to the discrete nonlinear Schroedinger equation with a random potential", with the operator -Delta+v; Aubry (arXiv:2212.05771) writes that they "conjecture" this; Bourgain (2006) states the theorem for eps = 0 and lists eps != 0 as open. If Section 4.2 contains a complete proof with hopping, then new in Theorem G are only the slower decay exp(-|x|^beta), beta < 1, the set of potentials (almost every V), and the proof.
- *The method* (p-th derivative or divided difference bounded below, measure delta^{1/p}) is the one of Pyartli and Ruessmann; its use for one amplitude at a time in infinitely many variables, together with the identity (13.2), is what is new here, as far as I can see.
- My searches today gave no theorem with full-dimensional tori at fixed hopping for any p. This is a statement about my search only.

## 9. What I could not check

- (P5), beyond the reading of its proof for AUDIT5E-KAM.md; it is needed here for every fixed length 2J+2, and it is stated for every fixed length.
- FSW 1986 Section 4.2 (no legal open copy found); pages 3 ff. of Cong-Liu-Zhang-Zhao 2026.
- The regime L >= L_0 by computation.

## 10. Verdict

**VALID WITH MINOR FIXES** (fixes 1-5 of Section 7). The result is conditional only on (P5), a theorem of this project, and on standard facts about localization for the identification with the eigenfunctions of H.

Three most serious issues: (1) dependence on (P5) for 2J+2 eigenvalues (48002 for p = 2) and on Sections 1 to 12, all of it checked only by AI agents, and the form of the text (changes of changes); (2) narrow scope: small hopping, extremely small solutions, existence only; (3) priority: FSW 1986 Section 4.2 and Cong-Liu-Zhang-Zhao 2026 must be read by a person before anything is said about novelty.

## 11. Comparison with `AUDIT8.md`; changes against my first version

I read `AUDIT8.md` (final version, file time 19:07, sha256 7e718f270508766e409f92b42c7c4b0741e2ed1c6266f7e369ee1661c9c8e9b0) completely, after my first verdict was sent. The other files AUDIT8-* I have not read.

*Agreement.*
- The verdict is the same (valid with minor fixes), and there is no contradiction in any step.
- The required changes are the same: measurability; the quantifiers of (P5) and what the constants and the null set depend on; one complete text for general p; the changes for Theorem F.
- Each of us read Section 12 line by line and found that the list of changes in Section 13 is complete.
- We found the same critical numbers separately: tuples of length 6002, 48002, 180002; r_f = rho_m^{60002} for p = 1; dichotomy 0.487 (p = 1), 1.23 (p = 2); class (E) 2279 >= 2220 (p = 1); second order in (13.5) 1.85 >= 1.8 (p = 1); sp+g <= 2Sig; rho_m^{246} for the coefficients of X_{2p+2} (p = 1).

*Different methods in the numerical tests.* He computed complete tori with five frequencies by an iteration that does not use the scheme (p = 2, 3, also f = t^2+3t^3, also strong hierarchies of the actions), tested the alternative (tau) of Prop. 40 for 186 vectors k, and carried out two stages of the scheme in polynomial algebra with two active waiting modes; there each step of the first normal form lowers the forbidden coefficients by the factor rho^p. I ran the scheme of the text itself to the end (normal form, opening, KAM steps), with up to three rings, compared the resulting torus with a direct integration of the equation, and formed the divided differences of the frequencies that the scheme gives. Both ways confirm (13.5), (c1)-(c3), Prop. 38(b') and (e).

*Taken over from him* (marked in the text): the formulation of fix 1 with continuity; in fix 2, that eps_0 does not contain V_*; remark 11; the reference Xu-You-Qiu. I also support his proposals to put remark 1 of 13.10 (why (c1) is needed) before the proof, and to state the sizes of the solutions. He gives, for d = 1 and beta = 1/2, a largest action of about 10^(-10^56), 10^(-10^65), 10^(-10^71) for p = 1, 2, 3. This fits my constants: A^beta >= 6.0*10^8 gives A >= 3.6*10^17, and with his L_0 >= 10^95 one gets R_1^{1/2} >= 10^56.

*His public sentence* has the same content as mine. It adds that the theorem "answers the question on almost-periodic solutions that Bourgain and Wang left open in 2008", for small hopping, and the last item of problem (b) of Bourgain (2006) for his equation (1.1). I can accept this too, with "to our knowledge" or after a person has read Section 4.2 of Froehlich-Spencer-Wayne 1986: the sentence is true also if an older answer exists, but readers will understand "first".

*A limit of both audits.* Each of us has also audited the earlier sections of the same author, so a common blind spot is possible. I agree with him that a blind reconstruction of Prop. 38 and Lemma 39 by somebody who has not seen the text would be the most useful next test.

*Changes against the first version* (the verdict, the fixes 1 to 5 and the public sentence did not change):
1. Corrected: Section 5, item 4. Higher terms of f also enter together with old actions.
2. Corrected: P^{sm} is not needed with e^{sp} (point 2, third item); remark 7 is withdrawn. I found this when I read Section 13 a fourth time.
3. Better formulated: fixes 1 and 2, remark 8. New: remark 11.
4. New in Section 6: the runs P1b, P3t, B1 (with B1b, B1c), G1, G1b, G2, C1, C1b, C1n; the comparison of A2 with the exact eigenfunctions of H; the scripts e and f; the explanation of all errors above 10^{-5}. No run contradicts the text.
