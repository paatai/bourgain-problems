# P218, hostile audit of CONSTRUCTOR4.md (Theorem D and Corollary E: exact quasi-periodic and almost-periodic solutions)

22 December 2026. AI audit of an AI-generated proof; no person has checked this text.
Audited: `audit4/CONSTRUCTOR4-frozen-1350.md`, sha256 `1df94b02b9e746006b07993c8558dc6e766eb27771937972f65c877d68425b28`.
**The verdict also covers the working file `CONSTRUCTOR4.md`, sha256 `6870921ef71d46d64c3434efd8cab8ab37379b90819d9f05c94a8af37fd03015`** (unchanged at 14:34 UTC). A `diff` shows that the two files differ exactly in the six places listed in `CHANGES4.md`. All six changes are right. `CHANGES4.md` (version of 14:24 UTC, sha256 `3e338f82...`) has two later notes, 7 and 8, that do not change the text; I agree with them as well (Section 3.9).

## 0. Result

| Part | Verdict |
| --- | --- |
| Theorem D, case (F) (finite S, quasi-periodic) | **VALID WITH MINOR FIXES**, conditional on (P4) and (L) |
| Theorem D, case (I) (infinite sparse S, almost-periodic) | **VALID WITH MINOR FIXES**, conditional on (P4) and (L) |
| Corollary E | **VALID WITH MINOR FIXES**, conditional on (P4); (L) is a theorem from the literature in the case of the corollary |

I assumed that there is an error and did not find one. I went through the whole text line by line several times, twice more through the three places that the author calls the hardest, and recomputed every exponent with my own script, for all p >= 1. The fixes (Section 6) are statements about dependence, scope and literature that are missing in the text, and one technical remark on derivatives (Section 3.9, note 7); the six small clarifications are already in the working file. No step of the proof has to be changed.

**The three most serious points** (none of them is a mathematical gap):

1. **Dependence.** The whole proof rests on (P4), that is on Theorem B (iii) of `CONSTRUCTOR2.md`. That theorem has two AI audits (`AUDIT2.md`, `AUDIT-R0.md`), no independent reconstruction (there will not be one) and no human check. The label must say so. (The task allowed me to take (P4) as given. In addition I read its proof once and found no error; see Section 8.)
2. **Which question is answered.** Case (I) gives almost-periodic solutions with infinitely many frequencies. This is what Bourgain and Wang mean in 2008 by "almost-periodic (infinite number of frequencies)". It is not what Bourgain asked for in 2006 for the same equation with eps != 0: "almost-periodic solutions (on a full set of frequencies)". The excited set S is lacunary, and the tori are not of full dimension.
3. **Literature and scope are missing in the text.** Case (F) is known in large part (Geng-Sun-Wang 2023 and 2026, Liu-Wang 2024), and the scheme of case (I) has models (Poeschel 2002, Geng-Xu 2013, Bernier-Grebert-Robert 2024). The words "d = 1 and eps != 0 is arbitrary" after (L) suggest more than the theorem gives: theta_p-good modes exist only if |eps| is small compared with W, also for d = 1.

Label advice and the sentences that I accept word for word are in Section 7.

## 1. Claim as stated

Setting: H = eps Delta + V on l^2(Z^d), V_x independent with bounded densities and supports in [-W,W]; (NLS) i u_t = Hu + lam|u|^{2p}u, p >= 1 an integer, lam != 0 real; (L) = pure point simple spectrum and E sum_n|psi_n(x)||psi_n(y)| <= C_L e^{-mu|x-y|}. A mode n is theta-good if psi_n(x)^2 >= 1-theta for some site x, which is then its centre x_n. theta_p = 1/(200 . 3^p (p+1)!).

**Theorem D.** Assume (L). For almost every V and all p, lam: let S be a set of theta_p-good modes that is (F) finite, or (I) infinite with |x_{s_1}| >= R_0(V,p) and |x_{s_{i+1}}| >= 2|x_{s_i}|. For 0 < delta <= delta_0(V,p,lam,S) and all y in prod[eta_s,2eta_s] (eta_s = delta^2 in case (F), eta_s = delta^2 e^{-4a|x_s|} in case (I)) outside a set of normalized measure <= C delta^{2p}, there are an injective continuous map U_y : T^S -> l^2(Z^d) and a vector omega(y) with rationally independent components such that U_y(th+t omega(y)) solves (NLS) for all th. Moreover: closeness to the linear solution, |omega_s-E_s| <= C delta^{2p}, |u(t,x)| <= C delta e^{-a|x|}.

**Corollary E.** V i.i.d. with a bounded density of compact support, 0 < |eps| <= eps_0(p,d,law of V_0). For almost every V the centres of the theta_p-good modes have density >= 1/2; for every lam != 0 there are almost-periodic solutions with infinitely many rationally independent frequencies and sup_t|u(t,x)| <= Ce^{-a|x|}; and there are quasi-periodic solutions for every finite set of theta_p-good modes.

## 2. Does it answer the sheet's question?

### 2.1 Side by side

| Sheet (`problems/p218-*/problem.tex`; quotations from Bourgain-Wang, JEMS 10 (2008), arXiv:0805.4632, Section 1) | Text |
| --- | --- |
| "We end this section by remarking that the present method, as it stands, does not yet extend to the construction of almost-periodic solutions. [...] In order to construct almost-periodic solutions, we will need more informations on the spectrum of the linear operator H = eps Delta+V." | Corollary E: for every small eps != 0 and almost every V there are exact solutions, almost periodic in time, with infinitely many rationally independent frequencies |
| "For the random Schroedinger operator H = eps Delta+V (eps << 1), no Diophantine property of the eigenvalues seems to be known at present." | used as input: (P4) = Theorem B (iii) of `CONSTRUCTOR2.md` |
| "Question: Almost-periodic solutions for the nonlinear random Schrodinger equation; Diophantine properties of Anderson eigenvalues" | both halves are addressed |

The equation is the same: (1.1) of the paper is i u_t = (eps Delta+V)u + delta|u|^{2p}u on Z^d, 0 < eps, delta << 1, p a positive integer, Delta the adjacency matrix, V i.i.d. with a bounded density of bounded support. A small solution of (NLS) with fixed lam is, after scaling, a solution of size one with a small coupling.

