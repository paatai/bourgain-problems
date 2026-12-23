# Hostile audit of P284, second result (IDS for almost every sampling function)

22 December 2026. Audited: `CONSTRUCTOR-2-sampling.md` as of 09:17 UTC (sha256 `1b3abeb306158f94c447b839a6fb6068ed9c74563760be700948a072f5a730e8`).
The first result, `CONSTRUCTOR.md`, has its own audit and is not judged here. I only checked its Section 6.5, because the new text refers to it.

**Who wrote what.** The claimed proof is AI-generated (Cursor agent "scout-schroedinger"). This audit is AI-generated too (another Cursor agent, which had
no part in finding the proof). As far as I know, no human expert has checked either text.

**Result: VALID WITH MINOR FIXES.** Theorem 1 and Corollary 2 are correct as stated. Proposition 3 is correct after a change of one line. I derived every
step again and found no error. The result does **not** answer the question on the sheet, and the statement about novelty (Section 8 of the file) is partly wrong.

IDS = integrated density of states. BK = Bourgain-Klein, Invent. Math. 194 (2013). "The file" = `CONSTRUCTOR-2-sampling.md`. "Generic" = on a dense G_delta set.

## 0. The three most serious issues

1. **Priority: an earlier argument gives more than Proposition 3 and covers a part of Corollary 2.** B. Simon, *Operators with singular continuous spectrum: I.
   General operators*, Ann. of Math. (2) 141 (1995), 131-145, Theorem 1.1, Theorem 4.6 and Remarks 1 and 3 at the end of Section 4 ("wonderland" argument).
   Together with Thomas' theorem it shows in every dimension d: for generic B, for **every** phase omega and **every** Hoelder function f, -Delta + f(omega+Bx)
   has **no eigenvalue at all**. This implies Proposition 3. In the same way, for limit-periodic systems with V^0 = 0 (or V^0 continuous) a generic f in C(Omega)
   gives no eigenvalues; so Corollary 2 is not new there. The file does not cite this paper, and it lists "every Hoelder function over generic frequencies" among
   the new results. The mechanism also has direct forerunners which are not cited (Lemma 4: Uhlenbeck, Albert, Klopp, Dietlein-Elgart; last step of Lemma 5:
   Pastur; Section 6.2). I found no earlier version of Theorem 1, and none of Corollary 2 for a fixed flow that is not limit-periodic.
2. **Scope: this is not Problem 14.** The sheet asks about every ergodic potential. The theorem is about almost every sampling function f, and "almost every"
   needs infinitely many independent parameters. It says nothing about a given f, a trigonometric polynomial, the coupling constant, or a given random model,
   and it has no modulus of continuity. For injective orbits the proof never uses that the operator is -Delta. It works in the same way for the Landau
   Hamiltonian and for flat bands, where the IDS does jump at f = 0. So this method cannot decide any given potential.
3. **Three places where the text says more than it proves (all easy to repair).** (a) The set of matrices B constructed in Proposition 3 contains all rational
   matrices. For nu > d, the quasi-periodic case, their flows are not ergodic, and then only the mean of the IDS over omega is controlled. (b) The almost sure
   limit of the finite-volume counting functions is not proved in Section 6.5 of `CONSTRUCTOR.md`; only the convergence of the expectations is. (c) The example
   V(x) = sum_n (...) in Section 1 has the fixed phase omega = 0, but the text gives the limit only for almost every omega.

## 1. Claim as stated

Setting: Omega compact metric, (T_x) a continuous action of R^d, mu ergodic, V^0 bounded Borel, H^f_omega = -Delta + V^0(T_x omega) + f(T_x omega),
N_f(E) = int tr(chi 1_{(-infinity,E]}(H^f_omega) chi) dmu with chi = 1_{[0,1)^d}. X is a separable real Frechet space, continuously embedded in C(Omega), with
dense image. A series F = sum t_i g_i is *admissible* if the g_i in X have dense linear span in X, the t_i are independent with absolutely continuous laws, and
the series converges in X almost surely.

* **Theorem 1.** "For every f_0 in X and every admissible random series F, the IDS N_{f_0+F} is almost surely continuous on R."
* **Corollary 2.** "The set of f in X with continuous N_f is a dense G_delta."
* **Proposition 3.** "Let V^0 = 0, Omega = T^nu, T_x omega = omega + Bx, and let FF in C(T^nu) be sigma-compact for the sup norm, for example the set of ALL
  Hoelder continuous functions. There is a dense G_delta set of matrices B in R^{nu x d} such that for every f in FF the IDS of -Delta + f(omega + Bx) is
  continuous."

