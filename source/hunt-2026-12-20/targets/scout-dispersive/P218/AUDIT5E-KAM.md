# AUDIT5E-KAM: independent hostile audit of Theorem E (all modes except a set of density zero, p = 1)

Independent sub-agent, 22 December 2026. AI audit of an AI-generated proof; no person has checked this text. FINAL VERSION, 17:35 UTC. The first version was sent at 17:04 UTC; its text (stamped 17:06) is `audit5e-kam/AUDIT5E-KAM.first-version.md`, sha256 b2bee396.... The verdict is the same. The changes are listed in Section 11.

Audited text: `audit5/CONSTRUCTOR5-section11-frozen-1623.md` (sha256 d7c6877c9582bc4380c77e7afa7311e8bfd546bc069e4696c00ac59307aa51b9), Section 11, read five times completely (twice before the first version, three times after it).
Also used:
- `audit5/CONSTRUCTOR5-frozen-1410.md` (a0b25a68...) and `audit5/CONSTRUCTOR5-section10-frozen-1500.md` (e3de7069...): Lemmas 1, 2, 5, 5', (2.1)-(2.3), Prop. 15, (10.1), (10.5), Lemma 17, Section 5. I rederived them for AUDIT5D-KAM.md and read them again.
- the source of (P5), `papers/p218-eigenvalues-anderson-model-nonresonance.tex`. For the first version I read lines 1-850 of version 424d00b2; the present version bf9d1e51 (16:43 UTC) differs only in the introduction, credits and one explanatory sentence, not in Theorems 3, 4 or their proofs (I compared the two files). For the final version I read the complete proof of Theorem 3(iv) a second time in bf9d1e51 (its lemmas on two free sites, the algebraic identity, averaging, Minami, Green function, neighbours, cubes, one parameter, gaps, and its proposition for finite volume). I found no error.

The first version was written without any knowledge of the work of the second auditor. After it was sent I read his folder `audit5e/` and his report `AUDIT5E.md`; Section 11 compares the two audits.
My scripts and their outputs: `audit5e-kam/scripts/` (Section 6). All computations in Section 6 are my own. What I opened of the literature: `audit5e-kam/refs/LITERATURE.md`.

## 0. Verdict in short

**Theorem E is VALID WITH MINOR FIXES.** I assumed that it contains an error and tried to find it at the ten places of the order and elsewhere. I found no error and no gap in the proof of (i)-(v). The fixes concern one missing clause, one missing half-sentence, and two remarks that say more than the text proves:

1. (G2), (G3): (P5) speaks about *different* eigenvalues. One clause must say that H_{B_m} and H_{Bh_m} have simple spectrum almost surely.
2. "Density" in 11.8: the upper bound for the number of all modes with |x_n|_inf <= R needs Lemma 20(b) for the complement of the set in its ring. The upper bound printed in Lemma 20(b) has a factor 2 and is not enough.
3. Remark 1 (the excited modes are eigenmodes of H on Z^d) is true, but the text gives only the idea. It needs a written proof of about half a page before it is said in public (Section 3, place 9).
4. Remark 2 (d = 1, every eps != 0) is not proved. I see no obstacle, for all laws of V that Theorem E admits (place 10; this is stronger than in my first version), but it must stay out of every theorem until it is written.

