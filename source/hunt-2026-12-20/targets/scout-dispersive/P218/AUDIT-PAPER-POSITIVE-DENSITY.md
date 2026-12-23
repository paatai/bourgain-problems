# P218: hostile audit of the paper "Almost-periodic solutions of the nonlinear random Schrödinger equation with a positive density of excited modes"

22 December 2026. Auditor: an AI agent. No person has checked this text or the paper.

STATUS: FINAL (18:25 UTC), for the paper of 18:22 UTC (`frozen-4`, .tex sha256 `ef6844b0670e...`). Both theorems VALID. Every needed change is entered; one optional suggestion is left (S8, Section 1.1). The verdict was first given at 17:55 UTC for `frozen-3`, before I opened the notes of the second reader of this paper (Section 9).

Audited versions (folder `audit-paper-posdens/`):

| copy | .tex sha256 | .pdf sha256 | size |
|---|---|---|---|
| `frozen-1` (16:40 UTC) | `223a17c6fea85401b924bb10ae7d0909ecc658ee8fa5d8b986b1797c703e22b4` | `b89c8d1503f7dec7b1e5bf1b4df5b4d0d79ae29f6c56dd79bdba61c8a6347ec7` | 1343 lines, 32 pages |
| `frozen-2` (17:09 UTC) | `cd97b694285a2821f3b2ab50db7fe82191e5689d8db4a305415fd301bd019a79` | `240a9b7b01b10032fd66ed5e8afe2437afd22fda202c62fa768492bcdd205889` | 1365 lines, 33 pages |
| `frozen-3` (17:36 UTC) | `ec8a5fcd32cac8f40db20d65ac7abbda578a9736937b8e7840439f9f06c7a46c` | `0640df99991f9d9a48ca85d8551d09005f5e43c7e39073e174aed9f5f5c3e97c` | 1371 lines, 34 pages |
| **`frozen-4` (18:22 UTC)** | **`ef6844b0670e577638a5d2fbdbe0345fb816fd66d3f14a9a1a023786f5e88283`** | **`16b0f20de0cc44d3ddb4bd97981534c9879aa8da3512b5ed4169da5975991f1e`** | 1371 lines, 34 pages |

The full differences are in `frozen-2/`, `diff-1-2.txt`, in `frozen-3/diff-2-3.txt` and in `frozen-4/diff-3-4.txt`; I read all of them. No number of a theorem, lemma, section or formula changed (the 142 labels of the .aux files are the same). `frozen-3` differs from `frozen-2` only in Sections 1.2 and 1.3, in one paragraph of "Provenance" and in three entries of the bibliography. `frozen-4` differs from `frozen-3` in four lines only: 83 and 125 (S7), 153 (S6), 1295 (F10). So the complete reading of `frozen-3` counts for `frozen-4`. "Line" means the line of the .tex file of `frozen-3` and `frozen-4`; in the older findings F8, F9, S5 it means `frozen-2`.

Short names: Theorem 1 = positive density (Theorem D of our files), Theorem 2 = finitely many good modes (Theorem C of our files), situation (I)/(II) as in Section 5.1 of the paper.

## 0. Verdicts

For `frozen-4` (.tex sha256 `ef6844b0670e577638a5d2fbdbe0345fb816fd66d3f14a9a1a023786f5e88283`):

- **Theorem 1: VALID.** No error and no gap in the statement or in the proof.
- **Theorem 2 (new proof, never audited before): VALID.** No error and no gap in the statement or in the proof. I read this proof as a new proof, line by line, four times on different passes, and tested its ingredients by computation (Section 5).

There is no E and no G, and no needed fix is open. One suggestion is left (S8); the paper is correct without it.

Kinds of findings: E = error, G = gap, F = fix that is needed, S = suggestion.

## 1. Findings

### 1.1 Open in `frozen-4`: one suggestion

**S8 (optional). Sections 1.2 (line 125) and 1.5(1) (line 179): the size of ε_0.** The paper says that ε_0 is less than 1.3·10^{−6} for d = 1 and the uniform distribution on [−1,1]. This is true, and Section 1.5(1) adds that other conditions are more restrictive. But a reader will take 10^{−6} for the size of ε_0, and this is wrong by twenty powers of ten. The bound (2.7) with A = 1 gives |φ_j(x)| ≤ |ε|^{3/4}(r+2)^{4d+4}e^{−8(r−1)} for |x−j| = r on an axis (leading term), and Theorem 2(i) claims |ε|^{1/2}e^{−6r}. For d = 1 and r = 2 this needs |ε|^{1/4} ≤ e^{−4}4^{−8}, that is, |ε| ≤ 6.1·10^{−27}, for every distribution of V. (For d = 2 one needs 4.5·10^{−38}, for d = 3 one needs 1.5·10^{−51}; script g.) Since the paragraph wants to tell the reader how weak the bound is, the smaller number is better.

Old text, line 125: `The bound $\eps_0$ that the proof gives is extremely small: for $d=1$ and $V_x$ uniformly distributed on $[-1,1]$ it is less than $1.3\cdot10^{-6}$.`

New text: `The bound $\eps_0$ that the proof gives is extremely small: for $d=1$ it is less than $10^{-26}$.`

Old text, line 179: `The number $1.3\cdot10^{-6}$ after Theorem~\ref{thm:D} comes from the condition $q\le e^{-5}$ in Section~\ref{subsec:green} alone, and other conditions are more restrictive.`

