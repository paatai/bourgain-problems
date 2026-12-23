# P218, note (scout-dispersive, 22 December 2026)

Problem (Bourgain-Wang, JEMS 10 (2008), arXiv:0805.4632, remarks before Section 2): almost-periodic solutions of the non-linear random Schroedinger equation on Z^d. Their text:
"For the random Schroedinger operator H = eps Delta + V (eps << 1), no Diophantine property of the eigenvalues seems to be known at present." and "In order to construct almost-periodic solutions, we will
need more informations on the spectrum of the linear operator H = eps Delta + V."

Target: the first of the two points at the level of non-resonance. Statement: for V with independent absolutely continuous site laws, almost surely the eigenvalues of H in l^2(Z^d) together with 1 are linearly
independent over Q; more precisely the squares |psi_j|^2 of the eigenfunctions of distinct eigenvalues are linearly independent. In finite volume this is trivial (a polynomial in V); the content is infinite volume.
Not aimed at: quantitative lower bounds (what KAM needs), the non-linear equation.

Plan:
 A-D. Rank one perturbation in the direction delta_x: for a.e. value of V_x a relation sum k_j f(E_j) in C (countable) forces sum k_j f'(E_j)|psi_j(x)|^2 = 0 (Aronszajn-Donoghue, Simon-Wolff spectral averaging, and a
      differentiation argument on a set of positive measure).
 E.   All sites x at once by Fubini; sum over x gives sum k_j f'(E_j) = 0.
 F.   Almost surely eigenfunctions vanish nowhere.
 G.   Box lemma: for a.e. V on a large box there are no solutions of the eigenvalue equations with a linear relation among the squares (semialgebraic dimension count, transcendence degree).

UPDATE 10:51-10:58 UTC: Steps A-E are replaced by one lemma (Lemma 1 of CONSTRUCTOR.md: eigenvectors depend continuously on m parameters on a compact set of positive measure; the eigenvalue map is bi-Lipschitz there). It gives the stronger
statement: for every null set B of R^m, almost surely no m-tuple of distinct eigenvalues lies in B. Hence every finite set of eigenvalues is a Diophantine vector, almost surely.

CORRECTIONS TO CONSTRUCTOR.md (the file is frozen since 10:58 UTC; SHA-256 56fdfac1...). Written 11:31 UTC, 22 December 2026.
 1. Place: Section 5, list of sources, and the sentence "No statement like (b) for m >= 3 ... was found". Missing: W. De Roeck, F. Huveneers, O. A. Prosniak, Comm. Math. Phys. 406 (2025) 155, doi 10.1007/s00220-025-05336-z (REFEREED), arXiv:2308.11243,
    Theorem 5: for the disordered chain (d = 1), nu_k^2 the eigenvalues of the random Schroedinger operator on the interval I, m even, signs s_k: P( min |s_1 nu_{k_1}+...+s_m nu_{k_m}| <= eps ) <= C_m |I|^m eps^{1/(2m(m+1))}. This is a quantitative
    statement about m eigenvalues for general even m, in finite volume. It concerns the square roots nu_k, not the eigenvalues nu_k^2; the authors write (Section 1.4) that their technique "relies crucially on the fact that the above denominator contains nu_k
    instead of nu_k^2". So Theorem 1 of CONSTRUCTOR.md is not contained in it, but it must be cited, and the sentence on what was known for m >= 3 must be read with this exception.
 2. Place: Section 4, proof of (c). There is a second proof without measurable selection (joint spectral averaging formula, Lemma 1 of CONSTRUCTOR2.md): E sum over distinct eigenvalue tuples |det(|psi_j(y_k)|^2)| 1_B(E_1,...,E_m) <= m^m rho^m |B| for bounded
    densities. With (b) this gives (c) for bounded densities at once (and for general absolutely continuous laws after a truncation of the densities).