The three most serious points (none is an error):
- **Density one is not the full set.** Bourgain's question of 2006 asks for tori of full dimension. Theorem E does not give them (Section 2).
- **Everything rests on (P5)** for linear forms in up to M = 2J >= 12,918 eigenvalues. This theorem is AI-generated and not refereed. I went through its proof for linear forms and found no error.
- **The result is purely qualitative.** The proof as written needs |eps| <= 1.26*10^{-6} for d = 1 and V_x uniform on [-1,1] (from q = 2d(1+4D_0)|eps|^{1/2} <= e^{-5}). L_0 is astronomically large. For beta = 1/2 it is at least about 2^87 even if all constants of (P5) are ignored. The proof of Theorem 3(iv) of the eigenvalue paper gives for M eigenvalues the constant exp(C'M^{d+1}log(M+1)), C' not computed. With C' = 1, and with the exponent 10kap_2 in the comparisons of 11.1, L_0 must be at least about 2^110 for d = 1 and 2^139 for d = 2 (script h). The second auditor finds 2^280 with generous constants. So the solutions of the theorem are extremely small.

## 1. Claim as stated (shortened)

i du_x/dt = eps(Delta u)_x+V_xu_x+lam|u_x|^2u_x on Z^d; V_x independent, density <= D_0, |V_x| <= V_*; H = eps Delta+V.
R_m = 2^mL, Lam_m = {|x|_inf <= R_m}, rings B_m = Lam_m\Lam_{m-1} (a partition of Z^d), ell_m = R_m^{(1+beta)/2}; (E_n, psi_n), n in NN_m, eigenpairs of the restriction of H to B_m, x_n centre of psi_n.
There is eps_0(d,D_0,V_*) > 0 such that for 0 < |eps| <= eps_0, lam != 0, beta in (0,1), almost every V and all large L = 2^i the following holds with S = {n : dist(x_n, Z^d\B_m) > ell_m} and rho_n^0 = exp(-R_m^beta/300):
(i) S has density one: the missing fraction up to radius R is O(R^{-(1-beta)/2});
(ii)-(v) for tau in a set of product measure >= 1-L^{-1/2} in [1,2]^S and rho_n = tau_n rho_n^0 there are omega in R^S, rationally independent, |omega_n-E_n| <= (rho_n^0)^{1/2}, and a continuous injective U : T^S -> l^2 such that U(theta+t omega) solves the equation, is Bohr almost periodic, has orbit closure U(T^S) homeomorphic to T^S, |<psi_n,u(t)>| >= rho_n^{1/2}/2 for all t and all n in S, non-zero Fourier-Bohr coefficient at e^{-i omega_n t}, |U(theta)_x| <= C exp(-|x|_inf^beta/601), sup||U|| -> 0 as L -> infinity.

## 2. Does it answer the question of the sheet? Wording that I accept

| Question | Theorem E |
|---|---|
| Bourgain-Wang 2008, end of Section 1: almost-periodic solutions ("infinite number of frequencies") for eps != 0 | Yes, for p = 1 (already answered by Theorems A and D of the same author for every p) |
| Bourgain, Illinois J. Math. 50 (2006), p. 184, problem (b): "Suppose eps != 0 [...] Construct [...] almost-periodic solutions (on a full set of frequencies)". On the same page: "invariant tori of full dimension (i.e., almost periodic solutions on the full set of frequencies)" (read in full by the auditors of AUDIT4.md and AUDIT5.md) | **Not in this form.** All modes are excited except those centred in the shells { abs(abs(x)_inf-R_m) <= ell_m }. These are infinitely many modes, of density zero. "Almost" in the sense of density is the exact distance to the question |
| Bourgain-Wang 2008: "Diophantine properties of Anderson eigenvalues" | Used, not proved here: this is (P5), from the paper on eigenvalues |

**Sentences that I accept in public** (with the usual words: AI-generated, audited by AI agents, not refereed):

> For the cubic equation (p = 1) with independent bounded V_x that have bounded densities, small hopping 0 < |eps| <= eps_0, every lambda != 0 and almost every V there are exact solutions, very small and almost periodic in time, in which a set of modes of density one is excited at the same time, with rationally independent frequencies and actions that decay like exp(-c|x|^beta), beta < 1. The modes are the eigenfunctions of H = eps Delta+V restricted to dyadic rings. The modes centred in thin shells around |x| = 2^m L, a set of density zero, are not excited. So this comes close to, but does not answer, Bourgain's question of 2006 about almost-periodic solutions "on a full set of frequencies". The proof uses a quantitative non-resonance theorem for tuples of Anderson eigenvalues.

After Remark 1 is written out one may add: "Up to exponentially small errors these modes are eigenfunctions of H on Z^d, different ones for different n. Every fixed eigenfunction of H is excited in these solutions for all large L; no single solution excites all of them." (The second sentence is an observation of the second auditor. It is correct: B_1 is the full cube of radius 2L, so for large L a fixed centre is at distance > 2ell_1 from its complement, and step 5 of place 9 applies.)

Not acceptable: "solves Bourgain's problem", "all modes", "full-dimensional tori", "for every eps in dimension one", "for general or typical initial data", and "density one" without the word "ring" or a proof of Remark 1.

## 3. The ten places of the order

**Place 1, (P5) in (G2), (G3): OK, with fix 1.**
- *Regular sets.* Let x be in B_m, m >= 2, say R_{m-1} < x_i <= R_m. The box {R_{m-1} < y_i <= R_m, |y_j| <= R_m for j != i} lies in B_m, contains x and has all sides >= R_{m-1} >= L. The same with Lam_{m-2} in the place of Lam_{m-1} for Bh_m; B_1 and Bh_2 = Lam_2 are cubes. For d = 1 a ring is a union of two intervals; the definition of regular does not need connected sets, and the new version of the paper says so. L_0(m,d,s) of the paper is a constant for fixed M = 2J. Brute-force check: script d.
- *Finitely many vectors.* The coefficient vectors c in Z^j, j <= 2J, |c|_1 <= 2J, form a finite set that does not depend on m. (P5) treats all choices of the j eigenvalues at once. So P(V violates (G2) or (G3) at m) <= C R_m^{bd-s kap_2} <= R_m^{-1}, and the sum over m is <= C/L, summable over L = 2^i.
- *Better reference.* Theorem 3(iv) of the paper gives P <= C(|Lam|^b eta)^s for every s < 1/4, b > 2M+5, for the same sets. It is stronger than Theorem 4(iii), which the author cites, its proof is shorter, and only here the constants are controlled in M. I checked this proof twice (see the head of this report).
- *Size of the constants (corrects my first version, which ignored them).* The proof of Theorem 3(iv) gives C = exp(C'M^{d+1}log(M+1)), C' not computed, and regular sets with L_0(M,d) <= C'M^{d+1}. For beta = 1/2, M = 2J = 21,510 this is exp(4.6*10^9 C') for d = 1 and exp(10^14 C') for d = 2. The number of integer vectors c with |c|_1 <= 2J is about 10^{16,465}, which is much less. The text hides both numbers in "C R_m^{-1}" and "C/L". This is correct for almost every V and all large L. But if one wants failure probability <= R_m^{-1} with a constant 1, they must go into kap_2. Then kap_2 is not 5*10^4 (d = 1) but about 2.5*10^8 C', and 4*10^12 C' for d = 2 (script h). No statement of Theorem E changes, only the size of L_0.
- *Simple spectrum (fix 1).* The eigenvalue paper has the sentence itself, at the end of its lemma of Minami: for finite Lam "almost surely all eigenvalues of H_Lam are simple". One reference is enough.
- *Laws.* (P5) needs only independent V_x with densities <= rho and supports in one interval [-W,W], W >= 1. Equal laws are not needed. This is what Theorem E assumes.
- *Rate 4 in (G1).* Lemma 1 expands along paths inside the finite set and uses the l^1 distance of Z^d; it does not need a convex or connected set. q <= e^{-5} gives P(S(x,y) > te^{-4|x-y|} for some x,y) <= |B_m|^2D_0|I|/t. With t = (1+D_0|I|)|B_m|^2R_m <= R_m^{2d+2} this is <= R_m^{-1}. OK.

**Place 2, the new twist: OK.**
- *Identity.* For complex a_n the mean of |sum a_ne^{i phi_n}|^4 over the phases is 2(sum|a_n|^2)^2-sum|a_n|^4. So the mean of K_4 is (lam/2)<I,(2T-diag T)I>, and ((2T-diag T)k)_{n0} = 2sum_x psi_{n0}(x)^2 sum_n k_npsi_n(x)^2-T_{n0n0}k_{n0}. A normal mode a contributes 2lam T_{an0} to the derivative of Omega_a, without the diagonal correction, since a != n0. This gives (11.13) with the full D_x.
- *Explicit constants.* Case 1: |D_x(V*)| >= kap/(4|B_q|), so >= kap/(4.1|B_q|) on the cell (variation <= kap R_q^{-2d-8}), minus the errors (11.12) and 2e^{-ell_{q-1}}: >= kap/(6|B_q|). Case 2: |D_x| <= kap/(3.9|B_q|) on B_q for the whole cell. Then |2sum psi_{n0}^2D_x| <= 2kap/(3.9|B_q|), T_{n0n0} >= 1/|B_q| by Cauchy-Schwarz, so the bracket is >= (1-2/3.9)kap/|B_q| = 0.487kap/|B_q|; after the errors 0.4, then 1/3.
- *n0 in an inner ring q < m.* V_x with x in B_q moves the changes of the stages >= q; their sum is <= R_q^C e_q kap. tau_{n0} moves the same changes; they are in d^2, with Lipschitz constant <= R_{q+1}^Ce_q kap << rho_q^2. Nothing else depends on it.
- *Many components of the same size.* All error terms are bounded by kap = max|k_n| times the number of modes in one ring times e_q or rho_q^2, never by |k|_1. The first index with |k_n| = kap is a legitimate choice.
- *Normal frequencies.* psi_c of a block Y_{q+1} has a part in B_q and a part in B_{q+1}. In the direction V_x, x in B_q, and in tau_{n0} only the part in B_q enters, and Lemma 23(b),(c) give this for both rings. The terms ±psi_a^2 ± psi_b^2 are included in D_x, so they cannot destroy the dichotomy: it is a statement about D_x, not about k alone.
- *Function of the cell and of k only.* Yes. The case is decided by D_x(V*) at one fixed point V* of the cell, and D_x contains no tau.
- *Hostile test.* I searched for the worst REAL vector k (|k_n| <= 1 = k_{n0}, with and without ±mu_a±mu_b) by linear programming, on rings with up to 320 modes. The normalized speed, which the proof needs to be >= 1, was always >= 17. In the extreme case (an eigenbasis with two constant profiles, D = 0) it is 2, where the proof uses 0.97 (script b).
- *Examples.* Resonant pair psi_1^2 = psi_2^2 = (1/2,1/2), k = (1,-1): D = 0, amplitude speed -lam/2. k = (2,-1,-1,0) in script f: the amplitude speed is almost 0 (0.08), and V gives the speed 0.80. So both cases are needed.

**Place 3, size of the second twist: OK.** gam_{m,nu} <= gam_{m,0} = e_m^{1/100} = rho_m^3 for all nu, and rho_q >= rho_m for q <= m. So a step removes, for one label, at most R_m^C rho_m^3/(|lam| rho_m W_k) = R_m^C rho_m^2/(|lam| W_k) in tau_{n0}. The twist is divided out once, uniformly in k, and sum_k 1/W_k <= 2 by (11.7). The number of cells that V_x meets is <= 2V_*/h_{m+1}+2, a power of R_m. Total <= R_m^{-1}. The constant depends on 1/|lam|; the text says that C may depend on lam.

**Place 4, normal form and Lemma 22: OK.**
- I rederived (11.2), the induction with G_{j+1} = R_m^CG_j, the flows, and (11.6). The number of terms is inside the norm |||.|||. J is fixed, so G = R_m^{kap_5}.
- Table of all terms of P' (e_m rho_m = rho_m^{301} is needed; r between e_m^{v_*} and e_m^{1.7}):

| Terms | Bound |
|---|---|
| degree 2i > 2J | C r^{-2}(Gq^2)^J <= rho_m^{0.79J-600v_*} <= rho_m^{302}; with the true exponents v_m the reserve is much larger (rho_m^{5017} for beta = 1/2) |
| degree <= 2J, a non-active factor and a factor q_n, n in S | R_m^Cr^{-2}e^{-ell_m/2} |
| degree <= 2J, a non-active factor, only z-factors | R_m^Cr^2 (no factor r^{-2}, because there is no theta and no y) |
| Z, at least two factors y_n, abs(z_a)^2 | R_m^Cr^2 <= R_m^C rho_m^{1020} |
| z_a conj(z_b) q_n conj(q_{n'}), z_az_b conj(q_n q_{n'}), a and b active shell modes | absent: they are not functions of the actions, so the normal form has removed them |

  So the danger named in the order (shell modes that are not opened) does not exist: active shell modes take part in the normal form, and the modes that do not take part are at distance >= ell_m/2 from S.
- Script c does the algebra for a ring with 6 modes, 3 opened, J = 3: the coefficients of degree <= 2 that contain only active modes scale like rho^4 and rho^3 (tail only), those with a non-active mode like rho times a small overlap. The gap between them is visible.

**Place 5, shell blocks: OK.** Err consists of the hopping terms in which one of the two modes is not in the block; one of them is at distance >= ell_{m-1}-1 from the interface, so ||Err|| <= R_m^Ce^{-4ell_{m-1}}. Weyl's inequality at the point V° of the cell gives the gaps g_m/2. ||dP_c|| <= 4g_m^{-1}||dB||. For d mu_c^0/dV_x I checked that the term with d psi_a/dV_x vanishes up to Err, because psi_c is an approximate eigenvector and has norm one. (c): if a is active, all its couplings are <= R^Ce^{-ell_q}, so either eta_c(a) is small or E_a is close to mu_c, and by (G2) this happens for at most one active a of the ring q. e^{-ell_{m-1}} is smaller than every power of rho_m and e_m, because (1+beta)/2 > beta. Numerically: script b, and script d(6) for the spectrum.

**Place 6, dependence: OK.** I went through (11.11) again:

| Quantity | depends on |
|---|---|
| E_n, psi_n, T, x_n, S^(q) (n in ring q) | V on B_q (x_n, S^(q): on its cell only) |
| Z_n | V on B_q, tau_l with l in S^(q) |
| B_q^0, mu^0_c | V on Bh_q |
| D_{q,a}, a in out_{q-1} | V on Lam_{q-1}, tau_l with l in S_{q-1} |
| changes of stage q' | V on Lam_{q'}, tau_l with l in S_{q'} |

  V_x, x in B_{q'}, enters omega_n, n in S^(q''), only through Z_n (q'' = q') or through changes of size e_{max(q',q'')}. Prop. 27: fix nu and the label, then all variables but one. The sizes h_{q+1} do not depend on m, so a cell of Lam_{m+1} restricts to a cell of Lam_m. V_x is independent of the other V's with density <= D_0; tau_{n0} is uniform. A line in the direction V_x can leave the admissible cells; there is nothing to estimate outside. OK.

**Place 7, boundary terms and rotation: OK.** After (11.3) the hopping between B_m and B_{m+1} is the sum of zz' (in the block), conj(z_a)v_{x'} (= Y), conj(v_x)u_{x'} (= P_m^e); nothing is lost. Lemma 25: |psi_a(x)|/w_m(a) <= R_m^C exp(-4(d^+(a)-1)-ell_m+d^+(a)) <= R_m^Ce^{-ell_m} for d^+(a) <= ell_m. The rotation costs a factor R_{m+1}^C in the radius and in the norm; kap_4 is chosen after kap_2, kap_3, kap_5, so R_{m+1}^{kap_4/2} pays for it, and it changes v_m by at most 1/100. w_{m+1} = 1 on the block, so the weight does not see the rotation. Script f tests all these terms.

**Place 8, end of the proof: OK.** (11.14)-(11.16) rederived. dist is the sup distance on T^S; the sum over m' of |S_{m'}|e_{m'}^{0.7} is finite and small. Independence: for fixed k, |k.omega| >= rho_m^3/W_k-3|k|_1e_m > 0 for large m. Borel-Cantelli with CL^{-1/2}, L = 2^i. Density: with fix 2. For beta = 1/2 the missing fraction is about 4.9R^{-1/4} (d = 1) and 4.3R^{-1/4} (d = 2) (script d). As R >= L >= 2^87, it is at most about 1.4*10^{-6} at every scale of the theorem. (My first version said here "density one is reached very slowly". The exponent is small, but this sentence was misleading.)

**Place 9, Remark 1: true, but not proved in the text.** The following steps close it; (P2) of the first message (localization on Z^d) and (G2) are enough, (P3) and (P4) are not needed.
 1. Almost surely H has pure point spectrum, and its eigenfunctions satisfy |phi_j(y)| <= C_V(1+|y_j|)^Ae^{-4.5|y-y_j|} with centres y_j (from E Q(x,y) <= Cq^{|x-y|}, q <= e^{-5}).
 2. For n in S^(m), ||(H-E_n)psi_n|| <= R_m^Ce^{-4ell_m}. So psi_n is, up to R_m^Cg_m^{-1}e^{-4ell_m}, in the range of the spectral projection of H for [E_n-g_m/10, E_n+g_m/10].
 3. Eigenfunctions phi_j with |y_j-x_n| > ell_m/2 have overlap <= R_m^Ce^{-2ell_m} with psi_n, summed over j.
 4. If |y_j-x_n| <= ell_m/2, then phi_j restricted to B_m is an approximate eigenfunction of H_{B_m} with error <= R_m^Ce^{-2.25ell_m}. The eigenvalues of H_{B_m} have gaps >= g_m, so all such phi_j in this energy window are close to psi_n; two orthogonal ones cannot be. So there is exactly one, and ||psi_n-(±phi_{j(n)})|| <= e^{-ell_m} for m >= m_0(V).
 5. Different n in S give different j(n), because the psi_n are orthonormal. Every phi_j with centre in B_m at distance > 2ell_m from the other rings is hit, by the same argument in the other direction.
 6. |<phi_{j(n)},u(t)>| >= rho_n^{1/2}/2-e^{-ell_m}||u|| >= rho_n^{1/2}/3, because e^{-ell_m} << rho_m^{1/2}.
 For all n at once (not only m >= m_0(V)) take L >= L_1(V), since R_m >= 2L. Script d compares: with eps = 0.3, d = 1, the distances are <= 2.2e-4 and the map n -> j(n) is injective.
 Details that I checked after the first version. By Fatou's lemma the bound of Lemma 2 for cubes gives E Q(x,y) <= D_0|I|q^{|x-y|} on Z^d, so almost surely Q(x,y) <= C_V(1+|x|)^{d+1}e^{-4.5|x-y|} for all x, y; this is step 1. In step 3 the number of centres y_j in a ball is bounded by a power of its radius and of |x_n|, so the sum over j converges. In step 4 the distance from y_j to the complement of B_m is > ell_m/2, which gives 4.5 ell_m/2 = 2.25 ell_m.
 The second auditor gives another proof. It uses the gaps between the eigenvalues of H on Z^d with centres in Lam_{m+1} (the infinite volume theorem of the eigenvalue paper for k = (1,-1)) in place of the gaps of H_{B_m}. I read it; it is also correct. The proof above needs less input. Either one is good enough for the text.

**Place 10, Remark 2 (d = 1, every eps != 0): not proved in the text; I see no obstacle, for all laws of V in Theorem E.**
- *What changes.* (G1) holds with a rate mu > 0 instead of 4 if the finite-volume bound (KS) E sum_n|psi_n(x)||psi_n(y)| <= Ce^{-mu|x-y|} holds for all intervals, with C and mu independent of the length (a ring is two intervals, and H_{B_m} is a direct sum). Then all exponents in weights, diam and ell_m are scaled by mu/4, and R_m^beta << ell_m stays true. (P5) needs neither localization nor small eps, only bounded densities with bounded support. (G3) is (P5) only. Good sites of Section 1 are not used in Section 11. So (KS) for the rings B_m is the only new input of Theorem E; Remark 1 needs it also for cubes.
- *(KS) for equal laws* is the theorem of Kunz and Souillard (the eigenvalue paper cites Damanik's survey, Section 4.1).
- *(KS) for different laws.* Theorem E does not assume equal laws. My first version said that I know no reference. Damanik and Gorodetski (arXiv:1510.07349, Section 2) write the method for independent V_x with different laws and in finite volume: the formula for E sum_n|psi_n(x)||psi_n(y)| as an integral over E of <T_1...T_{n-1}S_n..., ...>, with the density r_j of each site in its own factor. They remark that "the identical distribution of the random variables is absolutely unnecessary for this method". They state the bound only for rescaled copies of one density. What is missing is a contraction constant that is uniform over all densities r <= D_0 on [-V_*,V_*]. It exists, by a short argument: write T_j = K_jU, K_j = convolution with r_j, (Uf)(x) = |x|^{-1}f(1/x), P = projection on |k| <= kappa. PUP contains no law, and its norm tends to 0 for kappa -> 0. If ||PUP|| <= 1/4 and |r_j^(k)| <= s < 1 for all j and |k| >= kappa, then ||T_jT_{j-1}||^2 <= 1-(1-s^2)/4. And s < 1 uniformly, since a density <= D_0 on [-V_*,V_*] cannot concentrate on the maxima of cos(kx-phi). Script g3 checks the kernel of PUP, finds ||PUP|| = 1/4 at kappa = 0.059, and gives an explicit but tiny rate, for example mu >= 5*10^{-5} for eps = 1 and the uniform law on [-1,1]. Computed on a grid (script g4), ||T_jT_{j-1}|| is 0.963 for this law at every E, which gives the rate 0.0187 for every chain; for three other pairs of laws the norm is 0.92, 0.95 and 0.99. The spectral radius of T_E at E = 0 gives 0.020. The direct simulation in script g2 gives local rates that decrease from 0.037 to 0.023 at distances 20 to 160 and do not depend on the length of the interval (200, 400, 800). The same holds for two examples with laws that depend on the site.
- This argument is mine, it is not in the audited text, and nobody has audited it. So for a statement about d = 1 the author must write (KS) with a proof or assume equal laws.
- *Every d.* I agree with the second auditor: the natural form of Theorem E has the hypothesis "(KS) holds for the rings B_m with constants that do not depend on m" in place of |eps| <= eps_0.

## 4. Attempts to break the claim

1. **A resonance that neither V nor one amplitude can remove.** This would need a k with all D_x small on the ring of the largest component and T_{n0n0}k_{n0} compensated by 2sum psi_{n0}^2D_x. Cauchy-Schwarz excludes it, also with ±mu_a±mu_b. The linear programs of script b look for exactly this.
2. **The amplitude twist as a statement about derivatives only.** The set Pi of parameters can be full of holes. d^1 is defined and C^1 on the whole segment tau_{n0} in [1,2] (it uses only constant data of earlier stages), and d^2 is Lipschitz on Pi. So the inequality holds for any two points of Pi on a line. OK.
3. **Change of the direction inside a line.** On a line in V_x the potential runs through many cells, and in each of them another direction may be prescribed. BB is split into the parts BB_x and BB_tau according to the cell, and each part is estimated on its own lines. OK.
4. **k = 0.** Omega_a-Omega_b inside a block or inside out_m: gap g_m/4. In different blocks: psi_b has mass >= 1/2 at its interface, where psi_a^2 <= e^{-ell_{q-1}}, so some V_x moves the difference with speed >= 1/(3|Bh_q|). Three blocks cannot be involved, since only two normal frequencies occur.
5. **Nearly equal eigenvalues in different rings.** (G2), (G3) say nothing about them. They are ordinary small divisors, removed by Prop. 27. Script f, case 1 (|E_6-E_1| about 0.005 across the rings): same speed of convergence.
6. **Both members of a resonant pair excited.** This was forbidden in Theorem D and is the new feature. Script f, case 0: two such pairs, one in each ring, with weights (0.6,0.4) and (0.57,0.43). The torus is correct to 1e-12.
7. **Infinitely many modes.** |||.||| is a sum over all monomials, bounded by R_m^C through localization; J does not depend on m. LL_m <= exp(R_m^{beta/2}) with sigma_n = Str_q/(100(m-q+1)^2) (script a: from L = 2^87 on for d = 1, beta = 1/2, for all m).
8. **Circular constants.** eps_0; beta; v_*, J; (P5) for M = 2J; kap_2; kap_3; kap_5; kap_4; kap_1; kap_0; L_0. J depends only on beta. No circle.
9. **Domain of the normal form.** |q_n| <= rho_m^{0.4}, also for complex angles, against G^{-1} = R_m^{-kap_5}. OK.
10. **Reality.** Real coefficients of K_4 give chi_j with coefficients i times real numbers, and brackets preserve real coefficients. So [R] is real and the normal form is elliptic. OK (script c: imaginary parts 0).
11. **A case in which the theorem must be false.** For V = 0, d >= 3 and fixed eps every small solution in l^2 of the cubic equation disperses: Stefanov and Kevrekidis, Nonlinearity 18 (2005), Theorem 3 (sigma = 1 >= 3/d), give a finite space-time norm, so there is no small almost periodic solution except 0. A proof that did not use the randomness of V would prove too much. The proof of Theorem E uses it in (G1), (G2), (G3) and in case 1 of Prop. 26, and (G1) fails for V = 0. OK.
12. **Weights across rings.** P_m must be small also with the weight w_m, which is as large as e^{ell_m} on out_m, although P_m contains terms from earlier rings. I went through the four parts of P_{m+1} once more: the earlier variables have weight 1; the variables of out_{m+1} enter P' and Y through Lemma 22 (both weights), and P_m^{bd} only through v_{x'}, x' next to Lam_m, which is small in both weights by the proof of Lemma 22(b) (dist(x',Z^d\Lam_{m+1}) >= ell_{m+1}, so w_{m+1}(b) <= e^{|x_b-x'|}). OK.

None of these attempts succeeded.

## 5. Step-by-step check

### 11, 11.1
1. **Rings, basis. OK.** The B_m are a partition, so (psi_n) is an orthonormal basis of l^2(Z^d).
2. **Comparisons "used without comment". OK.** R_{m+1}^C <= exp(R_{m-1}^beta/300000) and CR_{m+1}^beta <= ell_{m-1}/10 for L >= L_0, uniformly in m.
3. **(G1). OK.** Place 1.
4. **(G2), (G3). OK with fix 1.** Place 1.
5. **Cells. OK.** Good V has only admissible cells, because V itself is the point V°.
6. **Lemma 20(a). OK.** On |E-E_n°| = g_m/4 all other eigenvalues are at distance >= 3g_m/4, so |G°| <= 4g_m^{-1}R_m^{2d+2}e^{-4|x-y|}. The Neumann series needs a|B_m|h_m <= 1/2. psi_n(x) = P_n(x,x_n)P_n(x_n,x_n)^{-1/2} is smooth on the cell, and dE_n/dV_x = psi_n(x)^2.
7. **Lemma 20(b). OK.** Upper bound 2|Y_+|, lower bound |Y_-|-1.
8. **Types of modes, (11.1). OK.** d^+ and d^- are 1-Lipschitz in x_n. in_1 is empty.

### 11.2
9. **Bracket inequality, (11.2). OK.** D <= 2D', so D+2i(j-1) <= 2(j-1)(D'+i) <= 2j(D'+i) for j >= 2, and the product is <= (4j^2X)^l l! binom(D'+l-1,l).
10. **Induction. OK.** Degrees below 2j do not change; monomials with a non-active variable keep it, since chi_j has only active variables. {H_2,chi_j} = -K'. The sum over (i',l) has at most i-1 terms.
11. **(b), flows, reality. OK.** q_n∘Phi^B is obtained by exp(ad chi_2), then exp(ad chi_3), ... in this order. The sup bound of the vector field <= 2jX(2G^{-1})^{2j-1} uses that |||.||| is a sum of absolute values.

### 11.3
12. **(11.3), (11.4). OK.** Z_{2i} contributes G^{i-1}i^2(2rho_m)^{i-2} to second derivatives.
13. **(11.5). OK.** The series of (rho_mtau_n+y_n)^{1/2} converges for |y_n| <= rho_m/4; e^{Str_m} = rho_m^{-1/10}; rho_m^{1/2-1/10} = rho_m^{0.4}. The y-derivative gives rho_m^{-1}q, harmless against r^{-2}.
14. **(11.6). OK.** At most two weights occur, and after two derivatives at least two factors remain (D >= 4), so exp(2diam) pays for them.
15. **Lemma 22(a). OK.** Table in place 4.
16. **Lemma 22(b). OK.** 4(ell_m/2-1) = 2ell_m-4 against 1.5ell_m; with weights 4-2 = 2 remains in the exponent, 2(ell_m/2-1) = ell_m-2 against ell_m/2.

### 11.4
17. **Lemma 23(a). OK.** 18. **(b). OK.** 19. **(c). OK.** Place 5. The third claim of (b) uses |x-x_a| >= 2ell_m-ell_{m-1} >= ell_m.

### 11.5
20. **(11.7). OK.** sum_n R_{q(n)}^{-d-1} <= 3^d/L (script a: 1.5/L, 3.5/L, 7.6/L for d = 1, 2, 3).
21. **Prop. 24. OK.** With diagonal N_0 each coefficient has its own divisor, so weights play no role. |1/D|^* <= W_k/gam+(W_k/gam)^2(2+|k|)Q. Exponents 1-0.02-0.08 = 0.9; 1.9-0.6 = 1.3 and 1+0.3 = 1.3 against 1.25. Terms with k = 0 and degree <= 2 are 1, y_l, z_a conj(z_b) by gauge invariance.

### 11.6
22. **(11.9), strips. OK.** v_{m+1} = 2^{-beta}(v_m+1.2((5/4)^N-1))+t, 0 <= t <= 1/100. For beta from 0.01 to 0.99, v_m lies in [2, 250]; it is always below v_*. Total loss of a strip <= 0.3454 of its width (script a).
23. **LL_m. OK.** Attempt 7.
24. **(J_1). OK.** r_1 = e_1^2 is in the range of Lemma 22; in_1 is empty; P_1^e has norm <= R^Ce^{-1.5ell_1}.
25. **Stage m. OK.** The smallness condition e_m <= (sig/(Q LL_m))^{kap_0} holds since R_m^{beta/2} << R_m^beta. e_{m,N} <= e_{m+1}^2 is (5/4)^N >= 2^{1+beta}.
26. **Lemma 25. OK.** 27. **(J_m) => (J_{m+1}). OK.** Place 7. |D_a|^* <= R_m^Crho_m+2e_m <= rho_m^{1/2} is the hypothesis of Lemma 23.

### 11.7
28. **(11.12). OK.** 29. **(11.13). OK.** 30. **Prop. 26(a). OK.** 31. **Prop. 26(b). OK.** Places 2, 6 and attempts 2, 4. For q'-1 = 0 the text reads the index 0 as 1.
32. **Prop. 27. OK.** Place 3 and attempt 3.

### 11.8
33. **Almost every V, most tau. OK.** 34. **Domains, (11.14). OK.** 35. **Convergence, (11.15). OK.** 36. **Equation. OK.** Only omega.y and P'' have a gradient at (theta,0,0), u = 0 outside. 37. **Independence. OK.** 38. **Lower bounds, injectivity, (11.16). OK.** 39. **Density. OK with fix 2.**

### 11.9
40. **Remark 1: GAP in the remark (not in the theorem), fixable.** Place 9. 41. **Remark 2: unproved, as the author says.** Place 10. 42. **Remark 3. OK.** 43. **Remark 4. OK.** 44. **Remark 5. OK** as a description; no claim.

## 6. Computations

One core, `OMP_NUM_THREADS=1`. Each script has its output next to it.

| Script | What it tests | Result |
|---|---|---|
| a_parameters | all exponents for eight values of beta, recursion of v_m for m <= 4000 and its fixed points, J, range of r in Lemma 22, strips, (11.7), constants of Prop. 26, LL_m | all OK; J = 10755 for beta = 1/2; LL_m <= exp(R_m^{beta/2}) for all tested m (up to 20000) from L = 2^87, 2^53 (d = 1, beta = 1/2, 3/4), 2^94, 2^58 (d = 2) |
| b_twist | true rings, d = 1 (up to 161 sites) and d = 2 (441 sites), shell block between them: mean of K_4; Lemma 23(b),(c); (11.12), (11.13) by differences; worst real k by linear programming | mean of K_4: 4e-16. (11.13) with block frequencies: relative error 5e-10 to 2e-4 for eps <= 0.15, and 4e-2 for eps = 0.3, where the test rings are not much longer than the localization length. (11.12): <= 9e-3 max abs(k_n). Worst normalized speed 17.7 (needed: 1) |
| c_birkhoff | Lemma 21 and 22(a) by exact algebra, 6 modes, J = 3, a resonant pair in S | structure exact; Z_4 to 6e-17; error of the transformed Hamiltonian of order 10 in the amplitude, as it must be; sizes as in the table of place 4 |
| d_rings | regular sets; (G1) for distances <= 6; min over k of abs(k.E), abs(k)_1 <= 4, on rings; density; Remark 1; Lemma 23(a) | regular; bounds hold; power law with exponent 0.92 to 0.99 (the paper proves every s < 1/4); missing fraction times R^{(1-beta)/2} constant |
| f_two_rings (C++ and Python) | **the whole scheme end to end, two stages**: normal form in each ring, opening of eigenfunctions, KAM steps with diagonal normal operator, P_1^bd, Y, shell block, rotation, KAM steps on both rings; chain of 8 sites | see below |
| g, g2, g3, g4 (after the first version) | only Remark 2: uniform Fourier bound for densities <= D_0; decay of E sum abs(psi_n(x)psi_n(y)) on chains of 200 to 800 sites, laws that depend on the site; the contraction constant of Kunz and Souillard | numbers in place 10. The norm of T_jT_{j-1} (rate 0.0187) and the spectral radius of T_E (rate 0.020) agree with the trend of the simulated rates (0.037, 0.030, 0.025, 0.023) |
| h (after the first version) | number of the vectors c in (G2); kap_2 and the lower bound for L_0 with the constants of Theorem 3(iv); four values of beta, d = 1, 2, 3 | place 1. log2(L_0) for beta = 1/2 and C' = 0, 1, 10: 85, 110, 117 (d = 1); 87, 139, 146 (d = 2); 88, 168, 175 (d = 3) |

Script f. Rings {0,1,2,3} and {4,5,6,7}; S = two modes in each ring; two resonant pairs, both members excited; V_3-V_4 = 0.003 < eps, so that the block eigenvectors are mixed across the interface (0.576/0.424); eps = 0.01 and 0.02; rho_1 = 1e-4, rho_2 = rho_1^{2^{1/2}} as in the text for beta = 1/2.
- Errors of the KAM steps: e^{1.87}, e^{1.31} (stage 1), e^{1.77}, e^{3.60}, e^{1.20} (stage 2); claimed e^{1.25}. (The last exponent is lower because the terms are cut at a fixed relative size.)
- The torus U(theta+t omega) agrees with a direct integration of the equation: at t = 3000 the error is 1.2e-12 rho_1^{1/2} on ring 1 and 5.3e-11 rho_2^{1/2} on ring 2. The linear flow is wrong by 1.2e-2 on ring 1, which is the size of the solution itself; with the frequencies to first order in the actions the error is still 2.7e-5.
- Derivatives of the FINAL frequencies (after all steps of both stages) by central differences: for the pair k = (1,-1), d(k.omega)/d tau_n/(lam rho_n) = (-0.4408, 0.4385), formula (2T-diag T)k = (-0.4394, 0.4394). For k = (2,-1,-1,0): 0.078 against 0.081 in tau_0, and D_x gives 0.80 in V_0. The differences are of relative size rho_1/|E_0-E_1|, as they should be.

What these computations can and cannot show: they confirm the algebra, the twist and the mechanism on small systems. They cannot reach the regime L >= L_0; for this only the proof counts.

## 7. Fixes and remarks for the author

*Fixes (needed):*
1. After (G3): "Almost surely the operators H_{B_m}, H_{Bh_m} have simple spectrum (Minami's estimate); so (P5) applies to all tuples of different indices."
2. In "Density": "For the ring that contains R apply Lemma 20(b) to {|x|_inf <= R} and to its complement in the ring; since |NN_m| = |B_m|, the two lower bounds give |B_m n {|x|_inf <= R}|+O(R^{d-1}log R)."
3. Remark 1: write the proof (steps in place 9), or weaken it to "approximate eigenfunctions".
4. Remark 2: keep it outside of the theorem. If it is written, (KS) must be proved or cited for the laws of V in the statement (place 10).

*Remarks (not needed for correctness):*
5. Quote Theorem 3(iv) of the eigenvalue paper for (P5). For Theorem 4(iii) the paper says that the dependence of the constants on M is not controlled; for Theorem 3(iv) the proof controls it. The exponents are also much better: up to these constants kap_2 is about 5*10^4 and not 4*10^13 (d = 1, beta = 1/2).
6. L_0 depends on lam (through 1/|lam| in Prop. 27 and |lam|rho_qR^{-d} >> rho_q^2), and the null set of V depends on eps, lam and beta. One clause would make this visible.
7. S depends on V, beta, L, but not on tau and lam. For two powers of 2, L < L', the rings with m >= 2 of L' are rings of L, so the excited sets coincide outside a finite box.
8. The word "active" does the main work in Lemma 22(a): the shell modes between ell_m/2 and ell_m take part in the normal form without being opened. One sentence before Lemma 21 would help the reader.
9. In Prop. 26 kap means max|k_n|, elsewhere kap_i are constants. The text warns the reader, but another letter would be better.
10. Three proposals of the second auditor that I support: say that every fixed mode is excited for all large L (after Remark 1 is proved); state the theorem with the hypothesis (KS) in place of |eps| <= eps_0; give the size of J (about 10^4), so that nobody looks for physical sizes.
11. In 11.7 say that d^1 is defined on the whole interval [1,2] of tau_{n_0}, although Pi has holes (attempt 2 of Section 4).

## 8. Literature

The general picture is in AUDIT5D-KAM.md, Section 8, and has not changed: with hopping, all theorems that I know have finitely many frequencies; with infinitely many frequencies, all have a diagonal linear part (or live on the circle). I searched again after the first version and found no other proof with infinitely many frequencies at fixed hopping. Special points for Theorem E:

- **Froehlich, Spencer, Wayne, J. Stat. Phys. 42 (1986) 247-274.** Theorem E uses exactly the route that Bourgain and Wang describe in 2008 as "not feasible" because "no Diophantine property of the eigenvalues seems to be known at present": KAM theory in the basis of eigenfunctions. This makes Section 4 of FSW even more relevant than for Theorem D. If FSW contain a conditional statement (non-resonant eigenvalues imply tori), it must be cited. I could not read it. A person should do so before any word on priority. Aubry (arXiv:2212.05771, Section 3.1) describes the paper: the proof "holds only in some class models" (oscillators with random frequencies, coupled only by the non-linear term), and "They also conjecture that their theorem remains still valid in general for lattice Hamiltonian where the linear spectrum exhibits complete Anderson localization". Theorem E is a step towards this conjecture, for small actions, p = 1 and modes of density one. If this description is right, the paper should say so. Numerical evidence for such tori in the random DNLS: Johansson, Kopidakis, Aubry, arXiv:1007.1912.
- **Twist from the amplitudes.** The idea that the actions give the twist is not new. The closest recent example is Bernier and Procesi, arXiv:2610.26044 (19 October 2026): NLS on the circle without external parameters, invariant tori for every infinite set of tangential sites, also for all of Z. There the derivative of the frequencies in the amplitudes is the identity matrix up to a small matrix and a constant that gauge invariance removes (their Section 3.3.2). Here the matrix 2T-diag T can be far from diagonal, and the new point, as far as I know, is the dichotomy "V or one amplitude" for each k. They call a torus full-dimensional if it has no normal sites (Definition 2.3). The tori of Theorem E have infinitely many normal modes (the shells), so this word must not be used for them.
- **Bottini and Corsi, arXiv:2612.20670 (13 December 2026):** almost-periodic solutions for H = h(I)+eps f(theta,I) on the lattice Z, in action-angle variables, with a quantitative twist condition and strong analyticity. No random potential and no hopping.
- **Long times, not tori:** arXiv:2612.26818 (16 December 2026), second moment of the DNLS in d = 1 with random potential, hopping and non-linearity both small.
- **Cong, Liu, Zhang, Zhao, J. Stat. Phys. 193 (2026) 132** (pages 1-2 read). H = sum v_jI_j+sum I_j^2+P, P of short range; for every fixed v and most actions there are tori of full dimension, with actions exp(-ln^sigma|j|), sigma > 1. Their twist is also in the amplitudes, but it is the diagonal form sum I_j^2. Here the form is (lam/2)<I,(2T-diag T)I> with an overlap matrix T that is far from diagonal at resonant pairs; I do not know whether 2T-diag T is invertible with good bounds, and the author avoids this question by using V in the first case. In the eigenbasis P contains terms such as |z_j|^2Re(z_j conj(z_k)) of order eps, which are not small compared with sum I_j^2 and which the normal form of 11.2 has to remove first; for this one needs (P5). So Theorem E does not follow from what I can read of their paper. Conversely their tori are of full dimension and their actions decay more slowly, so in these two respects their result is stronger, for a model without hopping. The paper on Theorem E should compare the two. The second auditor read the reference list and the appendix, which are public, and saw no hopping there either. He adds an argument that I checked: a theorem for *every* fixed V cannot contain small solutions of our equation with a fixed hopping when d >= 3, because for V = 0 these disperse (attempt 11 of Section 4). So there is no conflict and, as far as one can see, no overlap. No arXiv version was found.
- **Localization for different laws, d = 1 (Remark 2):** Damanik and Gorodetski, arXiv:1510.07349 (finite volume, see place 10); Gorodetski and Kleptsyn, Comm. Amer. Math. Soc. 5 (2025) 81-143, and Zieber, arXiv:2512.18520 (infinite volume, other methods; I read only the abstracts and the main theorem of the first one).
- **Diophantine input.** (P5) for combinations such as E_1+E_2-E_3-E_4 in one box is claimed as new in the eigenvalue paper; I did not check this priority claim here.

## 9. What I could not check

- FSW 1986 Section 4 and pages 3 ff. of Cong-Liu-Zhang-Zhao.
- The proof of Theorem 4 of the eigenvalue paper (general sets). It is not needed: Theorem 3(iv) suffices, and I read its proof.
- The regime L >= L_0 by computation.
- The finite-volume bound of Kunz and Souillard in the original (only for Remark 2). I read the version of Damanik and Gorodetski.

## 10. Verdict

**VALID WITH MINOR FIXES** (fixes 1-4 of Section 7; fixes 1 and 2 are one sentence each and do not change any statement or constant; fixes 3 and 4 concern Remarks 1 and 2, not Theorem E).

The three most serious issues:
1. **Not the full set.** Theorem E excites all modes except infinitely many modes of density zero. It is not an answer to Bourgain's question of 2006 "on a full set of frequencies", and it must not be announced as one.
2. **Remark 1 is not proved in the text.** Without a proof the public statement must speak about the eigenfunctions of ring operators, not about "the eigenmodes of H". The proof is short; the steps are in Section 3, place 9.
3. **Dependence on (P5), with astronomical constants.** The proof needs non-resonance for tuples of more than 12,900 eigenvalues (21,510 for beta = 1/2). The theorem behind it has now three AI audits for linear forms (this one included), but no independent reconstruction and no human check. (Theorem E itself, with (P5) as a black box, now has a blind reconstruction, Section 11.) As written the theorem needs |eps| <= 1.26*10^{-6} (d = 1, uniform law on [-1,1]) and L of at least about 2^110. So it is a statement about existence, and its size has nothing to do with physical systems.

## 11. Final note: comparison with the other audit and with the blind reconstruction, changes

**Second auditor (`AUDIT5E.md`, first verdict 17:26 UTC): VALID, given (P5).** Same result; only the label differs. His "required" list contains my fixes 2, 3 and 4. The constants of Prop. 26 (0.487, 0.4, 1/3) and the table of Lemma 22(a) agree.
- Only in my report: the clause on simple spectrum (fix 1); the worst real k by linear programming; the two-stage end-to-end computation (script f); (KS) for laws that are not equal; the size of the constants of (P5).
- Only in his report, and I agree after a check: every fixed mode is excited for all large L; Minami's estimate is enough for (G3), so (P5) is essential only in (G2) for |k|_1 >= 4; a localization hypothesis in place of |eps| <= eps_0; a dynamical test of the normal form (errors of order 5.00 and 7.00 for J = 2, 3).
- Small differences: he asks for the localization bound on cubes, B_m and Bh_m; Theorem E needs it on B_m only. Our proofs of Remark 1 are different; both are correct.

**Blind reconstruction (`BLIND9-B.md`, sha256 800b3a5e..., 17:26 UTC).** An agent that saw only the statement and (P5) proves (i)-(v). I read this text once; that is a comparison, not an audit. Its route differs in the technique: potentials in complex polydiscs instead of cells, centres chosen by a threshold rule, truncated eigenfunctions with exact locality in place of weights, a cut-off in k with one non-resonance condition for 12 KAM steps in place of the products W_k. The essential steps are the same: Birkhoff normal form of a fixed order in each ring with divisors from (P5), rediagonalization of the shell modes, and the dichotomy (its Lemma E7 is Prop. 26 with G = PP^T). It found the same resonant pair with D = 0, and it adds an example in which the amplitudes alone do not suffice (two sites with sin^2(2 theta) = 2/3). So the statement of Theorem E, given (P5), now rests on two independent proofs.

**Changes since the first version (17:04 UTC).** Verdict, fixes and issues are the same. Corrected: the size of kap_2 and L_0 (the first version ignored the constants of (P5)); the sentence "density one is reached very slowly" (place 8); "I know no reference" for (KS) with different laws (place 10, now without a reservation for unequal laws); the law of V and the word "very small" in the public sentence. Added: details for Remark 1, attempts 11 and 12, literature, scripts g to h, a second reading of the proof of Theorem 3(iv).

With this note the audit of Theorem E is closed.