Two differences in form, both harmless:

- *Quantifiers.* In Bourgain-Wang the potentials lie in a set whose probability tends to 1 as eps+delta -> 0. Here almost every V is allowed, but the coupling must be smaller than a number that depends on V and S. So for a given small coupling one gets a set of potentials whose probability tends to 1 as the coupling tends to 0, without a rate.
- *Parameters.* Bourgain and Wang use V as the parameter, here the amplitudes are the parameters. They mention this possibility themselves: "This parameter can sometimes be extracted from amplitude-frequency modulation."

### 2.2 Do the solutions of case (I) deserve the name "almost-periodic solutions"?

**Yes.**

- *Bourgain and Wang themselves*, same section: "u(t) = sum_j a_j delta_j e^{-iv_jt} is almost-periodic (infinite number of frequencies)", and "A natural question is the stability of such invariant tori under small (0 < delta << 1) perturbations, which leads to construction of quasi-periodic or almost periodic solutions to (1.1)". In case (I) u(t) = U_y(th+t omega) with U_y continuous on the compact group T^S and S infinite. So u is almost periodic in the sense of Bohr, and infinitely many independent frequencies really occur: the Bohr-Fourier coefficient of <u,psi_s> at omega_s has modulus >= y_s^{1/2}/2.
- *Infinite sparse sets of modes are standard under this name.* Bernier-Grebert, arXiv:2505.10051, "On almost periodic solutions to NLS without external parameters": "The infinite dimensional tori that we construct are not maximal in the sense that they are built on a set S_infinity of Fourier modes which is sparse in Z", and "Ideally we would like a full dimensional torus". Also Bernier-Grebert-Robert, arXiv:2412.11845; Biasco-Massetti-Procesi, Duke Math. J. 172 (2023), arXiv:2106.00499 (solutions "mainly supported on sparse set of Fourier's modes"); Fontich-de la Llave-Sire, arXiv:1406.1091 ("solutions with infinitely many frequencies (also called almost periodic solutions)", sites far from each other). Shi-Wang, arXiv:2405.17513: "infinite number of frequencies and are almost-periodic in time".
- *There is a stronger reading.* J. Bourgain, "Nonlinear Schroedinger equation with a random potential", Illinois J. Math. 50 (2006) 183-188 (Project Euclid, read in full), p. 184: for eps = 0 there is, by the theorem of Froehlich-Spencer-Wayne, "an 'abundance' of invariant tori of full dimension (i.e., almost periodic solutions on the full set of frequencies)"; then problem (b): "Suppose eps != 0 in (1.1) and (1.2). Construct - time periodic solutions (1 dimensional tori), - quasi-periodic solutions (finite dimensional tori), - almost-periodic solutions (on a full set of frequencies)." Johansson-Kopidakis-Aubry, EPL 91 (2010) 50001, arXiv:1007.1912, ask for infinite-dimensional tori with positive probability in the space of initial data. **These stronger questions are not answered by Theorem D.** The solutions of Bourgain (GAFA 1996, J. Funct. Anal. 2005), Froehlich-Spencer-Wayne (1986), Poeschel (1990) and Cong live on full-dimensional tori, but for other equations or for hopping zero.

### 2.3 Is anything hidden in the word "good"?

Only small hopping. By Lemma 1 the proportion of sites with a theta-good mode tends to 1 as eps -> 0, so for small hopping "good" is no real restriction. But good modes do not exist for larger hopping. Let n be theta-good with centre x, d = 1. The eigenvalue equation at x+1 gives |eps|((1-theta)^{1/2}-3theta^{1/2}) <= 2W theta^{1/2}, that is |eps|/W <= 0.064, 0.020, 0.006 for p = 1, 2, 3. In simulations (`audit4/scripts/good_modes.py`, V uniform on [-1,1], d = 1) the proportion of theta_1-good modes is 0.93 for eps = 0.001, 0.41 for eps = 0.01, 0.02 for eps = 0.03 and 0 for eps >= 0.05; for d = 2 it is 0.86 and 0.12 for eps = 0.001 and 0.01. **So Theorem D is a small-hopping theorem in every dimension.** The words "if d = 1 and eps != 0 is arbitrary" after (L) are true for (L) but have no content for Theorem D. The question on the sheet has eps << 1, so this is not a defect of the answer.

### 2.4 Assumption (L)

OK for i.i.d. V with a bounded density of compact support. I read two sources.

- G. Stolz, arXiv:1104.2317: theorem of Aizenman-Molchanov in Section 4 (fractional moments, large disorder, every d) with the remark at the end of that section (finite volumes, real energies, uniform constants); pure point spectrum at the end of Section 5; the first proposition of Section 6 (E|mu_{x,y}|(I) <= C liminf (int_I E|G_L(x,y;E)|^s dE)^{1/(2-s)} for bounded open intervals I, so I may contain the spectrum).
- D. Damanik, arXiv:1107.1094, Section 4.1: theorem of Kunz-Souillard on Z, bounded density of compact support, bounds for the finite-volume correlators that do not depend on the volume. For hopping eps apply it to H/eps.

Simple spectrum: Naboko-Nichols-Stolz, arXiv:1001.3440, Theorem 1, and Simon (1994). With simple spectrum |mu_{x,y}|(R) = sum_n|psi_n(x)||psi_n(y)|. For small hopping, the only case that matters, the fractional moment bound is proved again inside Lemma 1 of the text. For V_x that are not identically distributed Theorem D assumes (L); the text says this correctly.

## 3. Step-by-step check

"OK" means: I derived the step myself and got the same or a stronger statement. No entry is GAP or ERROR. In the tables abs(x) stands for |x|, and exponents like "1-12" are meant as 1-12 iota, iota = 1/1000.

### 3.1 Inputs and Section 1