## 2. Does it answer the sheet's question?

| Sheet (`problem.tex`) | Theorem 1 |
|---|---|
| "Continuity of the integrated density of states for multidimensional continuum ergodic Schrödinger operators (Simon's Problem 14), remaining case d >= 4" | "For every f_0 in X and every admissible random series F, the IDS N_{f_0+F} is almost surely continuous on R." |
| quantifier: every ergodic potential | quantifier: every ergodic system and every V^0, but only almost every f |

**No.** It is a weaker statement of a different kind. Simon's text (*Schrödinger operators in the twenty-first century*, p. 5 of the preprint) reads: "Problem
14. Prove the integrated density of states, k(E), is continuous in the energy. ... Continuity is known in one dimension and for the discrete case, but has been
open in the higher-dimensional continuum case for over fifteen years." BK prove log-Hoelder continuity for every bounded potential if d <= 3.

What the theorem says about P284, precisely: for each fixed system, in each dimension, the set of f in C(Omega) for which the IDS jumps is meagre and Haar
null. I know of no bounded ergodic potential with a jump; BK write (Introduction): "it is hard to imagine how a fixed energy can be an eigenvalue of infinite
multiplicity for almost all realizations of an ergodic Schrödinger operator." If Problem 14 has a positive answer, the exceptional set is empty and the theorem is
contained in that answer. The file says most of this itself (Section 1, third answer; Section 8, last bullets). But it should stand at the top, not at the end.

## 3. Step-by-step check

"OK" means: I derived the step again, tried to break it, and could not. There is no step marked ERROR.

| Steps | Part of the file | Result |
|---|---|---|
| 1-7 | Section 2: trace, Lemmas 1, 2, 3 | OK |
| 8-12 | Lemma 4 | OK (add "for large n") |
| 13-15 | Lemma 5 | OK |
| 16-22 | Section 4: Theorem 1 for injective orbits, Corollary 2 | OK |
| 23-28 | Section 5: orbits with periods, Lemmas 6 and 5' | OK |
| 29-31 | Section 6: Proposition 3 | proof OK; small GAP in the statement (31) |
| 32-35 | remarks in Section 1, Section 7 | two small GAPs (32, 33), rest OK |

### The trace (Section 2 of the file)

1. **Setting. OK.** S_y H_omega S_y^* = H_{T_y omega}. For a bounded Borel V^0 the map omega -> H_omega is measurable (resolvents, then Borel functions), so the
   spectral projections belong to AA.
2. **Lemma 1(a), (b), (c). OK.** ||chi A_omega chi_k||_HS = ||chi_{-k} A_{T_k omega} chi||_HS; integrate and sum over k. The second inequality in (b) follows from
   (a). In (c), A_{T_k omega} chi = S_k A_omega chi_k S_k^*.
3. **Lemma 1(d). OK.** The hypothesis gives ker(qp) = ker p, so v^*v = p. Also vv^* <= q. The polar decomposition is unique, hence covariant, and v is measurable as
   a strong limit. tau(p) = ||v||_2^2 = ||v^*||_2^2 <= tau(q).
4. **Lemma 1(e). OK, also for |A| = infinity.** A -> int tr(1_A p_omega 1_A) dmu is a translation invariant Borel measure with the finite value tau(p) on the unit
   cube.
5. **Lemma 2. OK.** The form domains and operator domains of H^f and H^g agree. The strict inequality for psi in ran 1_{(E+delta,infinity)}(H^g) is right.
6. **The jump of N_f at E is tau(1_{{E}}(H^f)), and the maximum J_k exists. OK.** Right continuity by dominated convergence. Only finitely many jumps on
   (-infinity,k] exceed a given positive size.
7. **Lemma 3. OK.** eta_{f_n}({E_n}) <= N_f(E+2delta) - N_f(E-2delta); then right continuity.

### Lemma 4

8. **Choice of E_n. OK, one word missing.** A largest jump E_n <= k exists only if J_k(f_n) > 0. This holds for large n, because J_k(f_n) -> r > 0.
9. **The jump at E is exactly r. OK.** It is >= r by Lemma 3, and <= J_k(f) = r since E <= k.
10. **(i) ||(1-P)Q_n||_2 -> 0. OK.** Both inequalities of Lemma 1(b) are used correctly. ||P_kappa - P||_2^2 = dN_f([E-kappa,E+kappa] \ {E}) -> 0 because dN_f is
    locally finite.