New text: `The number $10^{-26}$ after Theorem~\ref{thm:D} comes from one condition alone: the bound for $\vphi_j(x)$ in Theorem~\ref{thm:C}(i) is derived from \eqref{eq:G} with $A=1$, and for $d=1$ and $|x-j|=2$ this needs $4^8|\eps|^{3/4}e^{-8}\le|\eps|^{1/2}e^{-12}$.`

(I compiled the paper with these two sentences: 34 pages, no warning.)

### 1.1a Entered in `frozen-4`, checked with the difference of the files

F10, S6 and S7 are entered word for word. The texts are kept here for the record.

**F10. "Provenance", first paragraph (line 1295): what the second AI agent has read.**

The reading in question was made before the paper existed (coordinator: 15:00 UTC, the constructor's text). It covers the original proofs of both theorems, but not the new form of the proof of Theorem 2 that is printed in the paper. As it stands, the sentence can be read as a statement on the printed proofs.

Old text:

    The proofs of Theorems~\ref{thm:D} and~\ref{thm:C} were found by one AI agent. A second AI agent read them line by line and found no gap.

New text:

    The original proofs of Theorems~\ref{thm:D} and~\ref{thm:C} were found by one AI agent. A second AI agent read the original proofs of both theorems line by line and found no gap. (This reading does not cover the new form of the proof of Theorem~\ref{thm:C} that is printed here.)

**S6 (one word). Section 1.3 (line 153): the parameters in [Bo96].** In [Bo96, Section 6], (6.2), the numbers λ_j with λ_j² = μ_j are the parameters, where μ_j are the Dirichlet eigenvalues of −d²/dx²+V.

Old text: `The parameters there are the eigenvalues of $-\partial_x^2+V$, whose asymptotic behaviour is known,`

New text: `The parameters there are the square roots of the eigenvalues of $-\partial_x^2+V$, whose asymptotic behaviour is known,`

**S7. "Stays open", "remains open" (abstract, line 83; Section 1.2, line 125).** These are statements about the whole literature. They become false on the day when a paper on tori of full dimension for the lattice equation appears, also a paper of this project. The following words say the same about this paper and stay true in every case.

Old text, abstract: `So the tori do not have full dimension, and Bourgain's question of 2006 about almost-periodic solutions on a full set of frequencies stays open.`

New text: `So the tori do not have full dimension, and Bourgain's question of 2006 about almost-periodic solutions on a full set of frequencies is not answered here.`

Old text, line 125: `so the set of frequencies is not full, and Bourgain's question of 2006 remains open.`

New text: `so the set of frequencies is not full, and Theorem~\ref{thm:D} does not answer Bourgain's question of 2006.`

### 1.1b Entered in `frozen-3`, checked with the difference of the files

F8, F9 and S5 are entered as proposed; S5 with other words ("returns to this question"), which agree with the abstract of [Wan26]. The texts of the findings are kept here for the record.

**F8. Section 1.3, "Finitely many frequencies" (line 157): a theorem with the same order of the quantifiers is known for another equation.**

The paper says that Theorem 2 adds only the quantifiers: for almost every V *every* finite set of good sites, and density one of the amplitudes. A reader should know that a theorem of exactly this form exists for the cubic equation on an interval with a white noise potential: Y. Dong, W. Jian, X. Yuan, arXiv:2609.22808 (19 September 2026), Theorem 1.1. There is one event of probability one, independent of the set J of modes. For every path in this event, every finite nonempty J and every 0 < β < 1/3 the excluded part of [ν,2ν]^b has the relative measure at most C ν^β. The companion paper [CP2] cites these authors for the same purpose (for their wave equation, arXiv:2611.26634), and [CP1] cites arXiv:2609.22808.

Old text:

    and the set of admissible amplitudes has density one at~$0$. Two other features are not new:

New text:

    and the set of admissible amplitudes has density one at~$0$. For the cubic nonlinear Schr\"odinger equation on an interval with a white noise potential Dong, Jian and Yuan \cite[Theorem~1.1]{DJY26} proved a theorem with the same order of the quantifiers: one event of probability one serves for all finite sets of modes, and the relative measure of the admissible amplitudes tends to $1$. Two other features are not new:

Bibliography:

    \bibitem[DJY26]{DJY26} Y.~Dong, W.~Jian and X.~Yuan, \emph{Almost-sure quenched KAM tori for cubic NLS with a spatial white-noise potential}, arXiv:2609.22808, 2026. Preprint.

In the paragraph "Several sources were read only in part" (line 159) add \cite{DJY26} to the sources of which the introduction was read, or to the list "abstracts and the first two pages", whichever is true for the writer. (I read the abstract and the introduction with Theorem 1.1 and Remark 1.2.)

**F9. Section 1.3 (line 149, last sentence): "new" without "to our knowledge".**

Old text: `What is new is the hopping term.`

New text: `What is new, as far as we know, is the hopping term.`

**S5 (optional). Section 1.3, "Finitely many frequencies": one more recent paper.** W.-M. Wang, *Anderson localized states of the nonlinear random Schrödinger equations revisited*, Canad. Math. Bull. (2026), First View, doi:10.4153/S0008439526102884, constructs quasi-periodic solutions of order one for small ε. [CP2] and [CP3] cite it, this paper does not. Possible sentence after the sentence on \cite{BW08}: `Wang \cite{Wan26} refines this method and constructs such solutions of order one for small $\eps$.` The entry of the bibliography can be copied from [CP3].

### 1.2 Entered in `frozen-2`, checked with the difference of the files

| no. | place | subject | state |
|---|---|---|---|
| F1 | 1.3 | decay rates in the diagonal case; [Bo05] has the exponent 1/2, the general exponent is in [Bo06, Theorem 4.1]; Cong-Liu-Shi-Yuan 2018 and Cong 2024 cited | done, all statements checked against the sources |
| F2 | 1.3 | "weakly correlated" is a word of [Yu12, p. 1], not of [FSW86] | done |
| F3 | Provenance | first placeholder replaced by a true description of the two audits | done, true (AUDIT5D.md, Sections 5, 7 and 8; AUDIT5D-KAM.md, "Fixes needed in the proof: none") |
| F4 | Provenance | second placeholder (this audit) | done in advance; true with the verdict above |
| F5 | 1.1 | Bourgain writes problem (b) for d = p = 1 | done |
| F6 | 1.2 | on what S depends; the theorem says nothing about typical data | done, all new sentences checked (Section 3.8) |
| S1 | 5.1 | C_0 defined | done |
| S2 | 1.3 | two differences to the setting of [CLZZ26] | done, correct |
| S3 | 1.2 | S for L and for 2L differ only in a finite ball | done, correct |

### 1.3 Withdrawn

- F7 (description of the first audit of Theorem 2 in "Provenance"): the sentence of the paper agrees with AUDIT5C.md.
- S4 (one more reference, arXiv:2610.22072): the theorem in question is only in version 1 of that preprint and was removed in version 2 (26 November 2026). It should not be cited.

## 2. Claims as stated, and do they answer the question of the sheet

**Question of the sheet** (`problems/p218-almost-periodic-solutions-nonlinear-random-schro/problem.tex`, from Bourgain-Wang 2008): "We end this section by remarking that the present method, as it stands, does not yet extend to the construction of almost-periodic solutions. [...] In order to construct almost-periodic solutions, we will need more informations on the spectrum of the linear operator H=εΔ+V." The second question of the sheet is on Diophantine properties of the eigenvalues ("no Diophantine property of the eigenvalues seems to be known at present").

**Theorem 1.** V_x independent, densities at most D_0, |V_x| ≤ V_*. There are ε_0, C_0 depending on d, D_0, V_* only. For 0 < |ε| ≤ ε_0, 0 < α < 1, real λ, integer p ≥ 1, almost every V and all sufficiently large integers L there are S ⊂ Z^d and ρ_j^0 > 0 with (a) lower density of S at least 1 − C_0|ε|^{1/8}, (b) exp(−C(L+|j|)^α) ≤ ρ_j^0 ≤ exp(−2|j|^α), and a set T of measure at least 1 − 1/L in [1,2]^S such that for ρ_j = τ_jρ_j^0, τ in T, there is an invariant torus: U: T^S → ℓ² continuous and injective, frequencies rationally independent, |ω_j − V_j| ≤ |ε|, every orbit is a C^1 solution and Bohr almost periodic, its closure is an infinite-dimensional torus, every mode j in S has the size ρ_j^{1/2} up to a factor 2 for all times and has a nonzero Fourier-Bohr coefficient, and |U(θ)_x| ≤ C exp(−|x|^α).

**Theorem 2.** The same ε_0, C_0. Random sets J(V) with P(j in J(V)) ≥ 1 − C_0|ε|^{1/8}. For almost every V, for all finite nonempty S in J(V), the set of all ρ in (0,1)^S for which the linear solution over S continues to a solution of the full equation with (1.3) has density one at 0.

**Do they answer the question?**

- Theorem 1 answers the first question of the sheet for small |ε| in the sense of Bourgain and Wang (almost-periodic = infinitely many frequencies), as the companion paper [CP3] already does; the new point is the positive density. It does so *without* the information on the spectrum that they expected to need. The paper says this correctly ("their Diophantine properties are avoided, not proved").
- Theorem 1 does **not** answer Bourgain's question of 2006 ("almost-periodic solutions (on a full set of frequencies)", Illinois J. Math. 50, p. 184): for fixed ε a positive fraction of the sites is not excited. The paper says this in the abstract, in Section 1.1, after Theorem 1 and in Section 1.5(2).
- The second question of the sheet is not treated here. The paper says so.
- Theorem 2 is on finitely many frequencies. It does not touch the question of the sheet, and the paper presents it as a refinement of the quantifiers of known theorems.

The status "answered positively for small |ε| in the sense of 2008; tori of full dimension stay open" is right.

## 3. Step-by-step check

Every line was checked by hand. "Test" refers to Section 5. All items are OK; the remarks say what was verified and where an attack was tried.

### 3.1 Section 2 (linear estimates)

| item | result | remarks |
|---|---|---|
| Conventions | OK | the norm sup + Lip is submultiplicative; "no constant depends on L, m or the number of modes" is kept everywhere |
| Lemma 1 | OK | Schur complement; G of Λ minus x does not depend on V_x; (2.3) for a density ≤ D_0 and real v; induction with \|x'−y\| ≥ \|x−y\|−1 and q ≤ 1 |
| Lemma 2 | OK | (2.4)-(2.6): the case E in spec(H') and ψ(x) ≠ 0 occurs only for finitely many V_x; change of variables V_x = F(E), F' ≥ 1; Cauchy-Schwarz with the exponents 3/4, 1/4; Chebyshev with t ≥ 1. Constant C_ψ = (1+D_0\|I\|)\|Λ\|^{5/2}δ^{-1} is right |
| Definition of good sites | OK | uniqueness of the kernel for Λ = Z^d needs that its columns are in ℓ²; this follows from (2.7) |
| Lemma 3(a) | OK | bound of f_j: \|ε\|·\|ε\|^{-1/4}; (2.10) by uniqueness; the polynomial factor (…)^{8d+8} is absorbed by e^{-2…}; Lipschitz constant of v_j between 1/2 and 2 |
| Lemma 3(b) | OK | eigenvalue equation at j and off j; simplicity by the null space argument |
| Lemma 3(c) | OK | v_j(𝓔) for 𝓔 independent of V_j; A^{-1/2} ≤ 2 for A ≥ 1/4; the sum over Z^{2d} with exponent −2d−2 converges; Fatou for Λ = Z^d; extension of h to I and the intermediate value argument |
| Remark on measurability | OK | compactness and closed graph |
| Lemma 4 | OK | (a) the factor in front of ξ_j−ξ_j' is 1+O(\|ε\|^{3/2}); the sum over j is needed later for (N1) and is proved; neighbouring sites in S' are allowed. (c) correct also for neighbours |
| Lemma 5 (new in the paper) | OK, test | see Section 4.2 |

### 3.2 Section 3 (formalism)

| item | result | remarks |
|---|---|---|
| Bracket (3.2) | OK, test | {ζ, ζ̄} = −i for ζ = (ρ+y)^{1/2}e^{-iθ}; dG/dt = {G,F} |
| Gauge condition (3.4) | OK, test | sum of k_j = \|a\|−\|a'\| |
| Norms, (3.6), (3.7) | OK | degree count m−2; convexity in the exponent of the weight, for each of the four terms |
| Lemma 6 | OK | (ii) (1−τ')²r² ≤ (16/9)r''² for σ ≤ 1/4; (iii) the two losses δ and ≥ σ/2 are used in the right order; the sum over x'' gives the factor \|X\| and all weights cancel; (iv) Cauchy steps σ/(2n), n^n ≤ e^n n!, C_1 = 2eC; (v) complex times \|t\| ≤ 2; (1−σ/2)²−(1−σ)² ≥ (13/16)σ. The factor 1/(n+1) in the third estimate is used correctly |

### 3.3 Section 4 (one KAM step)

| item | result | remarks |
|---|---|---|
| (4.1) | OK | sum over a ≥ 1 of 1/(1+a²X) ≤ (π²/6)/X; C_ϖ does not depend on S |
| P7(b) | OK | at most 1+4\|X\|+16\|X\|² ≤ 21\|Λ\|² functions; 7/8\|k_i\|−1/4 ≥ 5/8; the E_n do not depend on the parameters; diameter 2·(8/5)γ/ϖ_k = 3.2γ/ϖ_k ≤ 4γ/ϖ_k |
| Step 1 | OK, test (exact) | terms with k = 0 and degree ≤ 2; signs of (4.10)-(4.12); F has imaginary coefficients, F is real at real points and gauge invariant |
| Step 2, vectors | OK | the restriction to Ω moves the terms with neighbours outside Ω (weight ≤ e there) and with M to the right side; two divisions: γ_k^{-2} |
| Step 2, matrices | OK | first the one-sided bounds with the eigenvectors of H_X+M, then the equation on Ω×Ω: γ_k^{-3}. All divisors that occur are in (4.5), including mixed ones between the two spectra |
| Step 2, Lipschitz | OK | \|k·dω\| ≤ 2\|k\|\|dV\|; one more inversion: γ_k^{-6}(1+\|k\|) |
| Norm of F | OK | (1+\|k\|)²ϖ_k^6e^{-σ·\|k\|} ≤ 𝓛; the other factor is the summable D_ke^{s·\|k\|}. So there is one supremum and one sum, and the number of the k does not enter |
| Step 3 | OK, test (exact up to order 5) | {N,F} = [R]−R gives the formula for P_+; exponents 1.32 and 1.3 > 5/4 |

### 3.4 Section 5.1-5.7 (scheme)

| item | result | remarks |
|---|---|---|
| (W1)-(W4), situation (I) | OK | w_{m+1} = 1 on Λ_m^+ |
| (W1)-(W4), situation (II) | OK, test | a_{m+1}(D+1)−a_mD ≤ 1−15R_m/(32m(m+1)); D ≥ (15/16)R_m |
| (5.1), (5.2) | OK, test | v_m ≥ 2; v_m ≤ max(2, 3/(1−2^{-α})) |
| strips (5.3) | OK, test | the total loss is at most 3nπ²/600 ≤ 0.346 < 1/2 of the width |
| Lemma 8 | OK, test | 6d+28 = 8+14+(6d+6), from 2^8 ≤ ⟨j⟩^8 and a^{14} ≤ ⟨j⟩^{14a}; only sites with \|j\| ≤ Cm^{3/α} can give a factor > 1 |
| Opening maps | OK | Lemma 5 is applied with Λ = B_m in (I) and Λ = Z^d in (II); B_{m+1} does not meet Λ_m^+ |
| Lemma 9 | OK, test | the four exponents of r for p = 1 are 1.2933, 0.6267, 0.97 and 1.3133, all > 0.6; for larger p they are larger. T_m: (W2) gives e^{-ℓ_{m−1}} |
| (J_1) | OK | Π_1 = 𝓥_1 |
| Section 5.7, (N1), (N2) | OK | the rings are disjoint, so a change of V_i with i in ring q changes only ξ_j and M^{[q]} of ring q and the corrections of the steps; sum 7Q_qβ_q ≤ 1/100 |
| Q_m | OK, test | 3d+5 > 5d/2+4 |

### 3.5 Section 5.8-5.12 (boundary terms, limit, measurability)

| item | result | remarks |
|---|---|---|
| Lemma 10 | OK | two types of terms; in both the factor is w(x')/w_m(x) ≤ e^{-ℓ_m}; recursion for p_ν; e^{-ℓ_m} beats (r_m/r_{m+1})²β_{m+1}^{-2} by (5.2) |
| (J_m) ⇒ (J_{m+1}) | OK | the opening of ring m+1 does not touch the variables in P_m^fin and P_m^bd |
| P11, domains | OK | (5.18) with the weight w_∞; downward induction; the argument of Φ^{(q)} lies in 𝒟^q(…, r_{q+1}) |
| P11, (5.21) | OK | Cauchy's estimate with t_0 = 1/(4δ_{m+1}); derivative ≤ A_x/(t_0−1) ≤ 2A_x/t_0 |
| P11(d) (new) | OK | see Section 4.2 |
| P11(a) | OK | the lower bound for k·ω uses the first step of *all* large stages m, for fixed k |
| P11(b) | OK | X_{P'} at (θ,0,0) is small in every component; \|Z_m(θ)_x\| ≤ 2β'_mA_x on Λ_m, and only the layer Λ_m^+ minus Λ_m remains; X_H is locally Lipschitz on ℓ²; the frequencies of the modes that are not yet opened are set to ω_j. So the limit solves the full equation, not a truncated one |
| Section 5.11 | OK | Kronecker, equidistribution, (5.24) |
| Section 5.12 | OK | induction for Borel measurability in (V,τ); null sets only from "eigenvalues simple" |

### 3.6 Section 6 (Theorem 1)

| item | result | remarks |
|---|---|---|
| Lemma 12 | OK, test | the three numbers are of the orders R^{-9d−9}, R^{-5d−5}, R^{-1}, so κ_2 = 14d+13 is exactly enough; [V]_m may leave [−V_*,V_*] by h_m, which the definition of good sites allows; at most R_m^{κ_2+1} histories |
| Proposition 13 | OK | see Section 4.3; the new parenthesis in `frozen-2` ("need not form an interval") is right |
| Section 6.3, (b)-(f) | OK | (e): c_j = X_jj in [9/10,1], h_j continuous and at most 1/100; injectivity: (9/10)(2/π)(1/2) = 0.286 > 1/100 |
| Lemma 14 (new) | OK | see Section 4.2 |

### 3.7 Section 7 (Theorem 2, new proof)

| item | result | remarks |
|---|---|---|
| 7.1 | OK | 1-good sites for (Z^d,V); probability from Lemma 3(c) with Λ = Z^d; J(V) does not depend on λ, p; ergodic theorem for identically distributed V_x |
| 𝓥_m = {S ⊂ J(V)} | OK | 1-good implies 4-good, and ξ_j = E_j by injectivity of v_j; there is only one history, so no counting |
| Lemma 15 | OK | for fixed ν, k, φ all V_x with x ≠ i are fixed; H on Λ_q minus S does not depend on V_i; bound R_m^{-4} with α = 1/2 |
| L_0 | OK | depends on d, D_0, V_*, ε, λ, p, τ_*, **not** on S or b; S enters only through S ⊂ B(0,L/8). So (7.2) is legitimate |
| (7.2) | OK | expected measure ≤ L^{-4}, so probability ≤ L^{-3}, summable over all integers L |
| "all S, all τ_*" | OK | countably many pairs (S,τ_*), τ_* in {1/3,1/4,…}; one null set for each |
| Claim, frequencies | OK, test | 4β_1 = 4ρ̂^{3/8}, 3/8 > 1/3 |
| Claim, (1.3) | OK, test | cut-off error ≤ Ce^{-L}, smaller than every power of ρ̂_L = exp(−(8/3)(2L)^{1/2}); δ_1r_1^{2/3} = 2ρ̂^{67/80}, 67/80 > 5/6 (margin 1/240, so L must be very large; the statement allows this) |
| real analyticity | OK | uniform convergence in ℓ² for \|Im θ_j\| < 1/2 and finitely many angles |
| all b frequencies present | OK | coefficient ≥ ρ_j^{1/2}−2\|ρ\|_∞^{5/6} > 0, because ρ_j ≥ τ_*ρ̂_L |
| injectivity | OK | derivatives of g_j at most 4\|ρ\|_∞^{5/6}; b is fixed before L |
| density one | OK | ρ̂_L/ρ̂_{L+1} → 1 because (2L+2)^{1/2}−(2L)^{1/2} → 0; upper limit ≤ bτ_*; then τ_* → 0; outer measure because T_S need not be measurable |

### 3.8 New sentences of `frozen-2` and `frozen-3` in Section 1

- "less than 1.3·10^{-6}" (d = 1, uniform distribution on [−1,1]): D_0 = 1/2, D_1 = 3, q = 6|ε|^{1/2} ≤ e^{-5} gives |ε| ≤ e^{-10}/36 = 1.26·10^{-6}. Correct.
- "all actions ρ_j are smaller than exp(−L^α)": ρ_j ≤ 2exp(−(8/3)(2L)^α). Correct.
- "S does not depend on λ, p and τ": (6.1) contains only ε, α, L and V. Correct.
- "If L is replaced by 2L, then S changes only in a finite ball": the rings and roundings for 2L are those for L with the index m+1, for m ≥ 2. So the sets agree outside B(0,4L). Correct.
- "for d = 1 and α = 1/2 our estimates need more than L = 10^{20}" (`frozen-3`): correct, script f. For L = 10^{20} the loss σ_j^{(m)} of the modes of the first ring falls below the size of log ϖ_k at m = 73, and at that time R_m^{α/2} is still smaller than the number of these modes. So the bound of Lemma 8 fails for m = 73, …, 227, and the weaker bound that (4.7) needs fails for m = 73, …, 91. For L ≥ 10^{23} both hold in this test; with the other constants of the proof L must be larger still (script a).
- "other conditions are more restrictive" (Section 1.5(1)): correct, by twenty powers of ten for d = 1, see S8.
- [Bo96] (`frozen-3`): the summary and Section 6 of the preprint IHES/M/95/80 (text in `audit5b/refs/text`) say what the paper says: wave equation with Dirichlet conditions, (6.1); "We will consider {λ_j} as parameters, by variation of the potential"; "λ_j = πj + O(1/j)"; the amplitudes |a_j| → 0 "sufficiently fast", Proposition 6.104; the author did not attempt to make the decay explicit (last remark). One word is not exact, see S6.
- [DJY26], [Wan26] (`frozen-3`): agree with Theorem 1.1 of the first and with the abstract of the second.

## 4. Comparison with the audited texts, new parts, and the attack list

### 4.1 Theorem 1 against `CONSTRUCTOR5-section10-positive-density.md` and `CONSTRUCTOR5-independent.md`

The strategy is the same. The statement agrees with the audited one, with these differences: all integers L instead of L = 2^i, statement (e) with the formula for U(θ)_j, and explicit exponents κ_1, κ_2. The five changes that AUDIT5D.md, Section 7, requires are in the paper (limits of the result, credits for the decay in the diagonal case, d = p = 1 in problem (b), the reservation on [FSW86] and [CLZZ26], dependence of S). Remark 1 of AUDIT5D-KAM.md (definition of ω^m for modes that are not yet opened) is fulfilled in the proof of Proposition 11(b).

BLIND7-B.md is a complete reconstruction from the statement. The paper describes it correctly.

### 4.2 The parts that are new in the paper

- **One scheme for both theorems.** The properties (W1)-(W4) are what the scheme needs. I checked them in both situations separately, and I checked at every place where "situation (I)" or "situation (II)" matters: (5.5), M_1, M_2 ≠ 0 only for m = 1 in (II), ϑ ≤ e^{-L}, w_∞, S^{(m)} = ∅ for m ≥ 2 in (II) (then O_m = id, M^{[m]} = 0).
- **Lemma 5 (one unitary map).** X^TX = 1; W^TW = 1 and W^TX = 0 by the two identities with (1+T)Q = 1 and F^TF = 1−T²; block formula for M; the bounds use that H_{B'}F is computed from the eigenvalue equation and is small. Exact identities and all bounds were tested (script b).
- **Exponents.** δ = R_m^{-4} in Lemma 2 gives C_ψ ≤ CR_m^{5d/2+4} ≤ Q_m; κ_2 = 14d+13 is what Lemma 12(a) needs; κ_1 does not interact with κ_2.
- **All integers L.** Borel-Cantelli with L^{-3} is summable over all integers; the audited text needed only powers of 2.
- **Theorem 1(e).** Follows from (6.4), (6.5). The sum over l ≠ j of |X_jl|(ρ_l/ρ_j)^{1/2} is at most C|ε|^{1/2} because ρ_l/ρ_j ≤ 2 *inside one ring*. Modes of other rings do not occur in the sum, since X^{(m)} acts in one ring only. One could fear that the tail of a large inner mode covers a small outer mode. This does not happen: an inner mode reaches ring m only through the shell, with a factor e^{-ℓ_{m−1}}, and ℓ_{m−1} = R_{m−1}^{(1+α)/2} is much larger than log(1/ρ_j) ~ R_m^α. In the proof this is contained in Lemma 10 and in the bound |h_{j,m'}| ≤ Cδ_{m'}A_j, which is relative to A_j ≤ Cρ_j^{1/2}.
- **Proposition 11(d).** h_{x,m} from (5.18), h_{x,m'} from (5.21), both relative to A_x, analytic for |Im θ| < 1/2.
- **Lemma 14 (density).** (1) The event that the local eigenfunction exists but the site is not in S has the probability Cl^{-2}; the set N_j is independent of V_j, as needed for Lemma 3(c), and Lemma 12(a) with A = 1/2 is applied to the potential with the changed value V'_j. (2) Markov with exponent d−1/2 against d−1/4, summable in m. (3) Independence in residue classes modulo 2l+1: the balls B(j,l) of different sites of a class are disjoint for the ℓ¹ norm; Hoeffding holds for independent events with different probabilities. (4) The shells have the relative volume R_m^{(α−1)/2}.

### 4.3 The attack list of the order

1. *Which quantity depends on which V_x and which amplitude.* ξ_j, X, W, M^{[q]} for ring q depend on V in B_q (situation I) or on all of V (situation II), and not on τ. H on Λ_m minus S_m and on Ω_m does not depend on V_j, j in S. ω^{(m)}, M^{(m)}, P_m depend on V in Λ_m and on τ_j, j in S_m. The history depends on the rounded values only, and not on τ. In Proposition 13 everything except V_i is fixed; the only things that move with V_i are the parameters of the scheme and the history. This is consistent.
2. *Many frequencies.* The excluded measure is a sum over k of one-dimensional measures 4D_0γ/ϖ_k. The volume of the parameter set and the number of modes do not enter. The number of histories enters with the power R_m^{κ_2+1}, which is harmless against exp(−R_m^α/100).
3. *Sums over k with product weights.* C_ϖ < ∞ because Σ⟨j⟩^{-d−1} < ∞. The price ϖ_k^6 is paid by the strips σ_j ~ |j|^α/m² (Lemma 8). Modes of old rings have narrow strips compared with R_m^α, but there are few of them for which the factor exceeds 1.
4. *Normal frequencies of shell sites and bad sites.* For the resonance estimate only Weyl's inequality is used, so nothing about these eigenvalues is needed. In the homological equation localization is needed only in Ω_m, and only for the weight w_m. At bad sites the weight is 1 and the Euclidean norm of the resolvent is enough.
5. *Constants that depend on the step.* Q_m, σ_m, 𝓛_m, C_ψ enter only through (4.4), which is checked in Section 5.7 with one κ_0 for all steps. Test: script a.
6. *Limit and limit equation.* See 3.5. The boundary coupling Γ_m vanishes at z = 0 together with its derivative on the torus, and its transformed part P_m^bd is at most β²_{m+1}.
7. *Fubini and "almost every V".* First τ (and L, S, τ_*) is fixed, then the probability is estimated, then Fubini and Chebyshev. There is one null set for each L, and for each (S,τ_*) in Theorem 2.
8. *λ = 0.* The statements stay true and trivial; there is no division by λ, and no lower bound for |λ| is used.
9. *Small and negative ε, α near 0 or 1.* ε_0 does not depend on α, λ, p. L_0 → ∞ as α → 0 (because of R_m^α) and as α → 1 (because of ℓ_m). Both are said in the paper.

### 4.4 Theorem 2 against `CONSTRUCTOR5-section9-given-modes.md`

The audited proof uses a cut-off |k| ≤ K, boxes of radius L^{2^m}, and Lebesgue measure in the space of the b frequencies with factors (2D_0)^b and (2K+1)^b, and there L_0 depends on S. The paper uses product conditions for all k, R_m = 2^mL with α = 1/2, and one V_i at a time; L_0 does not depend on S. The final exponents (3/8, 67/80, 1/3, 5/6) are the same. The remarks of AUDIT5C.md (credit to [GSW23], all b modes are present, dependence of the null set on ε, λ, p, measurability) are fulfilled in the new text.

## 5. Computations

All scripts and outputs are in `audit-paper-posdens/scripts/`, one core each.

| script | what it tests | result |
|---|---|---|
| `a_scales.py` (33 s) | all exponents and all conditions "L ≥ L_0" together, for d = 1, …, 10, p = 1, …, 8, several α, m = 1, …, 60 | all OK. With κ_0 = 200 all conditions hold together, e.g. for log10 L ≈ 67 (α = 1/2, d = 1), 192 (α = 1/2, d = 3), 1559 (α = 0.1, d = 1). So the conditions are consistent, and L is astronomically large |
| `b_split.py` (2m40s, 60 digits) | Lemmas 3, 4, 5 for d = 1 and d = 2, neighbouring sites in S', B = Λ and B ≠ Λ, ε = 10^{-2}, …, 10^{-8}, with Lipschitz quotients | identities (unitarity, W^TX = 0, formula for M) up to 2·10^{-60}; all quotients (left side)/(bound without C) decrease with ε; for B = Λ: M_1 = M_2 = 0 up to 10^{-56} |
| `c_homological.py` (54 s, exact rationals) | (4.8)-(4.12), reality, gauge invariance, imaginary coefficients of F, the formula for P_+ | exact |
| `d_torus.py` (3 s) | Theorem 2 in finite boxes: invariant tori with b = 2, 3 computed directly, d = 1 and 2, p = 1, 2, λ = ±1, ε = 0.02, actions from 10^{-2} to 10^{-5} | 48 runs converge, residual ≤ 6·10^{-17}; \|ω−E\|/\|ρ\|^{1/3} ≤ 0.047 and error/(\|ρ\|^{5/6}e^{-dist/2}) ≤ 0.0063, both tend to 0; a direct integration up to t = 300 agrees up to 4·10^{-12} |
| `e_rings.py` (6 s) | Theorem 1(c), (e) in a finite box: d = 1, 25 sites, random V, 3 modes in an inner and 3 in an outer ring (neighbours allowed), actions about 10^{-5} and 10^{-9}, ε = 10^{-3} | 12 runs, residual ≤ 4·10^{-18}; c_j ≥ 0.99999, \|h_j\| ≤ 0.0057 for the modes of both rings (theorem: 1/100), \|ω_j−V_j\| ≤ 0.023ε; a direct integration up to t = 200 agrees up to 3·10^{-13}, and \|u_j(t)\|/ρ_j^{1/2} stays in [0.994, 1.006] |
| `f_size_of_L.py` (3 s) | the sentence on L = 10^{20} in Section 1.2 (`frozen-3`) | correct, see 3.8 |
| `g_eps0.py` (1 s) | what Theorem 2(i) needs from ε_0, for d = 1, 2, 3 | 6.1·10^{−27}, 4.5·10^{−38}, 1.5·10^{−51}, see S8 |

These tests cannot prove the theorems. They exclude sign errors, wrong exponents and wrong algebra.

## 6. Sources and history

Checked against the sources (texts in `audit5b/refs`, `audit5d-kam/refs`, `audit5d/refs`, `refs`, or on the web):

| statement of the paper | result |
|---|---|
| [BW08], quotations on p. 7 | exact |
| [Bo06], p. 184, problem (b), "almost-periodic solutions (on a full set of frequencies)"; Theorems 1.1 and 4.1 | exact |
| [Bo05], two kinds of tori (abstract), exponent 1/2, product conditions | agrees with the abstract and with three later papers |
| [FSW86] | the paper says that the introduction contains a random linear coupling and that a claim for ε ≠ 0 may be there. Right and cautious. No sentence says the opposite |
| [Wa90, p. 480], [Au22, 3.1], [Yu12, p. 1-3, (1.5)] | exact |
| [Po90], decay of the actions, condition O(\|I\|^a) with a > 1 | correct |
| [CLSY18, (1.8), Theorem 1.1], [Co24, (1.5), Theorem 1.1], [BMP21, Definition 1.1] | correct; volumes and pages of the first two confirmed |
| [CLZZ26], pages 1-2 | correct; the reservation is stated |
| [CDZZ26, (1.6)], [DFP26], [BP26], [BGR25] | correct |
| [LW24], Theorem 1.1, Theorem 7.1 (every d), Remark 16 | correct |
| [GSW23], [GSW26] | quotations from the abstract exact; [GSW26] is on quasi-periodic solutions |
| [AM93], [St11, Theorem 3] | correct; Lemma 1 is proved in the paper anyway |
| [Bo96], Section 6 (`frozen-3`) | correct up to one word (S6); compared with the preprint IHES/M/95/80 |
| [DJY26, Theorem 1.1], [Wan26] (`frozen-3`) | correct |
| [FSW86, Section 4.2] and the pages of [CLZZ26] after p. 2 | not readable for anybody in this project; no open copy found (OpenAlex: "closed", 17:32 UTC). The paper says this |

Search for a competing theorem (four searches on the topic and the papers above): I found no theorem with infinitely many frequencies for (1.2) with ε ≠ 0. All results with hopping that I found have finitely many frequencies. The sentence "Theorem 1 is new as far as we know", with the reservation on [FSW86] and [CLZZ26], is adequate. The word "first" does not occur in a claim.

## 7. Formal rules (`frozen-4`)

| rule | result |
|---|---|
| author line `\author{Curated by Paata Ivanisvili}`, no affiliation, no e-mail | OK |
| `\date{22 December 2026}` | OK |
| last two sentences of the abstract | OK, exact |
| labels and citations | all resolve; 29 entries, all cited |
| overfull or underfull boxes, warnings | none (own compilation, three runs) |
| pages looked at as images | all pages of `frozen-2`, the changed pages 2-5 and 32-34 of `frozen-3`, and the changed pages 1, 2, 4, 32, 33, 34 of `frozen-4`; the ink of all 34 pages lies in the text block (1 inch margins on both sides, measured on the images); no problem of layout |
| pdf belongs to the tex | yes, the text is identical with my own compilation |
| internal file names, names of workers or agents, coordinator, open marks | none |
| provenance | every sentence that I can check is true: the two audits of Theorem 1, the audit of Theorem 2, the reconstruction (statement received, no hint, differences of the proofs, the exponent 1/2). The sentence on the second AI agent says now what this agent has read (F10). The paragraph on the two readers of this text is true with the verdict above: I gave my verdict before I opened the notes of the other reader, and I used numerical tests; all changes that I required (F1-F6, F8-F10) concern the introduction and "Provenance" |

## 8. The three most serious issues

There is no serious issue in the mathematics. What a reader should know, in the order of importance:

1. The reservation on [FSW86, Section 4.2] and [CLZZ26]: nobody in this project could read these texts completely (both are behind a paywall, no open copy exists according to OpenAlex). The paper says so. A person has to read them before priority is claimed for Theorem 1. This is not a defect of the paper, but it is the largest open risk for the claim "new".
2. The theorems are qualitative. ε_0 is not explicit and extremely small (for d = 1 the estimates of the proof need at least |ε| ≤ 6.1·10^{−27}, see S8), L is astronomically large, and the tori have no typical initial data. The paper says this in Sections 1.2 and 1.5.
3. All checks so far are by AI agents. The new form of the proof of Theorem 2 has two complete readings (this report and the second reader), but no independent reconstruction. "Provenance" says so.

## 9. Comparison with the second reader (written after the verdict of Section 0)

I sent my verdict at 17:55 UTC. After that I read the notes of the other reader (`audit5b/NOTES-PAPER-D.md` and Section 9 of `AUDIT-PAPER-SMALL-HOPPING.md`), for the version `frozen-2`. The two readings are independent of each other. The result is the same: both theorems valid, no error, no gap.

- The other reader found one missing credit, [Bo96]. It is entered in `frozen-3`. I had not noticed that it was missing.
- Test of Lemma 5: the other reader used 160 digits and values of ε inside the range of the lemma; the constants C in the bounds are at most 0.82 (at most 20 for the Lipschitz constants). This agrees with my script b.
- Size of L: for d = 1, α = 1/2, L = 10^{20} the other reader finds that the inequality of Lemma 8 is false from stage 71 on, if every site of the box counts as excited (the notes name the stages 71 to 76, because the script prints only the first six). My script f assumes only R_1/8 excited sites in a part of the first ring, uses a lower bound, and finds the same effect in the stages 73 to 227. So the sentence in Section 1.2 has two independent checks.
- Du, Tong and Li, Nonlinearity 38 (2025) 075005, tori of full dimension for lattice systems (remark B2 of the other reader). I read the hypotheses of their Theorem 1 and Section 6 in a text extract of the journal page (`audit-paper-posdens/refs/`). The theorem does not compete. It assumes that Σ_A sup|P_A| e^{m[A]} is small, with m > w > 0, on the domain Σ|y_i|e^{w[i]} < s, where [A] = 1 + Σ_{i in A} log^γ(1+|i|). A hopping term is P_{ij} = 2ε(I_iI_j)^{1/2}cos(x_i−x_j). It is analytic on this domain only if I_i ≥ s e^{−w[i]}, and then the term with the weight is at least 2εs·exp(m[A] − w([i]+[j])/2), which tends to infinity. A citation is optional; it is not needed for the correctness of the text.
