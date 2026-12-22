# ADDENDA to P178-P181-EXT/CONSTRUCTOR.md (state 8a6fdcd1..., frozen as audit/CONSTRUCTOR-frozen-1835.md)

The frozen text is not changed. This file lists the places in which the second paper (work file `p181-ginzburg-landau-minimizers-all-dimensions.tex`, "paper 2") differs from the frozen text.
Times are UTC, system clock. Numbers such as (6.3) are the numbers of paper 2. The statements of Theorems 1 and 2 are the same as in the frozen text.
State: items E1-E4 and E8 are proofs that no auditor has seen yet. The other items are wording, credit, or remarks.

Correspondence: Theorem B -> Theorem 3.5; Proposition 1 -> Propositions 3.4, 3.6; Lemma 6 -> 4.1; Lemma 7 -> 4.2; (2.1) -> (4.4); Lemma 8 -> 4.3; Theorem C -> Theorem 5.1; Lemma 10 -> Proposition 6.2; Lemma 11 -> 6.3; Theorem D -> Theorem 7.1;
(3.1), (3.2) -> Proposition 8.1; Theorem 1, 2 -> Section 8.

## E1 (22 December 2026, 19:26). Lemma 10 has a new proof (Section 6)

Lemma 6.1 (version of [BBO, Theorem 3]). N >= 3, eps <= 1/2, u a solution in B_2, |u| <= 1, EE = E_eps(u;B_2), P = int_{B_2} V <= 1. Then E_eps(u;B_dl) <= C ( dl^N EE + P^{1/3}(EE+1) ) for 0 < dl <= 1/2.
Proof in five lines. be = P^{1/6}/4; u' = f(|u|)u with f(t) = 1/t for t >= 1-be, f = 1 for t <= 1-2be; j' = u' ^ grad u'. |j'-j| <= 12 be |grad u|. om = d j' = 0 where |u| >= 1-be; elsewhere |om| <= C eps^{-2} <= C be^{-2} V.
Poincare's formula with the mean over the base point y in B_1: j' = grad phi + b, |b(x)| <= C int_{B_1} |om(z)| |x-z|^{1-N} dz. So int |b|^2 <= C int int |om(z)||om(z')||z-z'|^{2-N} <= C be^{-4} P EE, because int V(z')|z-z'|^{2-N}dz' <= C EE by monotonicity.
F = j'-j-b has int |F|^2 <= C(be^2 + be^{-4}P) EE <= C P^{1/3} EE; j = grad H + grad phi_1 - F, H harmonic, |grad phi_1|_2 <= |F|_2. The modulus: test the equation of zeta with eta^2 zeta, and split at zeta = P^{1/3}.
Proposition 6.2 (= Lemma 10 with the exponent 3N/2 in place of C_7): in B_{2r}(x), r = 2^i eps, P := r^{2-N} int V, EE <= C i^2, dl = dl_1 i^{-1/2}: clearing-out gives c i <= Theta(x,dl r) <= C dl_1^2 i + C dl_1^{2-N} i^{1+N/2} P^{1/3}. N = 2 is trivial.
Reason: audit A, E7: the result is close to [BBO, Theorem 3], so the paper gives credit and this shorter proof. No L^q theory, no Calderon-Zygmund.

## E2 (19:26). Theorem C: two simplifications (Section 5)

(a) The case of small energy is now E <= c_1 k (c_1 = 2^{-N} eta_0), and it needs only clearing-out, (Off) and the elementary estimate (2.5): if zeta <= s <= 1/2 in B_r, then int_{B_{r/2}} V <= (s + C eps^2/r^2) E(B_r). [BOS, Theorem 1.1] is not used any more (audit A, E6).
(b) Only the radii r_i = 4^{-i-1} eps^{1/8} are used, the good radius comes from a telescoping sum of log( Theta(x,4r_i)/Theta(x,r_i) ), and (2.8) int_{B_r} V <= C r^{N-2}( Theta(x,2r) - Theta(x,r) ). The covering is elementary (finitely many radii: take the largest balls first), no Besicovitch theorem.
(c) (ii) of Theorem C is the Muckenhoupt-Wheeden inequality in L^2, as before, but with cubes in place of the index shift, so the sum starts at i = 0.

## E3 (19:26). Proposition 1 in a form with a general comparison map (Section 3)

Proposition 3.4: for every admissible v_0 (trace g, locally Lipschitz, |v_0| <= 1) with ka := int_{d < sqrt eps} e(v_0)/log(2+d/eps):  E(u;{d < C_* eps}) <= C_3 ( k^{-100/99} E + ka )  and  int_G e(u)/log(2+d/eps) <= C_3 ( E/k + ka ).
Theorem B takes v_0 with ka <= CK; Proposition 1 takes another v_0 with ka <= C int_{d < sqrt eps}|grad w|^2 -> 0. So one mean value is used at a time.

## E4 (19:26). Theorem 2 (d), (ii) => (i), in a quantitative form

(8.8): Lam(g) <= 2 limsup int_G V_eps(u_eps). Proof: compare with u_{t eps}: e_eps(g) <= e_{t eps}(g) + (t^2-1) int V_{t eps}(u_{t eps}); iterate, divide by log(1/eps), t -> 1.

## E5 (19:26). The summand 1 in 1+norm(g)^2 can be omitted (Remark 8.2)

It is needed only for the set {|w| < 1/2} away from dG, and |{|w| < 1/2}| <= 4 int (1-|w|)^2 <= C int |grad w|^2 by Poincare's inequality, since 1-|w| is in H^1_0(G). Stated as a remark; Theorem 1 is not changed.

## E6 (19:26). (D3) is stated with the weight 1_{zeta >= s0/2}, and the far region uses (2.5) in place of [BOS, Prop. A.4]

## E7 (19:26). Remarks only: ranges of the exponents (9.1), weak L^2 (9.2), mean value of the potential (9.4), weak type form of the repulsion (Remark 5.3)

## E8 (19:26). The lower bounds of Theorem 2 (c), (d) for all N >= 3 and all G (Section 9.3, Proposition 9.1). After finding O1 of audit B

Statement. N >= 3, g in H^{1/2}(dG;S^1). Then e_eps(g)/log(1/eps) converges to Lam(g), and int_G |JU| >= Lam(g) for every U in H^1_g(G;R^2).
Hence (c) holds with Lam(g) in place of pi L_G(g), and in (d) the statements (i)-(iv) are equivalent to int |Ju_eps| -> 0, for all N >= 3 and all smooth bounded G.
Proof. All quotations are from Alberti-Baldo-Orlandi 2005 (k = 2, n = N-2 >= 1). Coarea formula (2.5): int_G |JU| = int_{R^2} mass(M_y(U)) dy. Proposition 5.3: all M_y(U), U in H^1_g, |y| < 1, are cobordant in the closure of G.
m(g) := smallest mass in this class. So int_G |JU| >= pi m(g). Corollary 5.6: e_eps(g)/log(1/eps) -> pi m(g) along subsequences of every sequence. So Lam(g) = pi m(g). QED
(Audit B proposed the same with Canevari-Orlandi 2021; the older paper is enough.) For a solid torus and smooth g of degree one on the meridians L_G(g), defined by T(g), is 0 and Lam(g) > 0, so the condition on dG in (c) cannot be dropped if one keeps L_G(g).
Consequence (19:27, after F5 of audit B): for N >= 3 it is enough to know (ii), (iii), (iv) or int |Ju_eps| -> 0 for ONE sequence eps_n -> 0. By (b) and (8.3) each of the first three gives int |Ju| -> 0 along the same sequence, and then Lam(g) = 0.

## E9 (19:26). Credit and wording after audits A and B

A: E1-E8 are in the text. B: F1 (the bound for p >= 4 inside is [BOS, (3.11)]; Remark 7.2 with the plane wave), F2 ([BOS, (3.12), (3.3)]), F3 ([BOS, Section 4]), F4 (dimension 2, also in the abstract), F5 (whole family eps -> 0; for N >= 3 one sequence is enough, see E8),
F8 (Pigati-Stern 2023, footnotes 2 and 3; I opened the text and compared). F6, F7, F9 are not needed in the new text.
One more credit that no audit asked for: if Lam(g) = 0, then the convergence in (d) on compact subsets of G follows already from [BOS, Theorem 1.1 and Proposition 1.3]. New are the convergence up to dG when e_eps(g) is unbounded, and the converse.

## E10 (19:53). The Jacobian as a fourth quantity in Theorem 2 (b) (Lemma 6.4, (7.3), (8.5) of v2)

Source: BLIND-LIM.md, Section 8.1 (N = 3); auditor B, Section 11.3 (all N >= 2). I checked the argument line by line against (4.6), the scaling and the inclusions of the balls before I entered it: with y_n in B_(11/16) and eps_n <= 1/(32n) the balls B_(8n eps_n)(y_n) lie in B_1.
Order of the quantifiers: K_1 and c_4 come from one contradiction argument with K_1 = n and c_4 = 1/n, so they depend only on N.

## E11 (19:53). An elementary lower bound for all N >= 2 and all G (Lemma 8.3 of v2)

Source: BLIND-LIM.md, Lemma 9. The paper proves it with its own Lemma 2.2, so the set is (abs(U) < 1/2) and the constant depends on N. With (b) it gives Theorem 2 (c), (d) without [ABO05], [MRV21] and [BBM04]. These are needed only for the sharp bound int abs(Ju_eps) >= Lambda(g) and for the statements with L_G(g).

## E12 (19:53). The sharp bound for N = 2 (Proposition 8.4 of v2)

Lambda(g) = pi abs(D), D = sum of the degrees on the components of dG, oriented as boundary of G; int_G U_(x1) ^ U_(x2) = pi D for all U in H^1_g. So E8 holds for all N >= 2.

## E13 (19:53). Exact identity for the potential ((9.1) of v2)

e_eps(g) - e_(eps_0)(g) = 2 int_eps^(eps_0) (int_G V_t(u_t)) dt/t. It replaces the iteration in E4. It is (8.5) of BLIND-LIM.md, here for all N >= 2. Consequences: liminf int V <= Lambda(g)/2 <= limsup int V, and the mean values of int V over log(1/eps) converge to Lambda(g)/2.
The existence of the limit of int V is not proved.

## E14 (19:53). What the checks cover (for labels and public sentences)

- Reconstructed by an agent that saw only the statement: the interior estimates for all N >= 2 (BLIND-N.md; one sentence of hint); Theorem 3.5 and Proposition 3.6 for all N >= 2 (BLIND-B2.md; no hint); Theorem 2 for N = 3 with three quantities in (b), and with L_G(g) and simply connected dG in (c), (d) (BLIND-LIM.md; no hint).
- Not reconstructed, audit only: Theorem 2 (b) with the fourth quantity, and (c), (d) in the form of v2 for N other than 3 or general G; Proposition 8.4; (9.1). Lemma 8.3 and Lemma 6.4 come from BLIND-LIM.md itself, so BLIND-LIM.md is their source and not an independent check of them.
- The three agents had already reconstructed Theorems B, C and D for N = 3.

## E15 (20:27). N = 2: the potential energy converges (Section 9.4 of v3)

If N = 2 and g is in H^(1/2)(dG;S^1), then int_G V_eps(u_eps) -> Lambda(g)/2 = pi abs(D)/2 as eps -> 0. This was found by both auditors of paper 2 (B-W1, C-W3), independently of each other.
Proof. By [MRV21, Theorem 7.3 (vi)] e_eps(g)-Lambda(g)log(1/eps) has a limit along a subsequence of every sequence, and the limit W_min does not depend on the sequence. So e_(lambda eps)(g)-e_eps(g) -> Lambda(g)log(1/lambda) for every lambda > 0. Since u_eps is a competitor for the parameter lambda eps, e_(lambda eps)(g)-e_eps(g) <= (lambda^(-2)-1)v(eps), v(eps) = int V_eps(u_eps). For lambda < 1 this bounds liminf v from below, for lambda > 1 it bounds limsup v from above, by the same number Lambda(g)log(1/lambda)/(lambda^(-2)-1), which tends to Lambda(g)/2 as lambda -> 1. QED
Known before for smooth g and star-shaped G: Lefter-Radulescu, Ann. IHP Anal. Non Lineaire 13 (1996) 171-184, Theorem 2: V_(eps_n)(u_(eps_n)) -> (pi/2) sum delta_(a_j) weakly* as measures on the closed domain (they generalize a result of Bethuel-Brezis-Helein to energies with a weight). So this is not to be called new.
The last sentence of E13 ("The existence of the limit of int V is not proved") now holds only for N >= 3. For every N: int V converges if and only if e_(lambda eps)(g)-e_eps(g) -> Lambda(g)log(1/lambda) for all lambda > 0.

## E16 (20:27). Two sentences of v2 that were false as printed (corrected in v3)

- Section 9.5: the inequalities (8.3) do not hold for all solutions with abs(u) <= 1; one needs abs(u) = 1 on dG. Counterexample of auditor C: tanh(x_1/(sqrt 2 eps)) in a ball in which it is larger than 0.6. The paper uses (8.3) only for u_eps, with abs(u_eps) = 1 on dG, so no proof is affected.
- End of Section 1.2 and Section 9.3: "Lambda(g) cannot be replaced by a multiple of L_G(g)" is false for the shell 1 < abs(x) < 2. Now: "in general".

## E17 (20:27). Credits that were missing in v2

- Pigati-Stern, Ars Inveniendi Analytica (2023), Paper 3, Theorem 1.1, (1.4): for solutions with energy O(log(1/eps)) on compact sets, N >= 3, the limit of V_eps(u_eps)dx along a subsequence is at most C(K) times the concentrated part of the limit of the energy measures. This is Theorem 2 (a) for the potential in the interior, with a constant that may depend on the sequence (auditor C, W9). New in Theorem 2 (a) remain, as far as we know: the constant that does not depend on g, the estimate up to the boundary, the Jacobian, the weights with alpha < 1 and the powers p < 4.
- Stern, J. Differential Geom. 118 (2021), (A.14), (A.15): closed manifolds (auditor B, W8).