11. **(ii) ||P - Q_n||_2 -> 0. OK.** Uses Lemma 1(a) for ||Q_n P||_2 = ||P Q_n||_2 and the identity P - Q_n = P(1-Q_n) - (1-P)Q_n.
12. **(iii) PgP = cP. OK.** c_n = (E_n - E)/s_n is a number, not a function of omega, because the E_n are jumps of the averaged function N. This is why c does not
    depend on omega. c_n is bounded because ||P Q_n||_2 -> r^{1/2} > 0. The final identity is an exact algebraic identity, and its three terms tend to 0.

### Lemma 5 (injective orbits)

13. **One null set for all g. OK.** Countable dense set of g; |c(g) - c(g')| <= ||g - g'|| where P_omega != 0. The null set does not depend on phi, psi.
14. **The two measures vanish. OK.** i is injective and continuous, i(A) is compact for compact A, and i^{-1}(i(A)) = A.
15. **Contradiction. OK.** Rank <= 1 for almost every omega against int tr P_omega dmu = |R^d| tau(P) = infinity. This last step is Pastur's classical argument for
    d = 1 (Section 6.2).

### Section 4 (Theorem 1)

16. **Measurability and Lusin. OK.** Phi is Borel (limit of continuous partial sums on the Borel set of convergence, X Polish). J_k is upper semicontinuous on X. So
    j is Borel on the Polish space R^N, and Lusin's theorem gives a compact A.
17. **The set A'. OK.** A \ A' is a countable intersection of sigma-compact sets (projections of {(t,s): t in A, 0 < |s| < 1/n, t+sq in A}), so A' is Borel. On
    each line parallel to q the points of A' are isolated in A, so there are countably many. Fubini in R^m gives Lebesgue measure 0.
18. **Independence and absolute continuity. OK.** Both are used once, correctly: the law of (t_1,...,t_m) is absolutely continuous and independent of the tail.
19. **Order of t and q. OK.** There are countably many q, so one t in A is good for all q. t is fixed first, then q varies.
20. **All k. OK.** Each k has its own set A and its own t. The conclusion is "J_k = 0 almost surely" for each k; then a countable union.
21. **Algebra. OK.** EE is finite and depends on f = Phi(t) only, not on g. G and X_E are Q-subspaces. A vector space over an infinite field is not a finite union of
    proper subspaces. X_E is closed in C(Omega) (c(g) is Lipschitz in g). G is dense in X: its closure contains all real combinations of the g_i.
22. **Haar null; Corollary 2. OK.** BAD is an F_sigma set in X. With f_0 = -h one gets m(BAD + h) = 0 for the law m of one admissible series. *Second proof of
    Corollary 2, without Theorem 1 (mine):* J_k is upper semicontinuous on the complete metric space X, hence continuous at all points f of a dense G_delta set. At
    such a point with J_k(f) > 0, Lemma 4 applies to every g in X (s_n = 1/n). So X is the union of the finitely many subspaces X cap X_E, hence equal to one of
    them, and Lemma 5 or 5' gives the contradiction.

### Section 5 (orbits with periods)

23. **Gam_omega is constant almost everywhere. OK.** {omega : Gam_omega meets K} is closed for compact K and invariant. A closed set is determined by the closed
    rational balls that it meets.
24. **The four cases are exhaustive. OK.** A closed subgroup of R^d contains a line or is discrete of rank 0 <= l <= d.
25. **Gam contains a line. OK.** H = A + (-d^2/ds^2), and A has at most countably many eigenvalues.
26. **Lemma 6 (Thomas). OK.** The proof is complete: |Im symbol| >= 2|y| pi/|gamma|, Neumann series, analytic Fredholm theorem, Fubini. The set of k with E in spec
    H(k) is closed, hence measurable.
27. **Lemma 5'. OK.** The points I attacked: injectivity on D gives (5.1); P_omega commutes with S_gamma for every omega in question, because P is a function of H^f
    and T_gamma omega = omega; Parseval holds for almost every x, for all gamma, so the bracket (an L^1 function of theta) vanishes for almost every theta;
    countably many pairs, then continuity from L^2 x L^2 to L^1; h_j^theta = h_j because h_j is supported in D; rank P^theta <= 1. Then int tr P^theta dtheta <= 1
    against |D| tau(P) = infinity.
28. **Is every ergodic system covered? Yes.** Point mass and finite Omega (the action is then trivial): Gam = R^d. Circle: Gam contains a line if d >= 2, and is a
    lattice if d = 1. One periodic orbit: lattice of rank d. T^3 with d = 2, B = ((1,0),(0,1),(0,sqrt 2)): rank 1, Lemma 5'.

### Section 6 (Proposition 3)

29. **Joint upper semicontinuity in (B,f), openness, rational B. OK.** Vague convergence from Laplace transforms; tube lemma for the compact set KK; B = A/q gives the
    period lattice qZ^d.
30. **All Hoelder functions are sigma-compact in C(T^nu). OK.** Union over m of {|f| <= m, |f(x)-f(y)| <= m |x-y|^{1/m}} (Arzela-Ascoli).
31. **Ergodicity of B. GAP in the statement (one line).** Each open set in the proof contains all rational B, so the resulting set does too. If nB = 0 for some
    n != 0 (for nu > d this holds for every rational B), the flow is not ergodic, and the proof controls only the mean of the IDS over omega. The mean can be
    continuous while the single components jump at different energies. Repair: intersect with the dense G_delta set {B : nB != 0 for all n != 0 in Z^nu}, or use
    Simon's argument (Section 6.1), which works for every omega.

### Section 1 (remarks)

32. **Reference to Section 6.5 of `CONSTRUCTOR.md`. GAP in the reference, easy to close.** That section proves vague convergence of the *expected* normalized counting
    functions with periodic boundary conditions. The almost sure statement stands there only in brackets, without proof. Repair: apply the pointwise ergodic
    theorem for R^d to the bounded measurable functions F_t(omega) = e^{-tH_omega}(0,0), t > 0 rational; Brownian loops that leave the cube contribute O(L^{d-1});
    convergence of the Laplace transforms at all rational t gives vague convergence.
33. **The example V(x) = sum_n (a_n cos(2 pi n.Bx) + b_n sin(2 pi n.Bx)). GAP, one sentence.** Here omega = 0 is fixed. Repair: F_t is continuous on T^nu and the flow is
    uniquely ergodic, so the convergence holds for every omega.
34. **"For d <= 3 all this is contained in Bourgain-Klein". OK** (BK, Theorem 1.1, d = 1, 2, 3, all bounded potentials).
35. **Section 7 (sanity checks). OK.** For the constant magnetic field the phases drop out in Lemma 1, as claimed. The remark is for injective orbits only.

## 4. Attempts to break the statement

* **Constant f, or f with special symmetry.** These f may be bad, but they form a null set. No contradiction. A constant only shifts the spectrum.
* **f depends on fewer variables than the torus.** Such an f is not typical, and the theorem does not claim this case. If V^0 + f is constant along parallel lines
  of R^d, the IDS is continuous anyway (separation of variables, as in step 25).
* **Is density of X used, and needed?** It is used once, at the end of Section 4: X_E contains G, hence C(Omega). For model operators with a jump it cannot be dropped.
  Example: Lieb lattice (flat band at 0 with eigenprojection P, P 1_A P = 0) and X = {f : f arbitrary on sublattice A, f = the same constant on B and C}. This X has
  infinite dimension, and every f in X leaves the jump of size 1/3 in place (computed below). In the continuum: Landau Hamiltonian and X = the constants. For -Delta
  itself I cannot show that density is needed, because I know no bounded ergodic potential with a jump.
* **Fixed energy.** For one given E the statement is trivial if X contains the constants: E is a jump of N_{f+s} for countably many numbers s only. The content of
  Theorem 1 is that all E are excluded at the same time.
* **Finitely many parameters.** Same example: g = 1_A gives PgP = 0. One or finitely many directions are not enough. The file says so.
* **Zero hopping, (H psi)(n) = f(T_n omega) psi(n).** Direct proof: the expected value of (mu x mu){f(omega) = f(omega')} is (mu x mu)(diagonal), which is 0 if mu has
  no atoms. This agrees with the claim.
* **Periodic lattice operators without hopping.** The IDS jumps for every f. So a version of the theorem without the case distinction of Section 5 would be false. The
  proof detects this correctly: |D| < infinity in Lemma 5'.
* **Independent proof for lattice operators of finite range, flat bands included.** Let the orbits be injective. For almost every t and omega all eigenvalues of
  H_{omega,Lambda}, Lambda = [0,L)^d, are simple: the restrictions of the g_i to an orbit piece span all diagonal matrices, so the discriminant is a non-zero
  polynomial in finitely many t_i. On the other hand dim ker(H_{omega,Lambda} - E) >= tr(1_Lambda P_omega 1_Lambda) - C L^{d-1}, because the equation has to be
  corrected at O(L^{d-1}) boundary sites only. The mean gives tau(P) <= (1 + C L^{d-1})/L^d -> 0. So on lattices the analogue of Theorem 1 is true and
  elementary. In the continuum this shortcut is not available (infinitely many boundary data). This is where Lemma 4 is needed.
* **A system for which the conclusion is known to be false?** None found. By Section 3 there is none.

## 5. Computations

The file contains no computation. My own test (1 core, `audit-2/flatband_test.py`, `audit-2/partial_period_test.py`, outputs next to them): Lieb lattice, which has
a flat band of mass 1/3 at E = 0, plus a quasi-periodic potential with independent random trigonometric sampling functions on the three sublattices; rational
approximants on a 34 x 34 torus (3468 sites), four phases. Printed: sup_E (N(E+delta) - N(E-delta)). A jump shows up as a value that does not go to 0 with delta.

| potential | delta = 1e-1 | 1e-2 | 1e-3 | 1e-4 |
|---|---|---|---|---|
| f = 0 | 0.335 | 0.334 | 0.334 | 0.334 |
| random f | 0.072 | 0.0088 | 0.0014 | 0.0006 |
| 0.1 x random f | 0.334 | 0.066 | 0.0074 | 0.0017 |
| random f on A only, constant 0.3 on B and C (X not dense) | 0.337 | 0.334 | 0.334 | 0.334 |
| random f depending on n_1 only (rank 1, analogue of Lemma 5'; 89 x infinity) | 0.055 | 0.0087 | 0.0012 | 0.0004 |

First-order test: for H^0 + s g with s = 1e-2, 1e-3, 1e-4 the concentration of the spectrum on windows of size kappa s equals the concentration of the spectrum of PgP on
windows of size kappa (0.0663 for kappa = 0.1 and 0.0081 for kappa = 0.01, in all three cases). This is what Lemma 4 predicts. The test is an illustration, not a proof.

## 6. Literature check

Searches on 22 December 2026: arXiv API, zbMATH Open, OpenAlex (all works citing BK, Klopp 2010, Dietlein-Elgart 2021, Klassert-Lenz-Stollmann 2003, Lenz-Veselic 2009,
Avron-Simon 1983, Simon 1982, Gordon 2013; titles read), web. Topics: IDS with generic / prevalent / Haar null / jump / discontinuity / flat band; eigenvalues of
infinite multiplicity; generic simplicity; limit-periodic and Delone operators in R^d; Wegner estimates with infinitely many parameters. Marks: [R] = the relevant part
of the paper was opened and read; [E] = only a text extract of the paper; [A] = abstract only; [T] = title only.

### 6.1 Earlier and stronger for a part of the claim

* **B. Simon, Ann. of Math. (2) 141 (1995), 131-145 [R].** Theorem 1.1: for a closed set C and a "regular" metric space X of self-adjoint operators (complete, and
  convergence in X implies strong resolvent convergence), {A in X : A has no eigenvalues in C} is a G_delta set. Proof of Theorem 4.6 (operators -Delta + V on R^nu):
  "By using periodic v, we see that for Baire typical V has no point spectrum." Remark 1, p. 143-144 (almost Mathieu operator): "For alpha rational, the potential is
  periodic and there is no point spectrum. It follows that for Baire typical alpha, there is no point spectrum either." Remark 3: "The argument in Remark 1 applies to
  generic potentials, v, in spaces of limit periodic potentials."
* **R. Han, F. Yang, J. Spectr. Theory 8 (2018), 1635-1645, arXiv:1712.01782 [R].** Introduction, for operators on Z^d: "Thus, by Wonderland Theorem, generic continuous
  spectrum follows from continuous spectrum for rational frequencies." This is the argument of Proposition 3, with the stronger conclusion. The file cites the paper,
  but from the abstract only. Their Theorem 1.3 even allows measurable f (generic frequency, almost every phase). Their Theorems 1.1 and 1.2 treat generic f at a
  **fixed** frequency on Z^d: no eigenvalues, if d = 2 and the two frequencies are not both of bounded type, and for a null set of frequencies if d >= 3. This is the
  nearest relative of Corollary 2 for a fixed flow that I found.
* **The step to R^d (mine, routine).** Let h be continuous with compact support, 0 <= h <= 1, h = 1 on [-k,k]. For a finite measure rho put
  D(rho) = inf_m int int (1 - m|E-E'|)_+ h(E) h(E') drho drho = sum_E h(E)^2 rho({E})^2. D is upper semicontinuous for weak convergence. The spectral measure of phi for
  -Delta + f(omega+Bx) depends continuously on (B, omega, f) (strong resolvent convergence), and D = 0 for rational B by Lemma 6. T^nu x KK is compact. So
  {B : D < 1/n for all omega in T^nu and all f in KK} is open and contains all rational B. Intersect over n, k, KK and a countable dense set of phi. Result: for generic
  B there is no eigenvalue, for all omega and all f in FF. The same argument with periodic sampling functions (dense in C(Omega) for limit-periodic systems;
  V^0 = 0 or V^0 continuous) gives: generic f, all omega, no eigenvalue.
* **What Simon's argument does not give:** "almost every f" (Theorem 1), and generic f for a fixed flow without periodic approximation, for example a Diophantine B.

### 6.2 Forerunners of the mechanism (must be cited)

* **L. Pastur; J. Avron, B. Simon, Duke Math. J. 50 (1983), 369-391 [R, pp. 370, 376-377].** Lemma 2.8, "Following Pastur": int Tr P_{E_0}(H_w) dw is 0 or infinity; the
  multiplicity is <= 1 for d = 1; so the jump is 0. This is the last step of Lemma 5. For higher dimension they write that continuity is "quite likely", "but we do not
  have a proof because we cannot bar infinite multiplicities of eigenvalues" (p. 370). Lemmas 4 and 5 do exactly this, but only for typical f.
* **J. H. Albert, Proc. Amer. Math. Soc. 48 (1975), 413-418 [E]; K. Uhlenbeck, Amer. J. Math. 98 (1976), 1059-1078 [T].** Generic simplicity of eigenvalues on compact
  manifolds by first-order perturbation. Albert: "The set {rho in C^infinity(M): all eigenvalues of L+rho are simple} is residual in C^infinity(M)." Lemma 4 and Lemma 5 are
  the version for von Neumann traces.
* **A. Dietlein, A. Elgart, J. Eur. Math. Soc. 23 (2021), 1257-1293, arXiv:1712.03925 [R].** Lemma 3.1 of the arXiv version: if n eigenvalues of A + sB stay within
  delta of their mean Ebar^s for |s| < eps (with a gap 6 eps around them), then ||P_s (B - d/ds Ebar^s) P_s|| <= 9 (delta/eps)^{1/2}. This is Lemma 4 in finite volume,
  with a rate. They apply it to all single-site directions, as Section 4 of the file does with all g.
* **F. Klopp, Math. Ann. 347 (2010), 675-687, arXiv:0904.2891 [R].** Landau Hamiltonian in R^2 with rational flux plus a periodic potential V: for V in a dense G_delta
  set of continuous periodic functions the spectrum is purely absolutely continuous. A band that stays flat for V + tU, for all directions U, is excluded with the
  derivative <U phi, phi> of the energy.
* **S. Becker, I. Oltman, M. Vogel, arXiv:2309.02701 [E, Theorem 9].** A random alloy-type perturbation removes the jump of the IDS at a flat band, with a Hoelder or
  Lipschitz bound. Random model, Wegner estimate.
* **"Almost every" instead of "generic".** R. Joly, J. Dynam. Differential Equations 19 (2007), 967-983, arXiv:0806.2712 [E]: carries genericity theorems for PDE over to
  prevalence (complements of Haar null sets); Section 3 names the simplicity of eigenvalues by first-order perturbation (Albert) as an example. M. Teytel, Comm. Pure
  Appl. Math. 52 (1999), 917-934 [A]: parameters with a multiple eigenvalue form a set of codimension at least 2. Joly needs functions that are analytic along lines,
  Teytel needs discrete spectrum. J_k is only upper semicontinuous, so Section 4 of the file needs its own argument (Lusin). Both papers should be cited there.
* **A. Gordon, J. Spectr. Theory 3 (2013), 129-145 [E, Theorems 1-3].** For a family A_s that is continuous in the strong resolvent sense: either A_s has no eigenvalue for
  generic s, or on some open set there is an eigenvalue E(s) of A_s that is continuous in s. Applied to the direct integral of H^f_omega over Omega, with s = f, this
  reduces Corollary 2 to the exclusion of the second case. The exclusion itself needs Lemmas 4 and 5.
* **S. Naboko, R. Nichols, G. Stolz, Ark. Mat. 51 (2013), 157-183, arXiv:1001.3440 [R, Introduction].** Almost sure simplicity of eigenvalues in Anderson-type models on
  Z^d, after B. Simon, Rev. Math. Phys. 6 (1994), and V. Jaksic, Y. Last, Duke Math. J. 133 (2006) [both T]. They note: "analytic perturbation theory does not apply to
  dense lying eigenvalues!" The compactness steps (i) and (ii) of Lemma 4 are a way around this for eigenvalues of positive trace.
* **Free probability (optional citation).** I. Charlesworth, D. Shlyakhtenko, J. Funct. Anal. 271 (2016), 2274-2292, arXiv:1408.0580 [R, Section 2]; T. Mai, R.
  Speicher, M. Weber, Adv. Math. 304 (2017), 1080-1107 [A]. If the free entropy dimension is maximal, an atom of P(y_1,...,y_n) forces its compressed derivatives in all
  directions y_j to vanish. The same principle for a trace, with another proof.
* **Flat bands are not generic for periodic operators.** M. Faust, I. Kachkovskiy, arXiv:2509.01927 [R] (periodic graphs); X. Fu, Z. Huang, arXiv:2612.10563, 7 December
  2026 [R] (generic periodic elliptic tensors); G. Sofer, thesis, arXiv:2608.27725 [A] (aperiodic graphs, generic edge lengths). None of them treats ergodic Schrödinger
  operators on R^d or their IDS.

### 6.3 Results on the IDS that limit the scope of "new"

* **Age of the question.** For almost periodic V the question is Problem 11 in B. Simon, *Almost periodic Schrödinger operators: a review*, Adv. in Appl. Math. 3
  (1982), 463-490, p. 488 [R]: "Prove that for any a.p. potential V != constant and any E, {W | W in hull of V; E an eigenvalue of H_0 + W} has zero (Haar) measure." By
  ergodicity this is the continuity of the IDS. Avron and Simon (1983, p. 377) call it "the analog of Thomas' result". This may be worth a line on the sheet.
* **J.-M. Combes, P. Hislop, F. Klopp, Duke Math. J. 140 (2007), 469-498 [R, Introduction].** Alloy-type random potentials on R^d, every d: the IDS is as Hoelder
  continuous as the single-site law. BK summarize: continuity holds "if the single-site probability distribution has no atoms". So for the standard random models with
  atomless laws the question was settled before, and quantitatively.
* **Y. Shi, Comm. Math. Phys. 386 (2021), 1413-1436 [R, Theorem 1.1].** The description in the file is fair.
* **V. Chulaevsky, arXiv:0907.1494 and arXiv:1101.4892 [R, main theorems].** Sampling functions with infinitely many random parameters and Wegner-type bounds, but on
  Z^d and for strong disorder.
* **"Almost every f" in spectral theory, d = 1, lattice:** A. Avila, arXiv:2307.11071 [R, statement]: "For a typical Schrödinger operator ..., the integrated density
  of states is Hölder and absolutely continuous", where typical is meant "in a measure-theoretical sense".
* **Generic f, other settings:** M. Boshernitzan, D. Damanik, Comm. Math. Phys. 283 (2008), 647-662 [A] (lattice, d = 1); D. Damanik, D. Lenz, Israel J. Math. 247 (2022),
  783-796, arXiv:1909.00378 [R, theorems] (flows on R, d = 1); D. Lenz, P. Stollmann, Duke Math. J. 131 (2006), 203-217 [T] (generic Delone sets in R^d, singular
  continuous spectrum).
* **Status in 2026.** A public notebook of S. Wu (maths.wustep.me/problems/simon-ids-continuity, started 27 August 2026, AI-assisted) lists d >= 4 as open: "No new
  continuity class is claimed." I found no other text on the problem from 2026 except those on the sheet.

**Conclusion.** No earlier version of Theorem 1 was found, for any d >= 4. The same holds for Corollary 2 outside the limit-periodic case. New are: the trace version in
infinite volume (Lemmas 4, 5, 5') and the measure argument of Section 4. The ideas are classical, the combination is short, and the result is qualitative.
"Not found" is not a proof of novelty; an expert on ergodic Schrödinger operators should be asked before anything is published.

## 7. Required fixes

* **F1 (priority).** Section 8, first bullet: delete "and for every Hoelder function over generic frequencies" from the list of new results. In Proposition 3 and in the
  sentence "Limit-periodic ... included as well" cite Simon 1995 and say that his argument gives more (no eigenvalues, every omega). Cite Han-Yang for Z^d after opening it.
* **F2 (mechanism).** Section 8, second bullet: replace "I did not find them in the literature" by a paragraph on Uhlenbeck, Albert, Klopp and Dietlein-Elgart (Lemma
  3.1), on Joly and Teytel ("almost every"), on Gordon (generic s), and on Pastur and Avron-Simon for the last step of Lemma 5. Say that the trace of Section 2 is the
  standard one (Pastur, Shubin). Section 9, last bullet (search): correct it in the same way.
* **F3 (scope).** Put at the top: "This does not settle Simon's Problem 14 for d >= 4. It says nothing about a given potential." After "random (Omega = a space of
  configurations)" add: f is typical, not the f of a given model; for alloy-type models with atomless laws see Combes-Hislop-Klopp (2007).
* **F4 (Proposition 3).** Add "ergodic": intersect with {B : nB != 0 for all n != 0 in Z^nu} (step 31).
* **F5 (finite volume).** Replace the reference to Section 6.5 by the three-line proof of step 32.
* **F6 (example).** Add the sentence on unique ergodicity (step 33).
* **F7 (remarks).** Lemma 4: "for large n". One remark: density of X is used only at the end of Section 4 and cannot be dropped for operators with flat bands; for injective
  orbits no property of -Delta is used.

**Not required, for the author.** (These go beyond the audit. The first two I checked, the last one is only an idea.)

* Laws of t_i without atoms are enough if the union of the lines R g_i is dense in X: use only the directions q = e_i; then X is a finite union of closed subspaces.
* X need only be dense in C(Omega_1) for a factor Omega_1 of Omega with injective orbits. Take Omega_1 = T^{2d} with a suitable linear flow and use the ergodic
  decomposition of Omega_0 x T^{2d}. This gives: for every bounded ergodic potential V^0 and almost every quasi-periodic f on T^{2d}, however small, V^0 + f has a
  continuous IDS.
* A modulus of log type may be possible for smooth (not analytic) random series: finite-dimensional approximation of local solutions as in BK, plus a level spacing estimate
  as in Dietlein-Elgart. **Not checked.**

## 8. What I did not check

* For papers marked [R] I read the statements and passages named, not the full proofs. Not opened: Uhlenbeck 1976, Thomas 1973, Pastur (cited after Avron-Simon),
  Shubin, Simon 1994, Jaksic-Last, Lenz-Stollmann 2006, Gordon 1998, Carmona-Lacroix. Albert 1975 was seen only in an extract.
* MathSciNet (no access). Books and theses only as far as zbMATH, arXiv and web search show them.
* The first result (`CONSTRUCTOR.md`), except its Section 6.5.
* Unbounded potentials, magnetic fields with periods, and other groups than R^d. The file does not claim them.

## 9. Suggested sheet text

> Added on 22 December 2026 (ours, AI-assisted, unrefereed, checked by a second AI reader). Let R^d act continuously on a compact metric space Omega with an ergodic
> measure, d arbitrary, and let V^0 be a bounded Borel function on Omega. Then the integrated density of states of -Delta + V^0(T_x omega) + f(T_x omega) is
> continuous for all f in C(Omega) outside a set that is meagre and Haar null (shy in the sense of Hunt, Sauer and Yorke); the same holds in spaces of smooth or
> analytic f, for example for quasi-periodic potentials f(omega + Bx) with any fixed ergodic frequency matrix B. The proof is a first-order perturbation argument in
> the tradition of Uhlenbeck and Albert, and it gives no modulus of continuity. For limit-periodic systems, and for generic B, the generic statement already follows
> from an argument of Simon (Ann. of Math. 141 (1995)) and Thomas' theorem. Nothing follows for any given potential: Problem 14 for d >= 4 remains open.

**Optional line for the history on the sheet.** "For almost periodic potentials the question is older: it is Problem 11 in B. Simon, Adv. in Appl. Math. 3 (1982), 463-490
(p. 488), and J. Avron and B. Simon, Duke Math. J. 50 (1983), 369-391 (p. 377), write that they believe the answer is yes."

**Not acceptable in public:**

* "Problem 14 (or P284) is solved for almost every potential", "for almost all ergodic potentials", "for typical potentials" without the explanation of "typical".
* "for random (Anderson, Bernoulli, Poisson) potentials"; "for almost every coupling constant"; "for almost every frequency"; "for typical trigonometric polynomials".
* Any mention of log-Hoelder continuity or of another modulus for this result.
* "New mechanism", without Uhlenbeck, Albert, Pastur, Klopp, Gordon and Dietlein-Elgart.
* Proposition 3, or the generic statement for limit-periodic potentials, presented as new.
* "Progress on the unique continuation problem" or "an extension of Bourgain-Klein to d >= 4". The method is different and says nothing about arbitrary bounded
  potentials.

## 10. Verdict

**VALID WITH MINOR FIXES** (F1 to F7). The proofs of Theorem 1 and Corollary 2 are complete and correct. Proposition 3 needs the word "ergodic", and it is weaker
than what Simon's argument gives. The result is a qualitative statement about typical sampling functions. The status of P284 stays OPEN.