| No. | Place | What was checked | Result |
| --- | --- | --- | --- |
| 1 | (P4), quotation of Theorem B (iii) | B (iii): almost surely, for every m and tau > m-1, abs(k.E) >= gamma abs(k)^{-tau}(1+max abs(x_j))^{-tau_*} for ALL k != 0 in Z^m and ALL m-tuples of distinct eigenvalues, for ANY choice of centres with psi(x)^2 >= c_d(1+abs(x))^{-d-1}. Cancel the common indices: E_{n_1}+...-E_{m_r} = k.E' with an integer vector k != 0, abs(k) <= 2r, and m' <= 2r distinct eigenvalues. Finitely many (m',k) for each r, countably many r. So repeated indices and all r are covered. The site of a good mode is a centre in this sense, since 1-theta > 1/2 > c_d (c_1 = 0.437, and c_d decreases). *Remark:* only r = jp+1 with j <= 999 is used, so at most 1998p+2 eigenvalues at a time | OK |
| 2 | (P1)-(P3) | counting of centres; (P3) from (L) by Chebyshev with polynomial weights; (P2) for x with the factor (1+abs(x))^{2d+1} | OK |
| 3 | Lemma 1, fractional moments | G(x,x) = (V_x-beta)^{-1}, beta independent of V_x, so C_1 = 1+4rho. First resolvent step with G_{Lam minus x}, which does not depend on V_x. A_j <= A_{j-1}/2 for j >= 1; A_0 <= max(C_1,A_0/2) and A_0 finite for Im z != 0, so A_0 <= C_1. Holds for all subsets Lam of Z^d, also infinite ones, uniformly in z | OK |
| 4 | Lemma 1, F | monotone limit k -> 0; (sum a^2)^{1/4} <= sum a^{1/2}; Fatou; the sum over y converges geometrically | OK |
| 5 | Lemma 1, psi(0)^{-2} = 1+F(E) | phi exists since mu'({E}) = 0 when F(E) < infinity; zeta in ker(H'-E); <chi,zeta> = 0; the equation at 0; simplicity. Checked also with 60 digits (Section 4) | OK |
| 6 | Lemma 1, end | F does not depend on V_0; spectral averaging over V_0; Markov; P(event) >= 1/2 because the sum is <= 1; ergodic theorem for the i.i.d. field. The last part needs pure point and simple spectrum, that is (L); say this in the statement | OK |

### 3.2 Section 2

