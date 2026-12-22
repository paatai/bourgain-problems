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