CORRECTIONS AFTER THE AUDIT OF CONSTRUCTOR.md (AUDIT.md, round 1: VALID WITH MINOR FIXES). Written 12:10 UTC, 22 December 2026. CONSTRUCTOR.md stays frozen until the coordinator releases it; the replacement texts are ready here. Line numbers are those of the frozen file.
 M1 (scope). Line 14: replace "This note answers the qualitative part of these questions, for every d, ..." by "This note proves, for every d, every eps != 0 and without any assumption of localization, that with probability one every finite set of distinct eigenvalues is Diophantine. The constants depend on V and on the set and are not estimated here (see
    CONSTRUCTOR2.md for the quantitative version). The remark of Bourgain and Wang on the KAM method is not changed by this, and their spectral separation property (1.17), which needs lower bounds, is not addressed." Lines 157-158, "What this settles": replace by "With probability one every finite set of distinct eigenvalues of H is Diophantine
    (every tau > m-1), in infinite volume. The word 'distinct' in the sentence of Fishman-Krivolapov-Soffer, in infinite volume; 'how to quantify this' is not settled here." Delete Aizenman-Warzel from this paragraph: they ask in finite volume, where distinctness without control of alpha is trivial (lines 36-38).
 M2 (literature, lines 136-155). Add: W. Liu, W.-M. Wang, Comm. Math. Phys. 405 (2024) 272 (REFEREED), arXiv:2201.00173, Theorem 3.5 (read): d = 1, eps = -1 (arbitrary disorder), b sites beta_k with 10L <= |beta_k| <= L^3 and mutual distances >= 10L; with probability >= 1-epsilon, for the eigenvalues omega_k with centres within L of beta_k and for
    delta <= delta_0: |n.omega + mu_j| >= 2 delta^{1/8} for all |n|, |j| <= exp(|log delta|^{3/4}) except (n,j) = (-e_k, alpha_k). So an explicit non-resonance bound for special tuples is known since 2024. New here: all finite tuples, probability one, every d and eps. De Roeck-Huveneers-Prosniak, Theorem 5 (see point 1 above; the theorem allows integer
    coefficients sigma_k, 0 < |sigma_k| <= m, with m even, not only signs). Aizenman-Warzel 2009, Lemma 3.2: the finite-volume quantitative form of Lemma 1 for rank-one perturbations, with the same determinant; it must be credited at Lemma 1. Simon 1994, Theorem 1: the proof of (a) is his. arXiv:0809.0121: see M4. Almost sure non-resonance for
    discrete spectrum on an interval: Bambusi-Grebert, Duke 135 (2006), Theorem 3.17; Bernier-Grebert, J. Ec. polytech. Math. 9 (2022), Proposition 1.12; Dong-Jian-Yuan, arXiv:2609.22808 (preprint), Theorems 3.3 and 3.4 (these three as quoted by the auditor; I read only the last one).
    Novelty sentence: "We found no earlier proof of (b), of (c) for m >= 2 or of Corollary 2. For special tuples see Liu-Wang, Theorem 3.5. For d = 1 the preprint arXiv:0809.0121 claims a stronger statement; its proof is incomplete. Lemma 1 for several rank-one parameters in finite volume is Aizenman-Warzel, Lemma 3.2. The proof of (a) is Simon's."
 M3 (Klopp, line 142 and Section 6): Lemma 2.4 (1): all d, |E_j-E_k| > 2d; (2): d = 1, two fixed energies, outside an event of small probability; Lemma 2.10: d = 1, E-E' outside a fixed null set. The splitting of the chain into the sites with psi_1 = psi_2 and with psi_1 = -psi_2 (Section 6) is his.
 M4 (quotations). Line 11: "should typically be distinguishable". Lines 140-141: the reasons why arXiv:0809.0121 is incomplete are: the Minami estimate for close energies is used for energies with equal Lyapunov exponents, but gamma(E) = gamma(-E) for symmetric laws; the number of domains in the last integral is not controlled; analyticity of the density of
    states is taken for granted.
 M5 (line 160): "(c) is false for some singular laws: d = 1, V_x in {a,b} with |b-a| large; the density of states measure is singular (Martinelli-Micheli), so it is carried by a fixed null set B, and almost surely all eigenvalues lie in B."
 M6 (lines 161-162): "the linear independence of the vectors (<psi_j,W_k psi_j>)_k, j = 1,...,m".    M7: line 78 "non-zero at every site"; "measurable" refers to the completed measure.
 M8 (after Theorem 1): "(b) is trivial if sum kap_j != 0 (sum over x gives sum kap_j = 0). The case sum kap_j = 0 is the one that matters for the non-linear equation."