| No. | Place | What was checked | Result |
| --- | --- | --- | --- |
| 7 | (2.a)-(2.c) = Lemmas 1, 3, 4 of `CONSTRUCTOR3.md` | the proofs do not use the weights; they are identities and bounds for coefficients, so they hold for independent q, qt | OK |
| 8 | Lemma 2 | the exponent count: 2a <= mu/(16r_+), against mu/(4r_+) in (2.1) and mu/(8r_+) in (2.2). The room is of relative size 1/2 or more; the constants are huge but fixed. The factor (1+abs(x_k))^{A'} is absorbed by the difference between 2r-1 and 2r-2. The Hessian sum keeps e^{mu abs(x_k-x_l)/4} | OK |
| 9 | Lemma 3 | flow in X_a and in 1+Mat; Mat acts on X_a as 2a <= mu/4; A JJ A^T = JJ by uniqueness for a linear equation; "in particular" statement | OK |
| 10 | Proposition 4, algebra | Taylor formula with remainder; ad H_0 = Z_j-P_{j-1,j}; which index goes where; reality and gauge invariance are kept by brackets, by (2.c) and by the flows | OK |
| 11 | Proposition 4, degrees | largest index J+(J+1)J = (J+1)^2-1, so all degrees are <= r_+. The bounds b >= mu/2 and A < infinity survive a bounded number of brackets | OK |
| 12 | (2.7), (2.8) for a_* and a_*/2 | see 3.8 (a) | OK |
| 13 | Lemma 5 | complex I allowed (only absolute values are used). (Z2) for i = p = 1: sum_n T_nm = 1, so the constant does not depend on the mode; for r >= 3 the factor (1+abs(x_m))^A e^{-4a(r-2)abs(x_m)} is bounded. (Z2) is not small, and smallness is never used | OK |
| 14 | (2.6) and binom^2 <= (p+1)! binom | resonant part of the product of two multinomial sums; checked exactly for p = 1, 2, 3 | OK |
| 15 | Lemma 6, diagonal | the term al = (p+1)e_j alone gives p abs(lam) y_j^{p-1}(1-theta)^{p+1}; (1-theta_p)^{p+1} >= 0.998; the other terms have the same sign | OK |
| 16 | Lemma 6, Sig, case (F) | g <= 2 eta_j because all eta are equal and sum_n psi_n(x)^2 = 1; Sig <= 2^p theta eta^{p-1} | OK |
| 17 | Lemma 6, Sig, case (I) | near x_j: g <= 3 eta_j, by abs(x_s-x_j) >= max/2 and (P3); far from x_j: psi_j(x)^2 is exponentially small. Total (2 . 3^{p-1}+1)theta eta_j^{p-1} <= 3^p theta eta_j^{p-1}. R_0 depends on V and p only, since 4a(p-1) < mu/16 for all p | OK |
| 18 | Lemma 6, i >= 2 | (Z4) with ip-1 >= (p-1)+p; in case (F) the constant depends on S | OK |
| 19 | (2.9) | 1/2-1/32-2/32 = 13/32 >= 1/4, for ALL n, m, also n = m, and all signs s_1, s_2. The sum over n is a column sum of the symmetric Hessian, so it carries eta_j^{p-1} for the chosen j. Normal modes are never in S, so n, m != j. The lemma holds for every subset S' of S; the proof uses it for S' = S_nu, and this is what is needed | OK |

### 3.3 Section 3

| No. | Place | What was checked | Result |
| --- | --- | --- | --- |
| 20 | bracket, gauge rule | {th_s,y_s} = 1; sum k_s = abs(al)-abs(be). So with k = 0 there is no term of degree 1, no zz and no zt zt | OK |
| 21 | (3.1) | 4a/kap = iota/p. w_n^2 >= eps_nu^{2.4 iota/p}; eta_s >= eps_nu^{5.8 iota/p}; rho_nu eta_s >= eps_nu^{14.8 iota}. The step delta^2 >= eps_0^{iota/p} is tight but right: 2/(2M-1) < 1/(M-1) | OK |
| 22 | (3.2) | number of k: (2K_nu+1)^{b_nu} with b_nu <= C(1+log L_nu) by abs(x_{s_i}) >= 2^{i-1}R_0, R_0 >= 1. The logarithm is <= C(log log(1/eps_nu))^2, so the family is slow. nu+1 <= C log log(1/eps_nu) | OK |
| 23 | domains, (3.3) | (5/2)^{1/2}e = 4.298 < 5; sum_nu 5 sig_nu = pi^2/24 = 0.411 < 1/2, so vs_nu > 1/2; r_0 <= delta | OK |

### 3.4 Section 4 (Proposition 7)

| No. | Place | What was checked | Result |
| --- | --- | --- | --- |
| 24 | Start | Taylor formula in I to second order; bracket <= C r_0^4 = C eps_0^{3/2}; abs(R) <= C' delta eps_0 | OK |
| 25 | Step 1, (4.2), (4.3) | see 3.8 (c) | OK |
| 26 | Step 2 | for real y, Q is Hermitian and L_0,...,L_5 are self-adjoint for the Hilbert-Schmidt product, so "eigenvalue" and "norm of the inverse" agree. For complex y only the perturbation (4.5) is used: (K_nu+2)C_1 rho_nu <= al_nu/2 because rho_nu = al_nu eps_nu^{iota}. O_{nu+1} is compact | OK |
| 27 | Step 3, signs and order | I derived (4.7) and the three equations again and tested them numerically with a full non-diagonal y-dependent Q (error 2e-177). The term with dF^{[0]}/dth goes into degree 2, the terms with dF^{[1]}, dF^{[2]} have degree 3 and 4 and are Er. So the order 0, 1, 2 is right. L_4, L_5 commute with the transposition, so A_k, C_k are symmetric | OK |
| 28 | Step 3, k = 0 | the k = 0 part is g_nu+<zt,Qh_nu z> only; Qh_nu is Hermitian for real y; the added term in degree 2 has no k = 0 part. The normal form keeps z_n conj(z_m), so no condition on E_n-E_m is needed. This is the essential point of the scheme, and it is right | OK |
| 29 | Step 3, bounds | F^{[0]}: 1-8 > 1-9; F^{[1]}: 1-2-8; F^{[2]}: 1-3-8; the added term is smaller by r_nu^2 al_nu^{-1} = eps^{3/4-8 iota}; together (4.8) with 1-12 | OK |
| 30 | Step 4 | the flow for abs(t) <= 1 stays in D^{(3)}: the critical coordinate is z: 1-12 iota > 3/4+3 iota. (4.9) also for n in A'_nu | OK |
| 31 | (4.10) | 5/8-15 iota = 0.610 > 3/5, and 3/5-3/8 = 0.225 > 1/5; radius of the ball: rho_nu/4+rho_nu/4 <= rho_nu/2 and so on | OK |
| 32 | Step 5, formula | Taylor formula with G_t = (1-t)(Nh-P^{low}_K+Er)+P; checked to order 7 with formal power series | OK |
| 33 | Step 5, exponents | P^{[>=3]}: 1.225 > 1.2; cut-off: 2; Er: 1.737 > 1.5; {G_t,F}: 5/4-17 iota = 1.233 > 1.2 | OK |
| 34 | Step 6, set-up and (a) | A_nu, S_nu, A'_nu increase; Psi_{nu+1} maps into D^{big}_{nu+1} because every mode is untouched before its first index; all new modes have abs(x_n) > L_nu; e^{-kap L_nu} = eps_{nu+1}^2 | OK |
| 35 | Step 6 (b) | see 3.8 (b) | OK |
| 36 | Step 6 (c), the new normal form | for old modes n: d_nZ(I^{S_nu})+(d_nD)(I(y)) = d_nZ(I^{S_{nu+1}}), exactly; for new modes (d_nD)(I(y)) = d_nZ(I^{S_{nu+1}}) because Z(Pi_nu I) does not contain I_n; h: D(I(y)) = Z(I^{S_{nu+1}})-Z(I^{S_nu}). So the terms give exactly N^{nf}_{nu+1} | OK |

### 3.5 Section 5

| No. | Place | What was checked | Result |
| --- | --- | --- | --- |
| 37 | Y minus O = union of the zones | take the first index where y drops out | OK |
| 38 | monotone eigenvalues | the diagonal part is integrated along the segment in Y_nu (convex, S' = S_nu); the other part is compared by (4.2) at the two points, which lie in O_nu. No function is extended from O_nu | OK |
| 39 | Weyl | difference of Hermitian matrices >= c gives increments >= c for ordered eigenvalues; the good points of one line within a zone have diameter <= 16 al_nu/(p abs(lam) eta_j^{p-1}) | OK |
| 40 | factor eta_j^{p-1} | divide by the length eta_j: 16 al_nu/(p abs(lam) eta_j^p) <= C eps_nu^{8 iota-6 iota}; the number of triples (k,i,l) is slow; so Prob(Zone_nu) <= eps_nu^{iota} | OK |
| 41 | total | sum_nu eps_nu^{iota} <= 2 delta^{(2M-1)iota} = 2 delta^{2p+iota} <= 2 delta^{2p} | OK |

### 3.6 Sections 6 and 7

| No. | Place | What was checked | Result |
| --- | --- | --- | --- |
| 42 | convergence (6.1) | D_nu restricted to the modes of A_{nu-1} lies in D'_nu, so the derivative bounds can be composed; the segment from x to Phi_nu(x) lies in D_nu, as eps_nu^{3/5} < min(rho_nu,r_nu) and all points are real | OK |
| 43 | continuity on T^S | each approximation depends on finitely many angles in a complicated way and on the others through y_s^{1/2}e^{-i th_s}; uniform limit in the norm with a/2 | OK |
| 44 | frequencies, independence | increments <= eps_nu^{1-16 iota}; for given k != 0 and large nu: abs(k.om) >= al_nu-2K_nu eps_nu^{1-16 iota} > 0 | OK |
| 45 | (6.2) and the limit | X_{P_nu} in the *-norm: 5/8-3 iota = 0.622 > 3/5; the replacement of omb_nu by om is controlled by the Lipschitz bound in sup_s abs(th_s); mode by mode for fixed n; the limit equation holds in X_{a/2}, so q is C^1 there | OK |
| 46 | back to (NLS) | Phi maps solutions to solutions (Lemma 3); X_{a/2} is contained in l^2 by (P2); the points are real (qt = conj q) | OK |
| 47 | estimates of Theorem D | Phi(v)_s-v_s <= C delta^{2p+1}w_s^2 <= C delta^{2p}y_s^{1/2}; eps_0^{3/5} <= delta^{2p+1} (with a large margin); decay in x from (P3) | OK |
| 48 | injectivity | contraction argument; see 3.9, items 2 and 6 | OK |
| 49 | Bohr-Fourier coefficient | unique ergodicity of th+t om on T^S (S infinite is allowed: compact metrizable group, characters have finite support) | OK |
| 50 | Corollary E | infinitely many good modes, so a lacunary sequence exists; eps_0 depends on p, d and the law | OK |

### 3.7 What I tried in order to break the proof

- *A resonance that the twist cannot move.* Second Melnikov combinations with n = m, s_1 = s_2, or with normal modes at the same distance as excited ones; far modes j for p >= 2, where the twist is as small as eta_j^{p-1}. No failure: (2.9) carries the same factor eta_j^{p-1} on both sides, and al_nu/eta_j^p <= eps_nu^{2 iota}.
- *Two good modes on neighbouring sites in case (F).* Excluded from doing harm by theta_p: the off-diagonal column sum is at most 1/200+1/100 of the diagonal, whatever the distances are.
- *A new mode next to an old one.* This is why the text uses 2L_nu for S and L_nu for the normal modes. The only pairs that can be neighbours are an old excited mode and a new normal mode; there the bound is 1.1608 > 1 (3.8 (b), case 2).
- *Different components of O_nu.* (4.2) is a bound for arbitrary pairs; see 3.8 (c).
- *Loss in infinitely many steps.* All losses are slow factors; there are finitely many types of inequalities, each with a fixed positive margin (smallest margins: 0.001 = iota, where only slow factors must be absorbed).
- *Hidden dependence of delta_0 on nu, or of C on the modes.* None found. delta_0 depends on V, p, lam, S and on the choice J = 999.
- *(P4) for m -> infinity.* Not needed: J is fixed, and the infinitely many frequencies are controlled by the amplitudes. So the remark in `CONSTRUCTOR2.md` that the dependence on m is "needed for infinitely many frequencies" is not an obstacle.

### 3.8 The three places that the author calls the hardest

**(a) Proposition 4, (2.7): the decay of the remainder survives the compositions. OK.**
A polynomial in the remainder has index i >= J+1, hence degree r = ip+1 >= M, and (2.1) gives e^{-2a(2r-2)|x_k|} <= e^{-4a(M-1)|x_k|} = e^{-kap_a|x_k|}. For a composition, d_k(g o Phi) = sum_l (DPhi)_{lk}(d_l g) o Phi. The norm of Mat is a maximum over row and column sums, so it is the same for the transposed matrix. A matrix in Mat maps a vector bounded by c e^{-beta|x|} to a vector bounded by ||M||c e^{-beta|x|} if beta <= mu/4. Here beta = kap_a <= 4a_*r_+ = mu/8. The number of compositions is at most J = 999. Each one costs a factor 2 . 2^{2M-1} and halves the radius. These are fixed numbers. The integral remainders contain Phi_j^t with 0 <= t <= 1, for which the same bounds hold. (2.8): integrate along the segment; the sum over the new modes is at most C e^{-kap_a L}, with C = sum_k e^{-2a|x_k|}. All this holds for a_* and for a_*/2 with the same map Phi.

**(b) Step 6 (b): the four cases. OK.**
Let n be an old mode, whose action changes by at most 2 eps_{nu(n)}^{1-14 iota}, and let m be a new mode, on which d_nD depends linearly through I_m.

| | m not in S: abs(x_m) > L_nu, abs(I_m) <= eps_{nu+1}^{3/4} | m in S: abs(x_m) > 2L_nu, abs(I_m) <= C |
| --- | --- | --- |
| n in A'_nu (normal, abs(x_n) <= L_nu) | n and m can be neighbours. eps_{nu(n)} <= e^{-(5kap/24)abs(x_n)} and mu/4 >= kap give the factor e^{-(5kap/24)(1-14 iota)L_nu} = eps_{nu+1}^{(5/12)(1-14 iota)}; total exponent 0.4108+0.75 = 1.1608 > 1.1 | distance > L_nu; factor e^{-(mu/4)L_nu} <= eps_{nu+1}^2 |
| n in S_nu (excited, abs(x_n) <= 2L_nu) | the same computation, because abs(x_n) <= 2L_{nu(n)} is all that was used; 1.1608 | abs(x_m) >= 2 abs(x_n), so the distance is >= abs(x_m)/2 > L_nu; factor <= eps_{nu+1}^2 |

The bound for the change of I_n is a telescoping sum over nu' = nu(n),...,nu. It is legitimate because pi_{nu'}x_{nu'+1} lies in D^{(4)} of step nu', where (4.9) holds. In case (F) the right column is empty.

**(c) (4.2) for arbitrary pairs, and Lemma 8. OK.**
Let y, y' be in U(O_{nu'};rho_{nu'}/8) and m = m_{nu'}(y,y'). If m >= rho_{nu'}/4, the trivial bound 2B <= 8Bm/rho_{nu'} is enough; so the two points may lie in different components, and no path between them is needed. If m < rho_{nu'}/4, the complex disc y+t(y'-y)/m, |t| < 3rho_{nu'}/8, stays in U(O_{nu'};rho_{nu'}/2), and Schwarz's lemma gives (16/3)Bm/rho_{nu'}. With B = 2eps^{1-15 iota} and B = eps^{1/4-4 iota} the exponents are 1-24 and 1/4-13 (units of iota), better than claimed.
In Lemma 8, y and y' are in O_nu and differ only in the coordinate j. Since pi_{nu'}O_nu is contained in O_{nu'}, (4.2) applies for every nu' < nu, and only nu' >= nu(j) contribute. The increment is at most |k_j|eps_{nu(j)}^{1/4-15 iota}t/eta_j. The twist is at least (p|lam|/4)|k_j|eta_j^{p-1}t with eta_j^p >= eps_{nu(j)}^{6 iota}. As 0.235 > 0.006, the twist wins. No derivative of an eigenvalue and no extension of a function from the Cantor set is used.

### 3.9 The six clarifications of CHANGES4.md, and its notes 7 and 8

**The verdict covers all six changes; nothing is wrong with them.**

1. R_0 >= 1: gives |x_{s_i}| >= 2^{i-1}, which is used for b_nu <= C(1+log L_nu).
2. ||DPhi(v)-1||_Mat <= 1/2 in Proposition 4 (i): follows from (2.4), since Phi is a product of J maps with DPhi_j-1 small in Mat on a small ball.
3. Lemma 5 for every a <= a_*: right, the proof needs only 4a <= mu/(8r_+).
4. S_0 not empty for small delta: right, since L_0 -> infinity.
5. X_R on a ball of X_{a/2}: right. kap_{a/2} = 2a(M-1) >= a, so the vector field has values in X_{a/2}; it is bounded and analytic along lines, and Schwarz's lemma gives the Lipschitz bound.
6. Injectivity: right, and the new order of the argument is needed. The th-component of Psi_nu(x(th))-x(th) depends on finitely many angles and is 2pi-periodic in each of them, so its uniform limit g satisfies g(th+2pi m) = g(th) for every m in Z^S, also with infinite support. With th'' = th'+2pi m one gets th-th'' = g(th'')-g(th), which is bounded, so |th-th''| <= |th-th''|/2 and th = th''.

Two notes were added to `CHANGES4.md` after I had finished my passes. They do not change `CONSTRUCTOR4.md`.

7. *Derivatives in X_a.* The note is right, and it is a real point. X_a is a weighted l^infinity space. Finite sequences are not dense in it, and a bounded linear functional on X_a need not be of the form h -> sum_k c_k h_k. So Dg(v)h = sum_k d_kg(v)h_k is not automatic for an analytic g. The text uses this formula without comment (chain rule in Lemma 3 and in (2.7), and (2.8)), and so did I in my first passes. It holds for every function that occurs. For the polynomials of Lemma 2 and for H_0 the series converge absolutely on X_a and can be differentiated term by term. The linearized flow equation has its unique solution in 1+Mat, so DPhi^t(v) is given by a matrix. For g o Phi use Fubini: sum_l |d_l g||(DPhi h)_l| converges. The integrals over t follow by dominated convergence. In (2.8) only finitely many new modes occur. No estimate changes. The paper must contain this remark.
8. Five points of wording from the other audit, as listed there (for example: a depends on p, so it must be "for every p there is a"). I agree; none of them concerns the correctness.

## 4. Computations rerun

One core, no run longer than 10 minutes. All files are in `audit4/scripts/`.

**The author's scripts.** `code/check4_algebra.py` (9 s) and `code/check4_exponents.py` (0.1 s): rerun, output identical to the stored files (`rerun_check4_algebra.txt`, `rerun_check4_exponents.txt`). They test what they claim: the signs in (4.7), the Taylor formula of Step 5, (2.6), and the inequalities between exponents for p = 1, 2, 3, 7, 50.

**My own scripts** (written without looking at the author's code).

| Script | What it tests | Result |
| --- | --- | --- |
| `exponents.py` | every inequality between exponents in Sections 2 to 6, as exact rational functions of p, for ALL p >= 1 | 0 failed. Tightest: 5/8-15 iota-3/5 = 0.010; 9/40-1/5 = 0.025; 5/4-17 iota-6/5 = 0.033; Step 6 (b): 1.1608 > 1.1; the measure: 2.2 iota > iota and (2M-1) iota-2p = iota |
| `algebra.py` | {th,y} = 1; equation (4.7) with all six operators and a full y-dependent Q; symmetry of A_k, C_k; Taylor formula of Step 5 to order 7; (2.6); second derivatives of Z_1; the first resolvent step of Lemma 1 | all correct (error in (4.7): 2e-177) |
| `lemma1_identity.py` | psi(0)^{-2} = 1+F(E), 540 eigenpairs with 60 digits, psi(0)^2 down to 1.2e-12 | largest error 1.2e-49. (In double precision 1 of 1800 cases misses the tolerance 1e-6; this is rounding) |
| `torus_check2.py` | place 11 of the task: chain of 8 sites, three excited theta_p-good modes, quasi-periodic solution by harmonic balance, compared with the prediction omega_s = E_s+d_sZ_1(y)+(higher order) | p = 1, hopping 0.012: difference 2.5e-3 delta^4 for delta = 0.1, 0.05, 0.025; modes outside S 0.025 delta^3. p = 2, hopping 0.004: 7.3e-4 delta^8 and 0.016 delta^5. These are the orders delta^{4p} and delta^{2p+1} that the theorem predicts. Direct integration of (NLS) up to t = 2000 agrees up to 2e-10 |
| same | Lemma 6 for Z_1 in these examples | min d_j^2Z_1/(p lam) = 0.9992 and 1.010 (claimed >= 0.99); largest column sum 0.0017 and 0.0003 (claimed <= 0.005) |
| `good_modes.py` | how many good modes exist (Section 2.3) | few for eps > 0.02, none for eps >= 0.05 (V in [-1,1]) |
| `thB_lemma3.py` (in addition to the task) | the algebra behind (P4): (3.8), (3.9) and the degrees of A_l, B_l in Lemma 3 of `CONSTRUCTOR2.md`, d = 2, exact rationals; Lemma 1 there by Monte Carlo for m = 2, 3 | all identities exact in 20 random cases; the bound of Lemma 1 holds with a large margin in 5 examples |

The scripts test identities, exponents and one small example. They do not replace the check of the estimates by hand.

## 5. Literature check

Searches up to 22 December 2026 (arXiv, Crossref, web), in addition to `LITERATURE.md` and `AUDIT3.md`, Section 6.

### 5.1 Is the theorem known?

**Case (I) and Corollary E: I found no paper with exact almost-periodic solutions of the random lattice equation with a fixed hopping eps != 0.** Evidence that the question was open:

- C. Albanese, J. Froehlich, Comm. Math. Phys. 116 (1988) 475-502, open problem (2): even quasi-periodic solutions are named as an open, "certainly harder" problem, with FSW as a first step. (Froehlich is an author of FSW.)
- J. Bourgain (2006), problem (b), and Bourgain-Wang (2008), as quoted in Section 2. Bourgain and Wang cite FSW and Poeschel 1990 for "finite range" perturbations of integrable systems, that is without hopping.
- M. Johansson, G. Kopidakis, S. Aubry, EPL 91 (2010) 50001: FSW "proved the existence of such tori, but only in a special family of modified random DNLS-type systems not including eq. (1)".
- M. V. Ivanchenko, T. V. Laptyeva, S. Flach, Phys. Rev. Lett. 107 (2011) 240602: "Persistence of tori has been proved for a special class of infinite systems [FSW] and for finite tori dimensionality [Bourgain-Wang 2008] only."
- S. Liu, Y. Shi, Z. Zhang, arXiv:2502.16397 (2025), for the Maryland model: "It would be very interesting if one could prove the existence of almost-periodic solutions for the nonlinear Maryland model."
- S. Hu, Y. Sun, arXiv:2603.09243 (March 2026), Remark 1.1, for a random lattice equation with an additional linear (Stark) potential: families of quasi-periodic solutions for a fixed potential, parametrized by the amplitudes, are "a key objective of our subsequent work"; and "Furthermore, the existence of time almost-periodic localized states could then also be investigated."
- J. Poeschel, CMP 127 (1990), who has full-dimensional tori for finite-range couplings without hopping, says: "our theory does not seem to encompass short range couplings."
- W.-M. Wang, Canad. Math. Bull. (9 November 2026), the latest paper of a co-author of the question, has only quasi-periodic solutions; so have Shi-Wang (Forum Math. Sigma 2026, arXiv:2405.17513) and all papers in 5.2.

One point must still be settled in a library. **J. Froehlich, T. Spencer, C. E. Wayne, J. Stat. Phys. 42 (1986) 247-274**: the abstract says that the "general concepts and techniques extend to other systems, such as disordered, nonlinear Schroedinger equations", and the survey of X. Yuan (arXiv:1212.4559) says that the theorem "can also be applied" to an equation i psi_t = (-Delta+v)psi+(nonlocal cubic term), "See Section 4.2". I could not open the paper (closed access; OpenAlex and Unpaywall list no open copy). Albanese-Froehlich (one of them an author of FSW), Bourgain, Bourgain-Wang, Johansson-Kopidakis-Aubry and Ivanchenko-Laptyeva-Flach say or imply that the equation with hopping is not settled there.

### 5.2 Case (F): known in large part

- J. Geng, Y. Sun, W.-M. Wang, J. Math. Phys. 64 (2023) 032701, "Quasiperiodic solutions to nonlinear random Schroedinger equations at fixed potential realizations": same equation on Z^d, 0 < eps, delta << 1, V fixed in a good set, small amplitudes as parameters. This is the plan of case (F).
- The same authors, Potential Analysis 65 (2026) 5 (hopping eps_n with |eps_n| <= eps e^{-rho|n|}, linearly stable solutions), and Math. Z. 313 (2026) 13 (wave equation).
- W. Liu, W.-M. Wang, Comm. Math. Phys. 405 (2024) 272, arXiv:2201.00173, Theorem 1.1: d = 1, arbitrary disorder.

New in case (F), as far as I can see: almost every V, every finite set of good modes without any condition on their distances, relative measure >= 1-C delta^{2p} of the amplitudes, and a KAM proof with a non-diagonal normal form.

### 5.3 The scheme of case (I) has models

Birkhoff normal form, then finite-dimensional KAM steps on a growing set of modes with a sparse set of excited modes: J. Poeschel, Ergodic Theory Dynam. Systems 22 (2002) 1537-1549 ("The construction proceeds by iterating a KAM theorem about the existence of quasi-periodic solutions"); J. Geng, X. Xu, J. Dynam. Differential Equations 25 (2013) 435-450; J. Bernier, B. Grebert, T. Robert, arXiv:2412.11845; J. Bernier, B. Grebert, arXiv:2505.10051 (without external parameters). What is specific here: the lattice equation with random V, the weights e^{-2a|x|} with a small against the degree of the remainder, (P4) in the place of external parameters, and the twist estimate for good modes.

### 5.4 Checked and not covering case (I)

- *Full-dimensional or infinite-dimensional tori without hopping, with external parameters, or for other systems:* Vittot-Bellissard (1985); Poeschel, CMP 127 (1990); Yuan, CMP 226 (2002) (quasi-periodic breathers); Fontich-de la Llave-Sire, arXiv:1406.1091; Tong-Li, arXiv:2508.13501; Cong-Liu-Zhang-Zhao, J. Stat. Phys. 193 (2026) 132 (every V, short range, but no hopping of fixed size); Cong-Ding-Zhang-Zhao, arXiv:2607.10259; Bottini-Corsi, arXiv:2612.20670; Dolgopyat-Fayad-Paradela, arXiv:2605.15928.
- *NLS on the circle:* Bourgain 1996 and 2005; Biasco-Massetti-Procesi; Corsi-Gentile-Procesi, arXiv:2309.14276, 2404.09025; Biasco-Corsi-Gentile-Procesi, arXiv:2412.02648; Bernier-Procesi, arXiv:2610.26044; Wu-Yuan, arXiv:2604.23202, 2611.24652; Dong-Jian-Yuan, arXiv:2609.22808, 2611.26634 (white-noise potential, quasi-periodic).
- *Quasi-periodic potentials on the lattice:* Geng-You-Zhao, GAFA 24 (2014) 116-158; Shi-Wang; Liu-Shi-Zhang. All have finitely many frequencies.
- *Long times only:* Cong-Shi-Zhang, arXiv:2006.04332; De Roeck-Huveneers-Prosniak, CMP 406 (2025) 155; Cong-Sun-Zhang-Zhao, J. Differential Equations 490 (2027); Cui-Zhao, arXiv:2605.16624; Mi-Sun-Wang-Zhao, arXiv:2612.26818, who call even long-time localization at fixed hopping a more challenging problem.
- A paper "He-Shi-Zhang" on this subject does not seem to exist on arXiv. The nearest ones are Liu-Shi-Zhang, Cong-Shi-Zhang, and He-Shi-Shi-Yuan, arXiv:2003.01487 (linear stability of finite-dimensional tori).

## 6. Verdict

**Theorem D, case (F): VALID WITH MINOR FIXES. Theorem D, case (I): VALID WITH MINOR FIXES. Corollary E: VALID WITH MINOR FIXES.** All three are conditional on (P4) = Theorem B (iii) of `CONSTRUCTOR2.md`; Theorem D assumes (L), which is a known theorem in the setting of Corollary E. The verdict covers the six clarifications of `CHANGES4.md`.

Fixes. The mathematics can stay as it is.

1. **Dependence on (P4).** Say in the abstract and at Theorem D that (P4) is a theorem of the same project with two AI audits and without an independent reconstruction. Say also what is used: (P4) for r = jp+1, 1 <= j <= 999.
2. **Scope.** Say in the introduction: S is lacunary; the tori have dimension |S| and are not of full dimension; delta_0 and C depend on V, S, lam, p without any control; a = mu/(32(10^6p+1)) is very small. Quote problem (b) of Bourgain's 2006 paper and say that its last item stays open.
3. **Small hopping also for d = 1.** After (L) add: good modes exist only if |eps| <= c(p)W, so the theorem concerns small hopping in every dimension.
4. **Credit.** Cite the papers of 5.2 for case (F) and of 5.3 for the scheme, and the sources of 5.1 for the history of the question. Do not write that quasi-periodic solutions at fixed V are new.
5. **Text.** The six clarifications (done in the working file). Two more: the remark on derivatives in X_a (note 7 of `CHANGES4.md`, Section 3.9) must be added; and Lemma 1 should assume simple pure point spectrum (that is (L)), which its proof uses; the words "with E mu_0 denoting the mean of the spectral measure of delta_0" are a leftover.

## 7. Label and public sentences

**Is the question of Bourgain and Wang answered, provided (P4) is right?** Yes, in full, if the question is read as they wrote it in 2008: "almost-periodic" means an infinite number of frequencies, 0 < eps, delta << 1, and a Diophantine property of the eigenvalues is named as the missing information. Both halves of the sheet are then settled: the Diophantine property by Theorem B, the almost-periodic solutions by Corollary E. The stronger problem of 2006 (almost-periodic solutions on a full set of frequencies, eps != 0) is not answered, not even in part by density of S, because S is lacunary. It belongs under "What remains" on the sheet.

**The label must say four things:**

1. The proof is AI-generated, audited by AI agents of the same project, and not refereed.
2. It uses property (P4), that is Theorem B (iii). This theorem has two audits (`AUDIT2.md`, `AUDIT-R0.md`), but no independent reconstruction, and there will not be one.
3. The result is for small hopping and for small solutions, where "small" depends on V; the excited set of modes is infinite but sparse.
4. Tori of full dimension stay open.

Wording that I can accept for the status: "Answered (claimed): almost-periodic solutions with infinitely many frequencies, for almost every potential and small hopping. Full-dimensional tori open." I cannot accept the single word "solved". Whether this is green or half is a rule of the project and not of this audit; if green requires an independent reconstruction of every part, item 2 is not met by Theorem D. There is a second text, `CONSTRUCTOR5-independent.md`. I have not read it, and my verdict does not use it. According to `STATE.md` it proves existence without (P4). If it passes its own audits, the existence statement no longer depends on item 2.

*The draft `SHEET-TEXT-4.md` (14:24 UTC).* Its theorem is a correct short version of Theorem D (I) and Corollary E. Its label line, "Answered positively (AI-generated proof, audited by AI, not checked by a human)", is acceptable to me only if it is tied to the question of 2008, and if the paragraph "What this answers, and what it does not answer" and the sentence that the theorem on the eigenvalues "was audited, but not reconstructed independently" stay directly below it. I did not check what the draft says about the other proof.

**Public sentences that I accept word for word:**

> (S1) For every integer p >= 1 and i.i.d. potentials V with a bounded density of compact support we give a proof (AI-generated, internally audited, not refereed) that for all sufficiently small hopping eps != 0 and almost every V the equation i u_t = (eps Delta+V)u + lambda|u|^{2p}u, lambda != 0, on Z^d has small, exponentially localized solutions that are almost periodic in time with infinitely many rationally independent frequencies; they are built on an infinite but sparse set of Anderson modes, and the proof uses a Diophantine theorem for Anderson eigenvalues of the same project that has been audited twice but not independently reconstructed.

> (S2) This answers the question of Bourgain and Wang (2008) on almost-periodic solutions in the sense of infinitely many frequencies; tori of full dimension, that is, almost-periodic solutions on the full set of frequencies as in Bourgain's list of problems of 2006, remain open.

(S2) should not be used without (S1).

**Not acceptable in public:** "solved" without the four items; "for every hopping in dimension one"; "full-dimensional tori" or "most initial data"; "the first quasi-periodic solutions for a fixed potential"; "uniformly in V"; every sentence that hides that the proof was made and checked by AI agents only.

## 8. What I could not check

- *Froehlich-Spencer-Wayne 1986*: not accessible (closed access; no copy in the repository). Section 4.2 must be read before anything is published.
- *Poeschel 2002, Geng-Xu 2013, Geng-Sun-Wang 2023 and 2026*: only abstracts and bibliographic data. If one of them contains more than its abstract says, the credit in 5.2 and 5.3 changes, not the proof.
- *(P4)*: taken as given, as the task allows. I checked the quotation and that the hypotheses fit, and I read the two audit reports. When my audit was complete I also read the proof of Theorem B (iii) once from beginning to end (Lemmas 1 to 4, Proposition 5, Lemma 6, the Borel-Cantelli argument), followed every estimate by hand and found no error. This is one reading of a given text by an AI agent, not a third audit and not a reconstruction, so the label advice does not change.
- *(L)*: checked in lecture notes, not in the original papers.
- *Novelty*: a search without a hit does not prove that nothing exists.
- *Nature of this check*: one AI agent, by hand, with small scripts; no formal verification, no human check. I reached this verdict before I knew the result of the parallel audit `AUDIT4-KAM.md`. I have not read that report; I saw the printed output of two of its scripts after my own passes, and later its result ("valid, no gap") in `SHEET-TEXT-4.md`.
- *The paper draft* `papers/p218-almost-periodic-solutions-random-nls.tex` was not part of this audit. The verdict is about `CONSTRUCTOR4.md` only.
