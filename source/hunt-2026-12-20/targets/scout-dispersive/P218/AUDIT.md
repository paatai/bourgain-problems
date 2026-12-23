# P218, eigenvalues of the random Schroedinger operator on Z^d: hostile audit, round 1

Referee report, 22 December 2026 (UTC). Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`. The audited text and this report were both written by AI agents of the project. No person has checked either of them.

Audited file: `CONSTRUCTOR.md`, sha256 `56fdfac19b20e471ac2110f41bdf80991fadaa0b932a84058439adbfa92bf8bb` (state of 10:57 UTC). I worked on the copy `audit/CONSTRUCTOR_frozen.md`; when this report was finished the two files were still equal. Line numbers refer to this file. `NOTE.md` (11:31 UTC) contains two corrections by the author: one missing citation and a second proof of (c). I had found both points before I read the note. They are included in M2.

**History of this report.** The author read a first version (12:08 UTC) and wrote replacement texts for M1-M8 into `NOTE.md` (12:10 UTC, sha256 `2daf74e052b68b87abdd53c020d5c6fa08df18831d05fc1ddd08360dd991b5b1`). `CONSTRUCTOR.md` was not changed. In the present version I corrected some of my own statements; two of them had already been copied into the note. My comments on the replacement texts are at the end of Section 6.

**Not part of this audit:** `CONSTRUCTOR2.md` (a quantitative version) and `CONSTRUCTOR3.md`. Of the first I read only the statements and its Lemma 1, after my own analysis was finished; the second I did not read. If `CONSTRUCTOR2.md` survives an audit of its own, Sections 2.2, 6 and 7 of this report must be revised.

**Verdict: VALID WITH MINOR FIXES.** Lemmas 1 and 3, Theorem 1 (a), (b), (c) and Corollary 2 (i)-(iv) are correct as stated. I found no error and no gap in the proofs. The fixes concern scope, credit, quotations and side remarks. They change what may be said in public.

The three most serious issues:

1. **Scope.** The result is qualitative. The constant gamma in the Diophantine bound depends on the potential and on the chosen eigenvalues, without any estimate, and only finite sets are treated. Where the spectrum is dense pure point, no gamma > 0 works for all pairs at once. The missing information is exactly what a KAM construction needs. So "answers the qualitative part of these questions" (line 14) and "What this settles" (lines 157-158) promise too much.
2. **Credit and literature.** Missing or described too briefly: Liu-Wang, Theorem 3.5 (an explicit lower bound for |k.E| for special tuples, d = 1, probability >= 1-eps, published 2024); De Roeck-Huveneers-Prosniak, Theorem 5; Aizenman-Warzel, Lemma 3.2 (a quantitative finite-volume form of Lemma 1); Simon 1994, whose proof is the proof of (a); Klopp's decomposition for pairs; and arXiv:0809.0121, which claims, with an incomplete proof, a bound that would contain the linear part of Corollary 2 for d = 1. The novelty sentences (lines 153-155) must be changed.
3. **Statements around the theorem.** "Potentials with singular laws ... are not treated" (line 160) hides that (c) is false for some of them (Bernoulli laws, d = 1, large coupling). Quotations are cut or inexact (lines 11, 140-141). The text does not say that (b) is trivial unless the coefficients of the relation have sum 0.

**Suggested status:** the question of the sheet, almost-periodic solutions of the non-linear equation, stays open. For its second half (Diophantine properties) the result may be listed as audited partial progress, after the fixes M1-M5. Details in Section 7.

## 1. Claim as stated

H = eps Delta + V on l^2(Z^d), d >= 1, eps != 0 real. The V_x are independent and each law is absolutely continuous; the laws may differ and need not be bounded. Localization is not assumed. "Eigenvalue" means: with an eigenfunction psi in l^2(Z^d).

- **Theorem 1.** Almost surely: (a) no eigenfunction vanishes at any site, so all eigenvalues are simple (the text says that this is known); (b) for distinct eigenvalues E_1,...,E_m with eigenfunctions psi_1,...,psi_m the functions |psi_1|^2,...,|psi_m|^2 on Z^d are linearly independent. (c) If B in R^m is a Lebesgue null set that is fixed in advance, then almost surely no m-tuple of distinct eigenvalues lies in B.
- **Corollary 2.** Almost surely, for all m and all distinct eigenvalues E_1,...,E_m: (i) for every tau > m-1 there is gamma > 0 with |k.E| >= gamma |k|^{-tau} for all k != 0 in Z^m, and for every tau > m there is gamma > 0 with |k.E - n| >= gamma |k|^{-tau} for all k != 0 and all n in Z; (ii) the E_j are algebraically independent over Q; (iii) there are no non-trivial resonances of any order; (iv) the orbit closure of e^{-itH}u_0, u_0 in the closed span of the eigenfunctions, is the full torus.
- **Lemma 1.** For H_t = A + sum t_k W_k (A self-adjoint, W_k bounded) and a null set B in R^m: for almost every t in R^m there are no normalized eigenvectors phi_1,...,phi_m of H_t with (E_1,...,E_m) in B and det(<phi_j,W_k phi_j>) != 0.
- **Lemma 3.** For fixed m and signs s_j there is a box Q_L = {1,...,L}^d such that for almost every v in R^{Q_L} there are no m solutions of the eigenvalue equations on Q_L, with different energies and without zeros in Q_L, that satisfy sum s_j psi_j^2 = 0 on Q_L.

## 2. Does it answer the sheet's question?

**No.** The sheet's question has two halves. The first half (almost-periodic solutions) is not touched. The second half (Diophantine properties of Anderson eigenvalues) receives a correct, qualitative, almost sure statement about finite sets of eigenvalues.

### 2.1 Side by side

| Source | Text | What the claim gives |
|---|---|---|
| Sheet P218, question | "Almost-periodic solutions for the nonlinear random Schrodinger equation; Diophantine properties of Anderson eigenvalues" | first half: nothing; second half: a Diophantine property of every finite set, constants not controlled |
| Bourgain-Wang, end of Section 1 (Q1) | "no Diophantine property of the eigenvalues seems to be known at present. So a possible extension of the standard KAM method, as outlined in e.g., [FSW] is not feasible." | the first sentence is no longer true as it stands; the second one is not changed by the claim |
| Bourgain-Wang, same place (Q2) | "In order to construct almost-periodic solutions, we will need more informations on the spectrum of the linear operator H = eps Delta + V." | one piece of information: no non-trivial integer relation between finitely many eigenvalues. Nothing about solutions follows |
| Bourgain-Wang, (1.17), called "the essential ingredient" | "spectral separation property": \|lambda_i - lambda_i'\| >> K(i,i') for l <= \|i-i'\| <= L, for every scale L and some l << L; here lambda_i = n.omega + mu_j and K(i,i') is an overlap of eigenfunctions | lambda_i != lambda_i' in all non-trivial cases, no lower bound. The claim does not mention (1.17) |
| Aizenman-Warzel 2009, after Theorem 3.1 | "One may wonder whether even in that case the eigenfunctions' profiles should typically be distinguishable, in the sense of" [Definition 3.1] | in infinite volume alpha > 0 for each finite set. In their setting (finite volume) this is the trivial remark of lines 36-38; what would help there is a controlled alpha |
| Fishman-Krivolapov-Soffer 2009, after Conjecture 3 | "It is not known how to prove that for the Anderson model the profiles of the wave functions are distinct and how to quantify this." | "distinct": yes, in infinite volume; "quantify": no |
| the same authors 2012, open problem 4 | prove < 1/\|f_l\|^s > < infinity for 0 < s < 1, f_l = sum c_i E_i, c_i integers | only f_l != 0 |

After (Q2) Bourgain and Wang say what helped in another case: almost-periodic solutions of 1-D equations with Dirichlet conditions were "made possible by the precise knowledge of the spectrum of the linear operator and the fact that the perturbation is quartic (in the Hamiltonian). In the present case it is quadratic." The claim is far from "precise knowledge".

For special tuples (Q1) was out of date before the claim: Liu and Wang (2024) have an explicit bound, see Section 5.

### 2.2 How far is it from what a KAM construction needs?

In one sentence: the claim gives the exponent; a KAM step needs the constant, its probability law, and its dependence on the positions of the eigenfunctions. Notation: omega = (E_1,...,E_b) tangential eigenvalues, mu_i the other eigenvalues, x_i their localization centres.

| Needed | Given by the claim (almost surely, for all finite choices at once) | Missing |
|---|---|---|
| \|k.omega\| >= gamma \|k\|^{-tau} with a known gamma | some gamma(V,omega) > 0, for every tau > b-1 | size and law of gamma |
| k.omega, k.omega + mu_i and k.omega + mu_i - mu_j (i != j) are not 0 (Yuan 2014, (2.9)-(2.11)), and only finitely many of them are small: "the number must be finite in each KAM iteration step"; or (1.17) of Bourgain-Wang | the numbers are not 0; for each fixed i a bound gamma_i (1+\|k\|)^{-tau}, tau > b | the second half: how gamma_i behaves as \|x_i\| -> infinity; any probability estimate |
| twist (cubic equation): det(2G - diag G) != 0, G_ij = sum_x psi_i(x)^2 psi_j(x)^2 | G is positive definite | this does not follow: G = [[1,1/2],[1/2,1]] is positive definite and 2G - diag G is singular |
| the frequencies move at every step, so one needs measure estimates in parameters that survive small changes | a statement about the eigenvalues of H itself | a quantitative form of (1.2): a lower bound for \|det(psi_j(x_k)^2)\| outside a small event |
| almost-periodic solutions: one condition for all finitely supported l, for example \|sum l_j E_j\| >= gamma prod_j (1 + l_j^2 <x_j>^4)^{-1} (the form of Bourgain 2005, there for the distance to Z; read in Cong, arXiv:2103.14777, (1.5)) | sum l_j E_j != 0 | everything else |

- **Uniform bounds are false in the localized regime.** The mu_i are dense in intervals. So inf_i |k.omega + mu_i| = 0 whenever -k.omega lies in the interior of the pure point spectrum, and inf |mu_i - mu_j| = 0. One can only hope for bounds that get worse with the distance, for example gamma (1+|k|+|x_i|)^{-tau} with P(gamma < gamma_0) -> 0 as gamma_0 -> 0. The claim gives nothing of this kind. For differences of two eigenvalues such bounds are known, from Minami's estimate (Liu-Wang, Theorem 3.5 (3): |mu_j - mu_j'| >= c N^{-q} for |j|, |j'| <= N, N large).
- **Where the quantitative version is stuck.** For densities bounded by rho one has E sum |det(|psi_j(x_k)|^2)| 1_B(E_1,...,E_m) <= C_m rho^m |B|. (The proof of Aizenman-Warzel, Lemma 3.2, gives this in finite volume; see also `NOTE.md`.) So, for given sites, the probability that some m-tuple in [-M,M]^m with |det| >= alpha violates |k.E| >= gamma |k|^{-tau} (tau > m-1) is at most C gamma/alpha. What is missing is a bound for the probability that |det| is small, i.e. that profiles are nearly equal (two distant wells of nearly equal depth). Lemma 3 contains no estimate at all: it works with null sets and with an unspecified choice of parameters. `CONSTRUCTOR2.md` claims to fill this hole. I did not check it.
- **Comparison.** On the interval (0,pi) with a white-noise potential, non-vanishing alone was enough for KAM tori with a threshold that depends on the potential (Dong-Jian-Yuan, arXiv:2609.22808, preprint, Theorems 1.1, 3.3, 3.4). The eigenvalues grow there, so for each k only finitely many divisors are small. On Z^d, in the localized regime, infinitely many divisors are small for every k as in the first remark. About a construction that excludes parameters the same authors write: "one needs bounds for small values of resonance functions, not only the nullity of their zero sets."

### 2.3 Which part of (b) has content?

If sum_j kap_j |psi_j(x)|^2 = 0 at all sites, then summation over x gives sum_j kap_j = 0. So for sum kap_j != 0 statement (b) is trivial and Lemma 3 is not needed. (Liu-Wang use the same fact in the proof of their Theorem 2.6.) The content is the case sum kap_j = 0. This is the relevant case: the non-linear equation conserves the l^2 norm, so its small divisors sum k_j E_j all have sum k_j = 0, for example E_1 - E_2 + E_3 - E_4. The author should say this. It makes clear what is new, and it is in favour of the result.

## 3. Step-by-step check

Marks: OK, GAP, ERROR. "Note" = a cosmetic point or a missing line. I read the complete proof several times and derived every formula again. **No step is marked GAP or ERROR.**

### Setting and Lemma 1

1. **Self-adjointness. OK.** V is self-adjoint on {u : Vu in l^2} for every real V, bounded or not, and eps Delta is bounded. If Hu = Eu holds site by site with u in l^2, then Vu = Eu - eps Delta u is in l^2, so u is in the domain.
2. **No eigenvalues at all. OK.** Then the theorem is empty and true. It does not claim that eigenvalues exist, and it must not be quoted as a statement about localization.
3. **X is a Borel set. OK.** phi in D(A) and H_t phi = E phi together are equivalent to phi = (A+i)^{-1}(E+i-sum t_k W_k)phi. The right side is jointly continuous in (t,E,phi), because (A+i)^{-1} and the W_k are bounded. The determinant condition is open. "E in B" is Borel after B has been enlarged.
4. **Selection and Lusin. OK.** T is analytic, so the selection of Jankov and von Neumann is measurable for the completed Lebesgue measure. The target space R^m x h^m is separable and metric, so Lusin's theorem applies (on a bounded part of T).
5. **(1.1). OK.** All H_t have the domain D(A), E_j is real, and phi_j(t), phi_j(t') are both in D(A). Checked numerically to 1e-14.
6. **From (1.2) to a Lipschitz inverse. OK.** M(t) is invertible, so each t lies in some K_n. K_n is closed in K by continuity of E. A part K' of K_n with positive measure and diameter < 1/n exists. On K' the map E is injective with an inverse that is Lipschitz with constant n, and Lipschitz maps between subsets of R^m map null sets to null sets.
7. **"There are NO normalized eigenvectors". OK.** T contains every t for which some tuple of normalized eigenvectors with the stated property exists, and |T| = 0 is proved. So multiple eigenvalues and equal E_j are covered: the proof uses only the determinant, not that the E_j are different or simple. Differentiability of eigenvalues on an open set is never used.

### Part (a)

8. **Resolvent expansion. OK.** delta_y is in the domain of all powers of A. The first non-zero term has i = n and gives g(is) = -(is)^{-n-1} eps^n N + O(s^{-n-2}). Every shortest path contributes the same number eps^n, so nothing cancels.
9. **Class of functions. OK.** g is a combination of four functions with Im >= 0; (h-i)/(h+i) is bounded by 1; Fatou and F. and M. Riesz give finite non-zero boundary values almost everywhere.
10. **N_0 depends on the other sites. OK.** N_0 is null for every fixed choice of V_w, w != y. Lemma 1 is applied for this fixed choice, before Fubini.
11. **Identity, limit, t = 0. OK.** (A-E)phi = -t phi(y) delta_y and is(A-E-is)^{-1}phi -> -1_{{E}}(A)phi = 0. For t = 0 the number E would be an eigenvalue of A, hence in N_0. So phi(x) = -t phi(y) g(E+i0) != 0. Checked numerically on a 4 x 4 box, all eigenvectors, to 4e-13.
12. **Exceptional set and Fubini. OK.** The set is the projection of a Borel set, so it is analytic, and all its sections are analytic. *Note:* "P-measurable" means measurable for the completed measure.
13. **Simplicity, real eigenfunctions. OK.** *Note:* "is not zero at all sites" (line 78) must read "is non-zero at every site".
14. **Credit.** The proof is that of Simon (1994), with Lemma 1 in the place of spectral averaging: his formula (2) and the display after it are the identity of item 11, his sets A_{m,k} and B together are N_0. See M2.

### Lemma 3

15. **Number of parameters. OK.** 1 + L^{d-1} + L^{d-1} + 2(d-1)L^{d-1} = 1 + 2dL^{d-1} (3 for d = 1). The recursion (3.4) reaches every other point of Q_L^+ exactly once and uses only known values. Checked by program for d <= 4. psi_j(x) contains only v_y with y_1 < x_1.
16. **Tarski-Seidenberg and choice. OK.** D is the projection of a semialgebraic set, so it is semialgebraic; if it is not null it has interior points. A semialgebraic choice exists and is real-analytic on an open dense set. *Note:* if the labels can be permuted, D is still well defined, and the choice takes one labelled solution, with the signs s_j attached to the labels.
17. **Free sites. OK.** trdeg k_0 <= q. Adding the v_x one after the other raises the transcendence degree by the number of free sites. The v_x are independent over R because U is open. So at most q sites are not free, and q <= m(1+2d r^{d-1})S^{d-1} < S^d. One cube of side r contains only free sites.
18. **(i) and (ii). OK.** With the order by x_1, every y with y_1 < z_1 comes before every x in Q. So k_0(v_y : y before x) contains k_1 and all earlier sites of Q. This gives independence over k_1. (ii) is item 15.
19. **The cone stays in Q. OK.** The sites are z + i u_1 + (0,w), 0 <= i < l, |w|_1 <= l-1-i, with l <= r_0 and half-width r_0. The equation (3.3) is used at z + l u_1, which is in Q. If Q lies in the first or last layer of Q_L, only values on Q_L^+ are used. Checked by program for all positions of Q (d <= 4).
20. **Setting v_x = 0. OK.** Legitimate, because (3.3) at z + l u_1 is a polynomial identity over k_1 in independent variables.
21. **(3.5). OK.** Derived again from Psi_l = Psi_l^0 + Y_l S_0 + Y_{l-1} S_1, and confirmed in exact arithmetic by a different program for d = 1 (l <= 7), 2 (l <= 6), 3 (l <= 5), 4 (l <= 4).
22. **(3.6). OK.** Only (q_l c_j p_1)^2 contributes to p_1^2, and only 2 (q_l c_j p_1)(q_{l-1} c_j p_1 p_2) to p_1^2 p_2.
23. **Degrees. OK.** q_l^2 and q_l q_{l-1} have the degrees 0,1,...,2r_0-2, each once, and 2r_0-2 >= m-1. For m = 1: r_0 = 1, and c_1^2 = 0 is already the contradiction.
24. **End. OK.** The polynomial p depends on the point v, but the identity holds at each v for all p of degree <= m-1. Then psi_j(z) = 0, against (3.2).

### (b), (c), Corollary 2, laws

25. **(b). OK.** The restriction of V to Q_L has an absolutely continuous law, and only countably many pairs (m,s) occur. Real coefficients are enough. The signs s_j and the factors |kap_j|^{1/2} are used correctly.
26. **(c). OK.** Linearly independent functions have a non-zero m x m minor; the sites x_1,...,x_m run through a countable set; T(x_1,...,x_m) is analytic; Lemma 1 is applied with W_k = projections, for fixed V at the other sites; then Fubini. The exceptional event depends on B, as the text says.
27. **Corollary 2 (i). OK.** The measure of {|k.w| < gamma |k|^{-tau}} in [-M,M]^m is at most C gamma |k|^{-tau-1}, summable for tau > m-1; in the inhomogeneous case about |k| values of n give tau > m. The remark that m-1 cannot be reached (Khinchin-Groshev, m >= 2) is right.
28. **(ii), (iii), (iv). OK.** For (iv) only the independence of the E_j is needed (continuous time). The torus is compact, the tails are uniformly small.
29. **Finite-volume remark (lines 36-38). OK.** The square of the determinant is a symmetric function of the eigenvalues, so it is rational in V.
30. **Fields with absolutely continuous conditional laws (lines 160-161). OK.** Only this property is used, in (a), (b) and (c).
31. **Section 6, case d = 1, m = 2 by hand. OK.** Two neighbouring sites can share one edge equation, so the number of extra equations is about L/2 and not L. The conclusion is right. My exact count is in Section 4.

Standard facts that I accepted without looking up a page: Tarski-Seidenberg, semialgebraic choice, analyticity of semialgebraic maps on a dense open set, Jankov-von Neumann, Lusin, Fatou, Riesz, Khinchin-Groshev, Kronecker.

### Attempts to break it

- **V constant on a large box.** E and 2v-E have eigenfunctions psi and (-1)^{|x|}psi with equal squares, so v is in D (m = 2). This is a null event. (In a 4 x 5 box the squares agree to 2e-16; for random V the smallest distance of the 10 pairs is 8e-3.)
- **Two equal wells far apart.** The largest 2 x 2 determinant of the squares is 2e-3, 8e-6, 2e-8 for the distances 4, 8, 12. It is never 0, so (b) is not violated, but there is no uniform lower bound. A change of one well by much more than the splitting brings the determinant back to 0.8.
- **d = 1, m = 2, small boxes.** On 6 neighbouring sites the bad set D has interior points: psi_1^2 = psi_2^2 holds for an open set of potentials, with suitable E_1, E_2. (I found such a pair for each of 1000 random potentials, relative residual at most 3e-15.) The box must have at least 7 sites; the claim uses L = 35. So the naive count "L equations against 6 parameters" is wrong, and the argument with free sites is really needed.
- **Pairs in every dimension.** The bad set D is large: its dimension is about half of the number of sites or more (remark R below). It is still a null set.
- **A law with an atom.** The proof stops at three places: "for almost every t" in (a), "D is a null set" in (b) (V may be constant on Q_L with positive probability), and "for almost every (V_{x_1},...,V_{x_m})" in (c).
- **(c) is false for some singular laws.** Take d = 1, eps = 1, V_x in {a,b} with |b-a| large. The density of states measure is purely singular (Martinelli-Micheli 1987, as reported in Kirsch-Metzger, arXiv:math-ph/0608066, after Theorem 4.9). So it is carried by a fixed null set B, and almost surely every eigenvalue lies in B, because E<delta_x,1_{R\B}(H)delta_x> = 0 for all x. The spectrum is pure point (Carmona-Klein-Martinelli 1987), so eigenvalues exist, and (c) fails for m = 1. This does not decide (b) or Corollary 2 for Bernoulli laws. (For Hoelder continuous singular laws and d = 1 the density of states is smooth, see Bourgain, arXiv:1308.4905, so there (c) holds for m = 1.)

### Referee's remarks (AI-generated, not part of the claim)

- **R. A second proof of Lemma 3 for pairs, every d.** Let psi_2 = tau psi_1 on Q_L, tau_x = +-1. Subtracting the two equations at an interior point x gives sum_{y~x, tau_y != tau_x} psi_1(y) = c psi_1(x), c = (E_1-E_2)/(2 eps) != 0. The graph of the edges with tau_x != tau_y is bipartite, so c and -c have the same multiplicity for its adjacency matrix A on the N = (L-2)^d interior points, and dim ker(A-c) <= N/2. For given tau the solutions depend on at most 2 + b + N/2 parameters, b = L^d - N, one of which is a scaling. So D is null if N > 2 + 2b, for instance for L = 9, 12, 16, 21 and d = 1, 2, 3, 4. The bound N/2 is attained. This confirms the first non-trivial case of Lemma 3 by a different argument. For d = 1 it is essentially Klopp's decomposition.
- **S. Lemma 3 gives a little more than (b).** Almost surely, for every translate Q of the box Q_{L(m)}, the restrictions of |psi_1|^2,...,|psi_m|^2 to Q are linearly independent (L(m) chosen increasing in m).
- **T. d = 1, second route (sketch, not checked in detail).** Almost surely every eigenfunction decays exactly with the Lyapunov exponent of its energy (Bucaj et al., arXiv:1706.06135, Theorem 1.2). So (b) is clear for eigenvalues with pairwise different Lyapunov exponents, also for Bernoulli laws. This is the idea of arXiv:0809.0121.

## 4. Computations

All of this is evidence, not proof, except where "exact" is written. One core; my slowest script needs 31 seconds. Every output was produced twice and was the same. Outputs: `audit/*.txt`, `audit/rerun/`.

| Script | What it does | Result |
|---|---|---|
| author, `code/check_box_lemma.py` | (3.5), (3.6), degrees; exact | rerun, output identical |
| author, `code/check_rank.py` | singular values of (\|psi_j(x)\|^2) | rerun, output identical |
| `audit/a_structure.py` | integers: parameter count, order of the recursion, cone inside Q for all positions, q < S^d, degrees | all assertions hold (d <= 4, m <= 4; cone for r_0 <= 8, 6, 4, 3) |
| `audit/b_coefficients.py` | (3.5), (3.6) by a different method, exact rationals | exact for d = 1, 2, 3, 4 and l <= 7, 6, 5, 4; the system (3.6) has rank m for m <= 8, d <= 3 |
| `audit/c_d1_m2.py` | d = 1, m = 2: all sign patterns, exact dimension of D | dim D = min(L, [L/2]+3) for 3 <= L <= 15, so in this range D is null exactly for L >= 7; explicit pairs for L = 6 and 1000 random potentials |
| `audit/d_lemma1.py` | (1.1), the formula in (a), double wells, Monte Carlo for the averaged bound | as quoted in Section 3; E sum over pairs \|det\| 1_B / (2 rho^2 \|B\|) between 0.00 and 0.984 +- 0.005, never above 1 |
| `audit/e_pairs.py` | remark R: multiplicities, a pair with equal squares on an 8 x 8 box, smallest L | multiplicity <= N/2 in all cases, attained; residual 3e-16; L = 9, 12, 16, 21 |

## 5. Literature check

**Result.** I found no earlier proof of (b), of (c) for m >= 2, or of almost sure rational independence of all finite sets of eigenvalues in infinite volume. I found one refereed quantitative result for special tuples (Liu-Wang) and one unrefereed text that claims more for d = 1 but does not prove it (arXiv:0809.0121). This describes my search. It does not prove novelty.

### Must be cited or described better

1. **W. Liu, W.-M. Wang**, Comm. Math. Phys. 405 (2024) 272, arXiv:2201.00173, **Theorem 3.5** (d = 1, i.i.d. on [0,1] with bounded density). Fix b sites beta_k with 10L <= |beta_k| <= L^3 and mutual distances >= 10L, L large. With probability >= 1-eps the following holds for all eigenvalues omega = (mu_{alpha_1},...,mu_{alpha_b}) with centres within L of these sites, all delta <= delta_0 and all |n|, |j| <= exp(|log delta|^{3/4}): |n.omega + mu_j| >= 2 delta^{1/8} except for (n,j) = (-e_k,alpha_k), and the same for -n.omega + mu_j with e_k. With n = k - e_i and j = alpha_i this gives |k.omega| >= 2 exp(-(log(|k|+1))^{4/3}/8) for all large k, slightly weaker than a power, and a positive bound for the other k != 0. So an explicit non-resonance bound for special tuples has been in the refereed literature since 2024. Lines 151-152 mention the paper only for quasi-periodic solutions. *What the claim adds:* all tuples at once, eigenfunctions in any position, probability one, every d and eps != 0, no localization. *One concrete point in its favour:* in the proof of part (5) the case mu_{alpha_k} - mu_{alpha_l} + mu_j - mu_{j'} is "the only exceptional case"; near-resonances of this kind are only counted. The claim excludes exact resonances of this kind (without a bound).
2. **W. De Roeck, F. Huveneers, O. A. Prosniak**, Comm. Math. Phys. 406 (2025) 155, arXiv:2308.11243, **Theorem 5**: d = 1, interval I, m even, integers 0 < |sigma_k| <= m, nu_k^2 the eigenvalues: P(min |sum sigma_k nu_k| <= eps) <= C_m |I|^m eps^{1/(2m(m+1))}. It concerns the square roots nu_k. The authors write that the technique "relies crucially on the fact that the above denominator contains nu_k instead of nu_k^2" and "would thus not have worked" for the non-linear Schroedinger equation. For eigenvalues that are not close, "we know of only one paper [Klopp] tackling such correlations, but only for n=2". This supports the novelty of (b) and (c) for the eigenvalues themselves. (Point 1 of `NOTE.md` speaks of signs; the theorem allows integers, as M2 of the note now says.)
3. **M. Aizenman, S. Warzel**, J. Phys. A 42 (2009) 045201, arXiv:0804.4231. (i) **Lemma 3.2** ("Generalized spectral averaging"): E|det(<delta_{x_k},P_{I_j}(H_Lam)delta_{x_k}>)| <= n! rho^n prod |I_j|. This is the quantitative finite-volume form of Lemma 1 for rank-one W_k, with the same Jacobian. Passing to infinite volume it gives a second proof of (c) from (b) for bounded densities. So the new content is (b), that is, Lemma 3. (ii) Section 2 names "multi-state resonance, in the sense that the quantity |E-sum m_jE_j| is small for some integer sequences {m_j}" as motivation, and shows with 2 x 2 matrices that a bound linear in |B| fails in general. The claim mentions neither.
4. **B. Simon**, Rev. Math. Phys. 6 (1994) 1183-1185, Theorem 1 (I read the complete paper). For i.i.d. laws with a density, on an interval of pure point spectrum, almost surely every delta_n is cyclic. His proof is the proof of (a) in Section 2.
5. **S. Fishman, Y. Krivolapov, A. Soffer, arXiv:0809.0121** (2008, unrefereed; read completely). Theorem: d = 1, uniform law; < |sum c_k E_{i_k}|^{-s} > is bounded over realizations of measure 1-delta, uniformly in the volume. If proved, this would give sum c_k E_{i_k} != 0 almost surely, the linear part of Corollary 2 in that case. The proof is incomplete, but not for the reasons that lines 140-141 suggest. (i) At the end of the proof of the lemma in Section III the probability that two Lyapunov exponents are close is bounded by the Minami estimate for close *energies*; but gamma(E) = gamma(-E) for a symmetric law, so distant energies can have equal exponents. (ii) The number M of domains in the last integral is not controlled. In addition, the finite number of zeros of gamma' is derived from the analyticity of the density of states, for which three papers are cited; I did not check whether they give it for the uniform law. (My first version said that the analyticity is taken for granted. That was not correct.) The authors state the bound as a consequence of a conjecture in 2009 and as an open problem in 2012. The idea (far away the term with the smallest exponent dominates) deserves credit.
6. **F. Klopp**, Comm. Math. Phys. 303 (2011) 233-260, arXiv:1004.1261. Lemma 2.4 (1): every d, |E_j-E_k| >= DE > 2d: a deterministic lower bound for the difference of the gradients. (2): d = 1, two *fixed* energies: a lower bound outside an event of probability <= e^{-c L^{2 beta}}, beta > 1/2. Remark 2.2 and Lemma 2.10: d = 1, E-E' outside a fixed null set, L large: a polynomial bound for every potential. The splitting of the chain into the sites where psi_1 = psi_2 and psi_1 = -psi_2, used in Section 6 of the claim, is his.
7. **Almost sure non-resonance for discrete spectrum on an interval** (lines 148-149 cite only Baire category results): D. Bambusi, B. Grebert, Duke Math. J. 135 (2006) 507-567, Theorem 3.17 (number of the preprint of 2004); J. Bernier, B. Grebert, J. Ec. polytech. Math. 9 (2022) 681-745, Proposition 1.12; Y. Dong, W. Jian, X. Yuan, arXiv:2609.22808 (preprint), Theorem 3.3 (almost surely no finite integer relation) and Theorem 3.4 (twist for every finite set).

### Citations of the claim that I confirmed at the cited place

Bourgain-Wang (both quotations; the journal version has "more information"); Fishman et al. 2009 and 2012; Shirley, arXiv:1409.8376; Jaksic-Last, Invent. Math. 2000, Theorem 1.1, and Duke 2006; Klein-Molchanov; Naboko-Nichols-Stolz, Theorem 1; Guerrero Alvarez-Lindblad, Theorem 1.1; Aizenman-Warzel, Random Operators, Theorems 5.4 and 5.8; Privat-Sigalotti (there is an erratum, COCV 16 (2010) 806-807); Mason-Sigalotti, Proposition 3.2; Rivkind et al. So (a) is known, as the claim says.

### Other works consulted; none contains the claim

- Combes-Germinet-Klein, J. Stat. Phys. 135 (2009) 201-216, Theorems 2.1 and 2.3 (several intervals, but nothing about one eigenvalue in each of two disjoint intervals). Hislop-Krishna-Shirley, J. Spectr. Theory 11 (2021) 63-89 (|E-E'| > 4d). Shirley, arXiv:1505.06112, 1311.6036 (d = 1, pairs). Krishna, arXiv:2405.16389 (preprint; convergence in law at E != E'). Bourgain, arXiv:1308.4905 (d = 1, one interval).
- Chulaevsky-Suhov, Comm. Math. Phys. 283 (2008) 479-489, Theorem 2 (without interaction: a bound for |E_1+E_2-E_3-E_4| for eigenvalues of separated boxes). Minami and Klein-Molchanov concern close eigenvalues only.
- Damanik-Lukic-Yessen, Comm. Math. Phys. 337 (2015) 1535-1561, arXiv:1407.5067: periodic and limit-periodic Jacobi matrices; I found nothing on relations between Anderson eigenvalues.
- Geng-Sun-Wang, J. Math. Phys. 64 (2023) 032701 and Potential Anal. 65 (2026) 5 (abstracts); Wang, Canad. Math. Bull. 2026 (first page); Shi-Wang, arXiv:2405.17513; Hu-Sun, arXiv:2603.09243 (preprint); Mi-Sun-Wang-Zhao, arXiv:2612.26818 (preprint; the approach of De Roeck et al. "does not directly extend to the nonlinear Schroedinger equation"). No almost-periodic solution for eps > 0 was found.
- Albanese-Froehlich, Comm. Math. Phys. 116 (1988) 475-502: Theorem NL 3 has the hypothesis (0.24) that n^2 omega_0^2 is not an eigenvalue for n = 2, 3, ... By the claim (already by the easy case of Section 2.3) it holds almost surely.
- Yuan, Sci. China Math. 57 (2014) 1479-1486; Cong, arXiv:2103.14777; Cong-Shi-Zhang, arXiv:2303.01077 (what KAM theorems assume about the frequencies).

**Searched** (22 December 2026): web, arXiv and OpenAlex for rational independence, linear combinations of eigenvalues, non-resonance, resonances, Diophantine, joint distribution, distinct profiles, squares of eigenfunctions, decorrelation, cyclic vectors; the lists of papers that cite Aizenman-Warzel 2009, Fishman et al. 2009, Bourgain-Wang, Liu-Wang, Wang 2026 and De Roeck et al.

## 6. Verdict and required fixes

**VALID WITH MINOR FIXES.** The mathematics can stay as it is.

- **M1 (scope; lines 14, 157-158).** Bourgain-Wang: say "with probability one every finite set of distinct eigenvalues is Diophantine; the constants depend on V and on the set and are not estimated; the remark on the KAM method is not changed", and mention their condition (1.17). Fishman et al.: only "distinct", in infinite volume; "quantify" stays open. Aizenman-Warzel: they ask in finite volume, where distinctness without control of alpha is trivial, so their question is not settled; delete it from "What this settles".
- **M2 (literature; lines 136-155).** Add or complete the items 1-5 and 7 of Section 5. Replace the novelty sentences, for example by: "We found no earlier proof of (b), of (c) for m >= 2 or of Corollary 2. For special tuples see Liu-Wang, Theorem 3.5 (quantitative, probability >= 1-eps). For d = 1 the preprint arXiv:0809.0121 claims a stronger statement; its proof is incomplete. For rank-one parameters and simple eigenvalues in finite volume, Lemma 1 follows from Aizenman-Warzel, Lemma 3.2. The proof of (a) is Simon's."
- **M3 (Klopp; line 142 and Section 6).** State Lemmas 2.4 and 2.10 as in item 6 and credit the decomposition for pairs.
- **M4 (quotations; lines 11, 140-141).** "should typically be distinguishable" instead of "typically distinguishable". The sentence of arXiv:0809.0121 goes on: "..., where the derivative of gamma(E) is zero, which follows from the analyticity of gamma(E)". Give the real reasons (item 5, (i) and (ii)).
- **M5 (singular laws; line 160).** Say that (c) is false in general for singular laws, with the example of Section 3 (including the pure point spectrum: without eigenvalues (c) would be empty).
- **M6 (lines 161-162).** "linear independence of the numbers <psi_j,W_k psi_j>" must read: of the vectors (<psi_j,W_k psi_j>)_k, j = 1,...,m.
- **M7 (wording).** Line 78: "non-zero at every site". Say once that "measurable" refers to the completed measure.
- **M8 (one sentence after Theorem 1).** (b) is trivial if sum kap_j != 0; the case sum kap_j = 0 is the one that matters for the non-linear equation (Section 2.3).

Optional: remarks R and S; the exact result for d = 1, m = 2; Albanese-Froehlich (0.24); the erratum of Privat-Sigalotti; Chulaevsky-Suhov; Combes-Germinet-Klein.

**Replacement texts in `NOTE.md` (12:10 UTC).** I compared them with M1-M8. They satisfy the fixes after five small changes: (1) M1 refers to `CONSTRUCTOR2.md` "for the quantitative version"; as long as that file has not passed an audit, this must be marked as a claim or left out. (2) M2, last sentences: "Lemma 1 for several rank-one parameters in finite volume is Aizenman-Warzel, Lemma 3.2" (my own wording) is not exact; use the sentence of M2 above. (3) M4: delete the third reason ("analyticity of the density of states is taken for granted"), see Section 5, item 5. (4) M5: add that the spectrum is pure point in the example (Carmona-Klein-Martinelli), so that eigenvalues exist. (5) M2, Liu-Wang: instead of "arbitrary disorder" give the hypothesis of the paper: V_x i.i.d. on [0,1] with bounded density. The corrections C1 and C2 of the note concern files that I did not audit.

## 7. Label and public text

**Label.** The literature verdict of the sheet stays OPEN. Not green and not yellow: neither this claim nor the literature gives almost-periodic solutions. After M1-M5 I accept the half disk ("audited partial progress"), if the text next to it says that it refers only to the second half of the question, in qualitative form. If the label is meant for the title of the sheet alone, record the result as a remark without a disk, as was done for P046. In both cases wait for the blind reconstruction (planned for 21:30 UTC), and decide about `CONSTRUCTOR2.md` separately.

**Independent of the claim** the sheet should cite, under "Previous results", Liu-Wang, Theorem 3.5 (at present it cites this paper only for the quasi-periodic solutions), and De Roeck-Huveneers-Prosniak, Theorem 5. Both are refereed lower bounds for small divisors made of Anderson eigenvalues (the second one of their square roots).

**One public sentence that I accept** (after M1-M5):

> For H = eps Delta + V on Z^d, with independent site potentials that have densities, almost surely
> every finite set of distinct eigenvalues is rationally independent and Diophantine, with
> uncontrolled constants depending on V and on the set; this gives neither almost-periodic solutions
> of the non-linear equation nor the bounds KAM needs (AI-generated, AI-checked, not refereed).

(For eps = 0 the eigenvalues are the numbers V_x and the sentence is trivial, so "eps != 0" may be left out.)

**Not acceptable in public:**

- "The question of Bourgain and Wang is answered" or "solved". "Partially" is acceptable only if almost-periodic solutions are named as open in the same sentence.
- "The Diophantine property needed for KAM is proved." It is not: no constant is controlled.
- "The first Diophantine result for Anderson eigenvalues" or "nothing was known before". See Liu-Wang; the review of 2012 already speaks of "Diophantine estimates" of Aizenman and Warzel.
- "Settles the question of Aizenman-Warzel" or "of Fishman-Krivolapov-Soffer".
- "A step in the construction of almost-periodic solutions." No implication of this kind is shown.
- Every sentence that includes Bernoulli or general random potentials, that speaks of uniform constants or of infinitely many eigenvalues in one bound, or that calls simplicity or non-vanishing (a) new.
- Every sentence that leaves out that the proof was made and checked by AI agents only.

## 8. Limits of this audit

One AI agent checked the proof by hand; there is no formal verification and no human check. Of most papers I read the cited statements, their proofs or their surroundings as far as needed, not the whole text (complete: Simon 1994 and arXiv:0809.0121), and mostly in the arXiv version. Only abstracts or parts were read of Geng-Sun-Wang, Wang 2026, Carmona-Klein-Martinelli, Martinelli-Micheli and Froehlich-Spencer-Wayne; Albanese-Froehlich I read in a machine-made text of the publisher's page. The standard facts listed in Section 3 were not looked up. The numerical tests are illustrations. The author has used my folder `audit/refs/` while writing `CONSTRUCTOR2.md` (`LOG.md`); this has no influence on the file audited here, which was frozen before.