CORRECTIONS TO CONSTRUCTOR2.md and CONSTRUCTOR3.md (both frozen). Written 12:10 UTC.
 C1. Place: CONSTRUCTOR2.md, Section 7, sources; CONSTRUCTOR3.md, Section 7. Missing: Liu-Wang, Theorem 3.5 (text in M2). It is a quantitative non-resonance bound at fixed hopping, d = 1, for tuples with b tangential eigenvalues in prescribed separated positions and one or no further eigenvalue, with probability >= 1-epsilon. It does not contain Theorem B (iii):
     there all m-tuples are treated at once, with probability one, in the localized regime of every dimension. Two free eigenvalues (n.omega + mu_j - mu_j') occur in Liu-Wang only through the counting statement (5). Theorem C needs all combinations with r plus and r minus signs, so it does not follow from Liu-Wang. Liu-Wang must also be named in Section 0 of
     CONSTRUCTOR3.md as a result beyond the atomic limit for special (quasi-periodic) solutions.
 C2. Place: CONSTRUCTOR2.md, Section 1. Aizenman-Warzel, Lemma 3.2, is credited there (finite volume); nothing to change.

IDEA FOR EXACT ALMOST-PERIODIC SOLUTIONS (P218 itself). Written 12:26 UTC, 22 December 2026. Plan only, NOT a proof; to be worked out after the paper.
Target statement: V_x i.i.d. with bounded density of compact support, p >= 1. There is eps_0 > 0 such that for 0 < |eps| <= eps_0, for almost every V and every lam != 0, i u_t = (eps Delta+V)u + lam|u|^{2p}u has solutions that are almost periodic in t with values in l^2(Z^d), exponentially localized, with infinitely many rationally independent frequencies.
Parameters: V is fixed (almost every V). The only parameters are the amplitudes y_s of infinitely many excited modes. All other modes are normal modes with amplitude 0 (lower-dimensional elliptic torus with infinitely many angles).
 1. GOOD SITES. For small eps there are almost surely infinitely many eigenfunctions with psi_s(x_s)^2 >= 1-theta, theta = theta(p) small. Proof: for the eigenvalue E_n, psi_n(0)^{-2} = 1+F(E_n), F(E) = eps^2 lim_{k->0}||(H'-E-ik)^{-1}chi||^2, H' = H with the site 0 removed, chi = sum_{|e|_1=1}delta_e. Fractional moments: E F(E)^{s/2} <= C eps^s. Spectral averaging in V_0:
    the expected mass of the spectral measure of delta_0 in {F > theta} is <= rho E|{E : F(E) > theta}| <= C theta^{-s/2}eps^s -> 0. So P(there is n with psi_n(0)^2 >= 1-theta) > 0; ergodicity gives infinitely many sites. For n != s: sum_x psi_s^2psi_n^2 <= 2 theta, since sum_n psi_n(x_s)^2 = 1. The excited set S is a very sparse set of good sites.
 2. TWIST. After the Birkhoff normal form of order J (Proposition 5 of CONSTRUCTOR3.md, with Hamiltonians instead of vector fields) the integrable part is Z(I). d omega_s/d y_s is about lam p y_s^{p-1}, the off-diagonal terms are exponentially small in the distance of the sites, and d Omega_n/d y_s <= C theta lam y_s^{p-1}. So for every k != 0 and |l| <= 2 the derivative of
    k.omega+l.Omega in the direction y_j, |k_j| = max|k|, is at least (1/2) d omega_j/d y_j: all second Melnikov conditions with k != 0 are transversal. For k = 0 they are property (P4). This is where the good sites are needed: 2c_{sn} = k c_{ss} (c_{sn} = sum psi_s^2psi_n^2) would destroy the transversality.
 3. SMOOTHING. In the weighted space with weight e^{a|x|}, a small, the remainder R of the normal form of order J maps the ball into the space with weight e^{(a+kap)|x|}, kap about 2Ja (each of the 2J+3 factors carries the weight). Amplitudes y_s = eta^2e^{-2a|x_s|}. So relative to the amplitude at the site s the error is y_s^J, but the divisors are only y_s^{p}.(counting factor).
    The polynomial loss <x_n>^{-tau} of (P4) is absorbed by e^{-kap|x|}.
 4. KAM ITERATION on open sets of the phase space (Arnold's scheme, as in P141/CONSTRUCTOR.md, Section 5), finite-dimensional at every step: at step nu only the modes with |x_n| <= L_nu = (100/kap)log(1/eps_nu) are used. Active modes s in S, |x_s| <= L_nu, in action-angle variables on Y_nu; inactive s in S in Cartesian coordinates in discs of radius 2 y_s^{1/2};
    normal modes in a ball of radius r_nu -> 0. Homological equation for the terms of order <= 2 in the normal modes, order by order (order 0, then 1, then 2, because of the dependence of Omega on y). Divisors >= gamma_nu = min_{active}y_s^p.2^{-nu}/(number of conditions) >= eps_nu^{1/50} if J is large. The part of P that contains a mode beyond L_nu is <= eps_nu^2
    in a norm whose weight W_nu(x) loses 3log(1/eps_nu) for |x| >= L_nu/2; the total loss at x is <= kap|x|/4 (geometric series).
 5. MEASURE: the frequency corrections are extended by Lipschitz cut-offs in y, so k.omega_nu+l.Omega_nu stays monotone in y_j on the whole interval; relative measure of the excluded actions <= 2^{-nu}.small. So a set of actions of positive (almost full) measure in prod_s[y_s^0,2y_s^0] survives.
 6. LIMIT: tori T^S -> l^1_w, continuous, linear flow with frequencies omega_s(y), rationally independent; every torus carries almost-periodic solutions with all modes in S excited.
Points that need care: the vector field norm (relative at the sites of S), the high order part P^{>=3} in the normal modes under the iteration, activation of a mode s (Cartesian -> action-angle), Lipschitz dependence of the normal frequencies.
For d = 1 and arbitrary eps, step 1 fails; one would need: almost surely 2c_{sn} is not an integer multiple of c_{ss}.

## Draft of the paper (stopped 12:40 UTC, 22 December 2026)

paper-draft/ holds four LaTeX pieces, in this order: s0_head.tex (preamble, title, abstract), s1_intro.tex (introduction with all statements, credits and quotations; quotations compared with the arXiv sources), s2_as.tex (complete proof of Theorem 1 and Corollary 2), s3_quant.tex (joint spectral averaging, Lemma 2 and Lemma 3 of CONSTRUCTOR2.md).
Not written: the proofs of Theorems A and B (Sections 4 to 6 of CONSTRUCTOR2.md), Theorem C (CONSTRUCTOR3.md), Provenance, bibliography. Not compiled.
Changes against the frozen files: (1) Theorem 1(c) uses the Lipschitz argument of BLIND.md in the place of measurable selection and Lusin's theorem; (2) Theorem 1(b) uses algebraic independence of the numbers V_x/eps over Q as in BLIND.md, with the two-site formula (3.8) of CONSTRUCTOR2.md, which is stated once (lem:two, lem:alg) and used in both proofs;
(3) joint averaging in finite volume is cited from Aizenman-Warzel, Lemma 3.2 (constant m!), and extended to signed measures and to Z^d. Labels: thm:as, cor:dioph, thm:finite, thm:infinite, thm:nls, lem:null, lem:two, lem:alg, prop:indep, lem:avg, lem:nb, lem:cube.

## Comparison of CONSTRUCTOR4.md with the two reconstructions BLIND4.md (A) and BLIND4-B.md (B). Written 14:47 UTC, 22 December 2026

I read A and B completely (first between 14:35 and 14:41 UTC, the places below a second time at 14:46 UTC). "D" is CONSTRUCTOR4.md. Result: no contradiction, and no point at which A or B needs something that D uses without saying it. A and B prove a slightly weaker statement (theta and a not explicit, no rates in the statement; B has the measure bound C delta^{2p} too). I did not audit A and B; I compared.

Structure. All three: one Birkhoff normal form of a fixed high order for all modes at once (the only place where (P4) is used), then a KAM iteration with the amplitudes as parameters, normal modes with a Hermitian matrix that is not diagonalized, no condition for k = 0.
 D: finitely many modes in every step, sup norms, y itself is the action variable (Arnold's scheme, tori y = const). A: finitely many modes, parameters zeta and separate small actions J, Euclidean norms. B: all modes in every step, a norm with the weight e^{rho_2(reach-N_nu)_+}, parameters y and small actions I.
 Orders: D uses r <= 999p+1, A r <= 50p+15, B r <= 1250p. Rates: a = mu/(32(10^6p+1)), mu/(128(M^2+p)) with M = 50p+15, mu/(20000p).

1. Rates under brackets. Same argument in D (Lemma 1 (ii) of CONSTRUCTOR3.md, Proposition 4), A (Lemma 1 (b)), B (Lemma 3.1 (b)): both kernels contain the contracted mode, so diam(product) <= sum of the diameters; the sum over the contracted mode costs an arbitrarily small part of the rate and a power of the reach; finitely many brackets. D keeps b >= mu/2, B > mu/2, A > mu/4.
 B sums the Lie series to infinity and controls the factorials (Prop. 3.3 (beta)); A and D stop with Taylor's formula with integral remainder, so no growing constants occur.
2. Locality of the remainder ((2.7) of D). D: |d_kR(v)| <= C||v||^{2M-1}e^{-kap|x_k|}, stable under the flows because D Phi is in the matrix algebra with weight e^{mu|x-y|/4}; then R(Pi'v)-R(Pi v) is an integral over far components. A (Prop. 1 (ii)): compares the flow from q with the flow from Pi_Lq in a norm with the weight e^{-(beta/4)(L-|x|)_+} and Gronwall. B (Lemma 3.2 (c)): the weight e^{rho_2 reach} is carried through every bracket.
 Same conclusion, e^{-(const)aML} with M large. In D and A the remainder at distance L_nu is always compared with the ORIGINAL normal form, so no locality has to be followed through the iteration. The transposed matrix in D (derivatives transform with D Phi^T) is needed and is stated.
3. Twist. Same: diagonal term p|lam|(1-theta)^{p+1}eta_j^{p-1}, the sum over ALL other modes by completeness sum_n psi_n(x)^2 = 1 at most p(p+1)!3^p theta eta_j^{p-1}, the higher orders O(delta^{2p}) relative. In case (I) the same split |x-x_j| <= |x_j|/4 or not, and R_0(V,p) is used only here. D and A have the constants 3^p and (p+1)!.
 A needs the lemma with different base sets S^{(n)} for different n (Hessian rows at different base points), because of its frozen actions; D and B evaluate everything at the same finite set S_nu, so the Hessian is symmetric and one base point is enough.
4. Products of old frequencies with newly opened modes (Step 6 (b) of D). All three need that an excited mode that is new in a step is far from the old modes. D and B: S_nu = {|x_s| <= 2L_nu} against L_nu for the normal modes (B: Lemma 5.4, kind (2)). A: the actions with L_nu < |x_s| <= 2L_nu are frozen at y_s in Z (3.3), and (2.5) (alpha) gives e^{-(beta/2)(2L_nu-L_{nu+1})}. A calls the version without this "dead end (i)"; AUDIT4-KAM.md has the negative control.
 The other half of the claim in D (old modes n near the origin moved by more than beta_{nu+1}, but then far from the new normal modes; exponent 5/12(1-14 iota)+3/4 > 1.1) is A's X_j^{-2B}(X_j/X_nu)^{16J} <= X_nu^{-2B}. In B the point does not occur in this form: all normal modes are variables from the beginning, h(J) is transformed in every step, and the error of this is Lemma 5.4.
5. Measure. D: for two points of O_nu that differ in one coordinate, monotonicity of the ordered eigenvalues (Weyl); the exceptional set in this coordinate has small diameter; no extension of functions. A: Lipschitz extension from the closed set of admissible parameters on a line. B: cut-off functions on the whole product. The Lipschitz bound for points in different components is needed in all three (D: (4.2), for a distance >= rho/4 with the sup bound; A: the same case distinction, |t-t'| < h/2 or not; B: contained in the Lipschitz constant of the cut-off).
 Largest component |k_j| = max|k| in all three; eta_j^{-p} is beaten because j is excited only when eta_j^p >= (error)^{small power}.
6. Limit in infinitely many modes. D: convergence in the norm of X_a (Lipschitz constants of the maps), continuity in theta and the equation in X_{a/2}. A: coordinatewise convergence inside a ball of l_{2a}, which is compact in l_a; no estimate of D Psi_nu (its (4.5) bounds f o Psi-f for every bounded f). B: Schwarz lemma for the components, continuity in l^infinity_{a/2}. All three avoid the claim that theta -> V(theta) is continuous in the stronger norm (it could be false).
 Injectivity: D by the Lipschitz constant 1/2 of the angle component; A and B by uniqueness for (NLS) in l^2, density of the orbit and the closeness to the linear torus. The second way is shorter; both are right.
7. (P1) = |psi_n(x_n)|^2 >= c(1+|x_n|)^{-d-1} is not used in D after Section 1 either. In the paper it is no longer among the properties; the lower bound (2.2) occurs only in the proof of (P2) and (P3).
8. Case (F): C in |U_y(th)(x)| <= C delta e^{-a|x|} must depend on S (one mode s: C >= e^{a|x_s|}/2). Case (I): delta_0 and C do not depend on S (A: "C depends only on H, p, lam"; AUDIT4-KAM.md, Section 8, remark 6). See CHANGES4.md, note 9.

## Paper on the eigenvalues, version after the referee report. Written 15:46 UTC, 22 December 2026

Files. papers/p218-eigenvalues-anderson-model-nonresonance.tex, sha256 e76615bc22f1a0fbe57cf360640ec03d351cb680755d7289c55ad28b2cda7742;
papers/p218-eigenvalues-anderson-model-nonresonance.pdf, sha256 b364bbfc48417474d9ffe557bd305fba1174327d3a8c822d2bd366f8ed18666b, 35 pages;
P218/SHEET-TEXT.md, sha256 8ad766926b924a6d3c8208ef9877d7d01858546b7cbcacbc14dda781505b6e8e.
They replace the audited versions 841bbe76 (tex), eddb3726 (pdf) and bca374ab (sheet text).

Fixes. F1 to F12 of AUDIT-PAPER-EIGENVALUES.md are in the paper and S1 to S4 in the sheet text, all word for word (compared by script). No statement, proof, formula or number was changed otherwise; Theorem 5(iii) and Proposition 6 keep their numbers.
Source: all comments and the unused macros \diam, \tr, \ad are deleted; the text macros \ExactSolutions and \Companions are written out.
Compiled outside the repository: no overfull lines, no undefined references. All 35 pages and the sheet pages with new text were looked at.

Own changes of the writer after the audit; the referee has NOT seen them (all are wording, no mathematics):
 (1) Section 1.1, the three sentences on the companion papers before F10; (2) Section 1.7, new paragraph "Checks."; (3) Section 1.8, item (1); (4) Section 1.8, item (4), the sentence on the companion papers;
 (5) Provenance, Theorem 1: how the two proofs are combined, and that this was checked only in the last audit; (6) Provenance, Theorems 3 to 5: the form of Lemma 15 for all distances is named as a remark of the auditing agent;
 (7) Provenance, Theorem 7: the printed proof was checked by a second agent only in the last audit; (8) Provenance: a paragraph of its own on Proposition 6.
 In SHEET-TEXT.md only the notes for the coordinator (title line, Section 0) were changed beyond S1 to S4.


## Paper on the eigenvalues, credit to Liu and Wang corrected (after AUDIT6.md, Section 5). Written 15:58 UTC

- papers/p218-eigenvalues-anderson-model-nonresonance.tex  sha256 424d00b21ce1b92391212bec9bc6c1b6a0a929e656d021b9d97a46d73fdc3e7d
- papers/p218-eigenvalues-anderson-model-nonresonance.pdf  sha256 efb81470b5016df8fc369d30426e4567dda802b006d73764331b130774c26e30  (35 pages)
- P218/SHEET-TEXT.md  sha256 09812a38ad3c56966de0de25f68dd07b0c7e187323eeec37fdbd5344ded0f830

They replace e76615bc / b364bbfc / 8ad76692 of 15:45 UTC. Theorems, proofs, Provenance and all numbers are unchanged: the source is identical before Section 1.7, in Sections 1.8 and 1.9, and from Section 2 to the bibliography.

Read at the source: the accepted manuscript of Comm. Math. Phys. 405 (2024), 272 (par.nsf.gov, 10580475) and arXiv:2201.00173v1.
- Theorems 1.1, 2.5, 2.6 and 3.5 have the same numbers and in substance the same statements in both versions. All four are stated for d = 1.
- Section 7 (Theorem 7.1, Remark 16) is only in the published version. Theorem 7.1 is the existence theorem for every d, under A1 (localization, polynomial factor in the centre), A2 (Wegner), A3 (Minami). It does not state the lower bounds for |n.omega| and |n.omega+E| again. The authors write that the proof of Theorem 1.1 only uses A1-3, and they do not repeat it.
- Theorem 3.5(4) holds for all small delta at once: |n.omega+mu_j| >= 2 delta^(1/8) for |n|, |j| <= exp(|log delta|^(3/4)), apart from the trivial zeros. By (60) there the centre of the eigenfunction j is close to j.

Changed in the paper (Section 1.7 and bibliography only):
1. First paragraph: for [LW24] the published version is used.
2. "Small divisors": exact form of Theorem 3.5; new last sentences on d = 1 and on Section 7.
3. "Solutions for all times": Liu and Wang now with every d (Theorem 7.1, Remark 16). The old text said "for d = 1", which was wrong for the published version.
4. "New": one parenthesis, bounds for these combinations were known for special tuples ([LW24], [CS08]).
5. Bibliography: note on the arXiv version at [LW24]; new entry [GSW23] (only the abstract was read, and the text says so).

Changed in SHEET-TEXT.md: item (1) in (b), line 1, and note 6 in Section 0. Item (1) was compiled in a copy of the live sheet of 15:47 UTC.

Not seen by the referee yet: all of these changes. Only [LW24] was compared with its published version; the other papers are quoted by their arXiv numbering where it exists, as the paper says.


## Amplitude paper: small edits collected for the final round. Begun 16:03 UTC, continued 16:10 UTC. ALL MADE in the version of 16:37 UTC (PAPER-VERSION-AMPLITUDE.txt: C1, M1, M2, R3); the head of CONSTRUCTOR6.md at 16:39 UTC

- Section 1.3, "which was found independently and is simpler": AUDIT-PAPER-SMALL-HOPPING.md asks the other paper to say exactly what "independently" means (the agent had not seen our proof, but had received a short sketch of another strategy, which its proof does not follow). Use the same words here, as soon as the coordinator has confirmed them.
- Section 10.3, sentence before the proof of Lemma 19: "There is a second proof, which was found independently and needs neither ..." becomes "There are two other proofs, see the section Provenance. One of them needs neither ..." (since 16:01 UTC there are two: BLIND8.md, BLIND8-B.md).
- Lemma 19, Step 5, after the definition of B_+ (optional, helps the reader; answer to the question on the second bad event, see CHANGES6.md): "Both conditions describe a resonance with the outside. If we extend $u$ by the equation to $\{0,1,\dots\}$, then $(1-c_Nm_+)u(N)=a_Nu(0)$ as in \eqref{eq:match}. So $1-c_Nm_+=0$ means that $u(0)=0$, that is, $u$ is an eigenfunction of the operator on the half-line $\{1,2,\dots\}$, and it does not grow from $N$ towards $0$. The second condition means that most of the mass of $u$ is far to the right of $N$."
- Comment "% GATE: the whole Section 10 (arbitrary disorder) depends on a separate audit." at the head of Section 10: the audit is final; delete. All GATE comments: check at the end.
- CONSTRUCTOR6.md, head: name BLIND8-B.md next to BLIND8.md (text only; then new sha256 in CHANGES6.md).


## Eigenvalue paper: final version, 16:37 UTC (replaces the version of 15:57 UTC)

| File | sha256 |
|---|---|
| papers/p218-eigenvalues-anderson-model-nonresonance.tex | 96a799ddfda5b9d94191cc60b082a4f101e938f304d6e79d2ae411ac96d1e842 |
| papers/p218-eigenvalues-anderson-model-nonresonance.pdf (36 pages) | ee5a80c303c3e7533827a6e9666ab5d5bcd4c38aba0ee417500fd27f5a6ddfca |
| P218/SHEET-TEXT.md | 67650c40b9841631e2dde6fe00c379eac10e148ca82d0a57f11a8c0c1de664bb |

Compared with 424d00b2 (paper) and 09812a38 (sheet text). Sections 2 to 8 and the abstract are identical to 424d00b2. All theorem numbers and all other label numbers are unchanged.

Changed in the paper:
- F13, F14, the parenthesis in "New", and the new items [Ch12], [Ch22], [KN13], word for word as in AUDIT-PAPER-EIGENVALUES.md, with one addition: [Ch12] says that the longer arXiv version has another title, and names version 4 (1005.3387v4), because "Theorem 1" is its numbering.
- F15 (optional), Section 1.1, word for word. Because of it one more place had to change, Section 1.8 (4): "only the second one uses bounds of this kind" is now "of these two only [CP2] uses bounds of this kind".
- O3 (optional, in the report since 16:33 UTC), Section 1.7 and the new item [CS09], word for word.
- Provenance, end of the first paragraph: "Several of these agents use the same AI model, so common errors are possible."

The cited places in [KN13], [Ch12] (journal version and arXiv version), [Ch22] and [CS09] were read before they were entered.

Changed in SHEET-TEXT.md:
- S5 and S6, word for word, with one addition in S6: "where \(\rho\) is the density of the \(V_x\)".
- Item (1) of (b), two places: "(the arXiv version 2201.00173v1 treats only \(d=1\), the published version every \(d\), see below)", and at the end "These theorems are stated for \(d=1\), but they are a part of the proof of the main theorem there, ..., and by Section 7 of the published version (Theorem 7.1) this proof works for every \(d\), if ...".
- 36 pages in (a) and in note 5; line 1, head, notes 6 and 7.

Not seen by the referee yet: the addition in [Ch12], the sentence in Section 1.8 (4), the Provenance sentence, the addition in S6, and the two places in item (1).


## Eigenvalue paper: final version, 16:43 UTC (replaces the version of 16:37 UTC)

| File | sha256 |
|---|---|
| papers/p218-eigenvalues-anderson-model-nonresonance.tex | bf9d1e5124c5416f6cd618605ad7676c27f04a588fe1894734fbc2d14bbddd08 |
| papers/p218-eigenvalues-anderson-model-nonresonance.pdf (36 pages) | b4027c8249fedefad68b2c5938563a0ccb622fedba3df02699607de3d195d1ff |
| P218/SHEET-TEXT.md | 81a7425db5c4379642a48e97f1ebd4fbb00a5ec8d8cf6709b0c69e21c840b351 |

All statements of theorems, propositions and lemmas, all proofs (Sections 2 to 8), the abstract and all numbers are identical to 424d00b2. The entry of 16:37 UTC describes the other changes. New since then:

- Section 1.3, after the definition of an l-regular set: "Examples are all cubes of side at least l, all rings {x in Z^d : R/2 < |x| <= R} with R >= 2l, and all unions of l-regular sets", with the reason in one sentence. After Theorem 4: L_0 and the constants "do not depend on the set Lambda, which need not be connected; for example, they are the same for all rings {R/2 < |x| <= R} with R >= 2L_0". Reason: Theorem 4(iii) is used as a black box in CONSTRUCTOR5-section11-density-one.md, fact (P5). I went through the proof of Theorem 4 again for this: it uses only the cubes Q_x in Lambda, distances inside such a cube, and |Lambda|.
  For the sets there (R_m = 2^mL): B_1 and B_1 u B_2 are cubes; B_m is the ring with R = R_m, m >= 2; B_(m-1) u B_m is a union of two such sets. So L >= L_0 is enough. The words "for every cube or cubic annulus" in (P5) need this restriction: side or thickness at least L_0.
- Section 1.7, "Small divisors", two conditions made exact. (1) [CS08, Theorem 2]: "in boxes Lambda_j that are not all close to each other" is now "if one of the boxes Lambda_j is far from both boxes with the other sign"; this is equivalent to the hypothesis of the theorem. The old words say too much: boxes near a, b against boxes near a, b, with a far from b, are not all close to each other, but the theorem does not cover them. (2) O3: the words "if the two groups of boxes are ``separable'' [CS09, Definition 1.2]" are added, because [CS09] claims the extension to n particles only for such boxes.
- SHEET-TEXT.md, S5: the same correction, "for eigenvalues of finite boxes, if one of the boxes is far from all the boxes with the other sign". Notes 5 and 7.

So O3 and S5 are not word for word any more; each has one change. Not seen by the referee yet: the changes of this entry and those named at the end of the entry of 16:37 UTC.
