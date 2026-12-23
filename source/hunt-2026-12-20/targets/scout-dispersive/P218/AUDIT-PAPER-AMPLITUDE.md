# AUDIT-PAPER-AMPLITUDE: referee report on papers/p218-almost-periodic-solutions-random-nls.tex

Auditor: referee agent (the author of `AUDIT4.md` and `AUDIT6.md`), 22 December 2026. AI-generated.
State: **FINAL**, 16:46 UTC. First complete version about 16:20 UTC. Added since then: a second reading of the proofs (Section 5), the changes 9 and 10 (Section 6), two corrections of wording (row 15, change 6), and the section "Final version". (The time "16:35" in earlier copies was wrong by a few minutes.)

Text read: `papers/p218-almost-periodic-solutions-random-nls.tex`, "Almost-periodic solutions of the nonlinear random Schroedinger equation with the amplitudes as parameters", 31 pages.

| version | sha256 (.tex) | what I did |
|---|---|---|
| 16:02 | `45af8b26ad31d18ccfa701c2042b80971203be6ceb010adaaf1a855064bf55d1` | all 31 pages read as printed (page images); every step derived again |
| 16:09 | `cb08af3a1369af4660a7f92080032653f4ec79ce528d342509b61856f223053f` (.pdf: `8e814f33c08c14204ec206576a539257587dda688ee245003886c013e71f463d`) | diff against 16:02: one paragraph of the section Provenance and one comment line. Both read. My compilation gives the same text as the PDF; no undefined references, no overfull or underfull boxes |
| 16:37, **final** | `a1f51a8a10d1ed5d291ba7bd25e7646a598d8e85291861e399b67662b300b750` (.pdf: `82949e67bd0e352521437ad51f0d6c78ee538e4f936e2f5b841c300106bdd7ad`) | complete diff against 16:09, every changed place read; compiled; see the next section |

Sections 0 to 7 are about the 16:09 version. The verdict for the final version is in the next section and in Section 8. Frozen copies: `audit6/paper/`.

## Final version

**Final version** (16:37 UTC, 31 pages): `papers/p218-almost-periodic-solutions-random-nls.tex`, sha256 `a1f51a8a10d1ed5d291ba7bd25e7646a598d8e85291861e399b67662b300b750`, and `.pdf`, sha256 `82949e67bd0e352521437ad51f0d6c78ee538e4f936e2f5b841c300106bdd7ad`, as in `PAPER-VERSION-AMPLITUDE.txt` (sha256 `51c2f463...`). Compared with `cb08af3a...` the source differs in 22 places. I read all of them, and every one is right. No statement, no constant and no step of a proof was changed (two explanations were added, R4 and M2 below); the 20 statements are identical and all 135 labels have the same numbers. The ten changes of Section 6 are entered. My compilation gives 31 pages and the same text as the PDF, without undefined references and without overfull or underfull boxes; with `\withDfalse` the paper also compiles, and [CP3] disappears completely. The companion paper on the eigenvalues was changed twice since my report (now `bf9d1e5124c5416f6cd618605ad7676c27f04a588fe1894734fbc2d14bbddd08`, 16:43 UTC). Its 28 statements, the conditions (D) and (L), the properties (P1) to (P3) and the whole text from its Section 2 to its Provenance are identical to `424d00b2...`. So "Theorem 5(iii)", "Proposition 6", "Theorem 3(i)" and tau_r = d(4r+5)+1 are still quoted correctly. **Verdict for this version: VALID, conditional on Theorem A.**

Lists: `audit6/scripts/final_version.py`, output `.out`. If a companion paper is changed again, run this script: every line of the parts (3) and (4) has to say "True", and the numbers in part (3) have to be 3, 5, 6. Then the quotations are still right. (Part (4) compares the three titles. All of this was so at 16:44 UTC.)

The places that the author asked me to compare (his numbers in `PAPER-VERSION-AMPLITUDE.txt`):

| place | result |
|---|---|
| R4, Lemma 5, Step 5 | right, and more exact than my text. On a compact interval the size of the largest atom is upper semicontinuous for weak convergence, so the event is closed up to a null set |
| R6, after Theorem A | right. In [CP1] Section 4 (proof of Theorem 3) cites neither Theorem 4 nor Theorem 5, Sections 5 to 7 do not cite Theorem 3; common are the lemmas `lem:box`, `lem:cube`, `lem:minami`, `lem:nb` |
| R9, [CP3] | right. Theorems 1 and 2 of [CP3] (`223a17c6...`) say what is mentioned here. I read these statements, not their proofs |
| R10, Provenance on Theorem A | right; agrees with the Provenance of [CP1] |
| C1, "independently" | agrees with the facts that the coordinator confirmed. The words "the same list of estimates" go one step further than his message; `CONSTRUCTOR5-independent.md` supports them ("None of (P1)-(P7) is used", and its Section 8 answers to a sketch) |
| C2, checks of [CP2] | right; agrees with the Provenance of [CP2] (`5c026e75...`, and also `687fe780...` of 16:43 UTC, where only credits and Provenance were changed) and with the heads of `BLIND6.md` (hint of one line) and `BLIND6-B.md` (no hint) |
| M1, Section 10.3 | right |
| M2, Lemma 19, Step 5 | right. (1-c_Nm_+)u(N) = a_Nu(0) with a_N > 0 and u(N) != 0, so 1-c_Nm_+ = 0 if and only if u(0) = 0 |
| M3, margin | layout only |

Two remarks on wording. They are not conditions of the verdict:

- **Provenance, first paragraph.** The companion [CP1] now says "Several of these agents use the same AI model, so common errors are possible." The same is true here: the heads of `BLIND4.md`, `BLIND4-B.md`, `BLIND8.md` and `BLIND8-B.md` name one model, and it is mine, too. I recommend to add this sentence after "... by an agent that sees only the statements."
- **Section 1.3, after Theorem A.** "The proof of this theorem was checked twice" now follows two sentences that mention Theorem 3 of [CP1]. Clearer: "The proof of Theorem~A was checked twice".

## 0. Result (16:09 version)

**VALID WITH MINOR FIXES** (credit and wording only; list in Section 6), conditional on Theorem A = (P4), which is quoted from the companion paper [CP1] and was not audited here.

I found **no error and no gap** in the printed proofs of Theorem 1, Corollary 2, Lemma 5, Theorems 15 and 16, Proposition 17, Lemmas 18 and 19.

The three points that matter most:

1. **Everything in case (I), for every eps, rests on Theorem A.** The paper says so in the abstract, in Section 1.3, after Theorem 15 and in the section Provenance. This is stated correctly and should not be weakened.
2. **What is proved is an existence theorem for special data** (sparse sets of good or dominant modes, exponentially small actions, tori not of full dimension). The paper says so in the abstract, in Section 1.4 and after Proposition 17. Also correct.
3. **The credit to Liu and Wang (Theorem 7.1 of the published version, every d) is now right** in Section 1.3, after Theorem 15 and in the bibliography. One small credit is still missing: Simon, for the simplicity of the eigenvalues (change 1).

## 1. Claim as stated

(L): almost surely H = eps Delta+V has simple pure point spectrum and E sum_n |psi_n(x)||psi_n(y)| <= C_L e^{-mu|x-y|}. V_x independent, bounded densities, supports in [-W,W].

- **Theorem 1.** For almost every V, all p >= 1, all lam != 0: for every finite set S of gamma_p-good modes (F), and for every infinite set S of gamma_p-good modes with |x_{s_1}| >= R_0(V,p) and |x_{s_{i+1}}| >= 2|x_{s_i}| (I), all small delta, and all y in prod [eta_s,2eta_s] outside a set of relative measure <= C delta^{2p}, there is an invariant torus with rationally independent frequencies omega_s(y), with (1.4)-(1.7): close to the torus of the linear equation and |U_y(theta)(x)| <= C delta e^{-a|x|}. In case (I) delta_0 and C do not depend on S.
- **Corollary 2.** V_x i.i.d. with bounded density of compact support, 0 < |eps| <= eps_0(p,d,law): good modes have density >= 1-C_p|eps|^{1/2}, and Theorem 1 applies to them.
- **Theorem 15.** d = 1, every eps != 0: for almost every V and all p, lam there are exponentially localized almost-periodic solutions with infinitely many rationally independent frequencies.
- **Theorem 16.** Case (I) of Theorem 1 with p-dominant modes, 4(p+1)T_{nj} <= tau_j for all n != j, in the place of good modes.
- **Proposition 17.** d = 1, every eps != 0: the centres of the p-dominant modes have positive lower density.

## 2. Does it answer the sheet's question?

The question of Bourgain and Wang (JEMS 2008) is whether almost-periodic solutions exist for the nonlinear random Schroedinger equation with small hopping. **Yes**: case (I) of Theorem 1 with Corollary 2 gives such solutions, for almost every V and with the amplitudes as parameters, provided that Theorem A is right. For small |eps| the bare existence is also proved in [CP2] without Theorem A. The stronger question of Bourgain's survey (2006), almost-periodic solutions "on a full set of frequencies", is **not** answered. The paper says both things in Section 1.1 and in Section 1.4.

## 3. Step-by-step check of the printed text

Numbers of theorems and formulas are those of the PDF.

### 3.1 Section 2

| no. | place | result |
|---|---|---|
| 1 | 2.1, Q(x,y) <= C(1+abs(x))^{d+1}e^{-mu_1 abs(x-y)} (**new in the paper**) | OK. The expectation of sum (1+abs(x))^{-d-1}e^{mu_1 abs(x-y)}Q(x,y) is finite because mu_1 < mu |
| 2 | (2.2): abs(psi_n(x_n))^2 >= c/(1+abs(x_n)) (**new**) | OK. abs(psi_n(y))^2 <= abs(psi_n(x_n)psi_n(y)) <= Q(x_n,y) at a maximum; half of the mass is in a ball of radius C'log(2+abs(x_n)) |
| 3 | (P2) (**new**) | OK. By (2.2) and sum_n abs(psi_n(y))^2 = 1 at most C(1+abs(y)) centres are at y; sum over abs(y-x) <= j gives C(1+abs(x))(1+j)^{d+1} |
| 4 | (P3) (**new**) | OK, by division; exponent d+3/2 <= A_0 = d+2 |
| 5 | (P4) = Theorem A | OK as a quotation: [CP1, Theorem 5(iii) and Proposition 6] in the version `424d00b2...` say exactly this, for every r, with repeated indices, and for every choice of centres |
| 6 | Lemma 5, Step 1 | OK. E abs(V_x-b)^{-1/2} <= 1+4rho; A_j <= 2dC_1 abs(eps)^{1/2}A_{j-1}, A_0 <= max(C_1,A_1), hence A_0 <= C_1 if the factor is <= 1/2 |
| 7 | Lemma 5, Step 2 | OK. (sum a^2)^{1/4} <= sum a^{1/2}, Fatou, uniform in E |
| 8 | Lemma 5, Step 3: psi(0)^{-2} = 1+F(E) | OK. The auxiliary function zeta is not assumed to vanish; the proof uses only that E is simple |
| 9 | Lemma 5, Step 4: spectral averaging | OK, with the inequality in the direction that is needed |
| 10 | Lemma 5, Step 5: density >= 1-C gamma^{-1/4}abs(eps)^{1/2} (**new**) | OK. Chebyshev with the power 1/4, then Markov; ergodic theorem. Measurability is not mentioned (change 4, optional) |

### 3.2 Section 3

| no. | place | result |
|---|---|---|
| 11 | signs: X_F, bracket, {H_0,q_n qt_m} = i Omega q_n qt_m | OK, derived from i dq_n/dt = dH/d(qt_n) |
| 12 | Lemma 6 (i)-(iii) | OK. The sum over k gives exactly one factor <n,m> by (P2). In (iii) (P4) is used for tuples with repeated indices, as it is stated |
| 13 | Lemma 7, (3.8), (3.9) | OK. bD >= (mu/(4r_+)) sum abs(x_k-x_{l_i}) and 2a' <= mu/(16r_+); the weight e^{mu abs(x_k-x_l)/4} of the algebra is covered |
| 14 | Lemma 8 | OK. T J T^T = J for matrices of the algebra; bounds for the flow and for its derivative in both spaces a, a/2 |
| 15 | Proposition 9 | OK. Degrees: all indices that occur are at most J+(J+1)J, so r <= (J^2+2J)p+1 <= r_+ = (J+1)^2p+1; (i) gives abs(Gamma(v)_k-v_k) <= C norm(v)^{2p+1}e^{-4a' abs(x_k)} and norm(D Gamma-1) <= 1/2, which is what Section 8 uses; (ii) the vector field of R is bounded by e^{-4a'(M-1)abs(x_k)} |

### 3.3 Section 4 (twist)

| no. | place | result |
|---|---|---|
| 16 | (Z1)-(Z4), Lemma 10 | OK, also for r = 2 |
| 17 | Lemma 11 | OK. Main diagonal 0.99-0.01; sum over s in S and the two normal frequencies: 1/200+1/100 <= 1/32; result 1/2-3/32 >= 1/4. The combinatorial constant is right: 2*3^{p-1}+1 <= 3^p, so gamma_p = 1/(200*3^p(p+1)!) is small enough |

### 3.4 Sections 5 and 6 (KAM step)

| no. | place | result |
|---|---|---|
| 18 | (5.1), (5.2), (5.4), (5.5); slow factors | OK. Powers of log(1/beta_nu) are absorbed by any positive power of beta_nu; all exponents recomputed (12iota/(5p), 5.8iota/p) |
| 19 | start of the induction | OK |
| 20 | (6.3)-(6.7) | OK. Schwarz's lemma, also for two points in different components of the parameter domain |
| 21 | homological equations for k = 0 and k != 0, degrees 0, 1, 2 (six kinds) | OK. Hermitian normal form B; sum of two eigenvalues for the terms z z, difference for z zb; only k != 0 needs a divisor for z zb |
| 22 | (6.10), the generating function | OK |
| 23 | (6.11)-(6.15), the new remainder | OK. 5/8-15iota > 3/5; 4 beta^{9/40} is summable |
| 24 | (6.16), inclusion of new modes | OK. 9/40 > 1/5 and 1/4-17iota > 1/5 |
| 25 | Step 6 (a), (b), (c): modes that enter, modes of S that enter, modes outside | OK. In (b) the exponent is (5/12)(1-14iota)+3/4 = 1.16 > 1.1. All cases of pairs (n,m) are treated; the exact form of the new normal form is consistent |
| 26 | what is needed of S | OK. Only the centres, eta_s and the lacunarity; so Theorem 16 may use this section |

### 3.5 Sections 7, 8, 9

| no. | place | result |
|---|---|---|
| 27 | Lemma 13, measure | OK. Weyl's inequality for the eigenvalues; monotonicity in one variable y_j with abs(k_j) = max abs(k_s); 8iota-6iota = 2iota, (2M-1)iota = 2p+iota; result C delta^{2p} |
| 28 | 8.1 convergence | OK, (6.15) is summable; uniform on O |
| 29 | 8.2 frequencies, independence over Q | OK. Every k is in the range of all late steps; the excluded sets contain the resonances |
| 30 | 8.3 dynamics | OK. The limit solves the full equation: each component of X_R and X_{H_0+Z} converges; uniqueness for (NLS) in l^2 |
| 31 | 8.4 estimates, injectivity, Bohr-Fourier coefficients | OK. sum over n of e^{-2a abs(x_n)} abs(psi_n(x)) <= Ce^{-a abs(x)} by (P2), (P3) |
| 32 | Remark 14, proof of Corollary 2 | OK |

### 3.6 Section 10

| no. | place | result |
|---|---|---|
| 33 | comparison with the audited text (`audit6/CONSTRUCTOR6-frozen-1515.md`, `AUDIT6.md`) | OK. All five fixes of `AUDIT6.md` are in the paper. The printed proof of Lemma 19 is the audited one (spectral averaging in V_0), not the proof of `BLIND8.md` |
| 34 | (10.2), Lemma 18 | OK. Main diagonal p tau_j; the two normal frequencies cost at most p tau_j/2 by dominance; the rest is <= (6/32)p tau_j; so the result is >= tau_j with room. The sum over S is exponentially small |
| 35 | "The constant in (10.1)" (new) | OK. Every number > 2(p+1) works (then R_0 and delta_0 depend on it); below 2(p+1) the leading part can have the wrong sign, for k_j = +-1, n = m |
| 36 | measure estimate for dominant modes | OK. The loss 1/tau_j <= C(1+2L_nu)^{p+1} is a slow factor, because abs(x_j) <= 2L_nu for the modes that take part |
| 37 | Lemma 19, Steps 1, 2 | OK. One bound state for every h > 0; weak convergence of mu_x whatever V does outside [-N,N] |
| 38 | Lemma 19, Steps 3, 4 | OK. The law of M_+ does not depend on N; Neumann series; (10.11) |
| 39 | Lemma 19, Steps 5, 6 | OK. See the next line for the second bad event. Conditional expectations with respect to V_1..V_N and V_0 are in the right order; (2.7) is used for a set that does not depend on V_0 |
| 40 | "second bad event" of `BLIND8-B.md` (the outside solution decays from N towards 0) | **Covered.** Continue u to the site 0. Then 1-c_N m_+ = u(0)/(s(N+1)u(N)) and a_N = 1/s(N+1), where s(0) = 0, s(1) = 1. So the condition abs(1-c_N m_+) < q^{N/4} in Step 5 is exactly this event. (`BLIND8.md` covers it too, by abs(e_1z-e_2) < beta in its Lemma G3(b).) |
| 41 | Lemma 19, Steps 7, 8, (10.14) | OK. No circle in the order R, vartheta, eta, N; T_{ns} <= t_p, tau_s >= 4(p+1)t_p |
| 42 | Proposition 17 | OK. The event G_0 is measurable; each mode serves at most 1/c_0 sites and each centre at most 1/c_0 modes; so lower density >= c_0^2 P(G_0) > 0 |
| 43 | Theorem 15 | OK. (L) for d = 1 and every eps: Remark 4 refers to the proof (not the statement) of Damanik's Theorem 4.1 and to (49) of Stolz for the limit. Both references are right |
| 44 | the sentence on the second proof, Section 10.3 | OK. It describes `BLIND8.md` correctly |

## 4. The new paragraph on Section 10 in the section Provenance (16:09)

I read `BLIND8-B.md` (sha256 `330a57633f2a5efed8c8933402675b75bf0e6084b38bbeb75f40df554aa595f0`) completely and checked its Sections 2 and 3 line by line. I found no error. Its proof of Statement G is correct: Lemma G1 (one bound state), (G3) (the law of u(1)/u(0) has no atoms), Step 3 (deterministic estimate), Step 5 (spectral averaging), Proposition G3 (compactness and orthogonality). Its Lemma 3F is the twist estimate with the same constant 4(p+1); the balance is 0.99-0.01-0.26-0.26 = 0.46.

So the paragraph is right in all its statements: two independent proofs of both steps, no hint, the differences between the proofs. (I did not audit the two first reconstructions `BLIND4*.md`/`BLIND.md`, on which the parts on Theorem 16 rest.)

`AUDIT6.md`, Section 10, needs no change: `BLIND8.md` treats the second bad event.

## 5. Computations and literature

**Second reading.** After the first complete version of this report I derived all proofs again from the TeX file of the 16:09 version (Sections 2.1, 2.2, 3 to 9, 10.1 to 10.3). No finding.

**Computations.**
- `audit6/scripts/paper_formulas.py` (new; output `.out`), written from the PDF: (A) the inequalities between exponents and constants of Sections 3 to 8 and 10.2 (41 checks, exact rationals, p = 1..60): all true. (B) The six homological operators L_0 to L_5 of Section 6: {N,F} = -i e^{ik theta} L_i F with random Hermitian Q, 200 samples, error 5e-14. (C) The second derivatives of Z_1 used in Lemmas 10, 11 and 18 (the factors p and p(p+1), and the bound for the other terms): exact in 24 random samples, p = 1..4.
- The shares of modes with 4T_{nj} < tau_j for p = 1 (Section 10.2: about 6 % for eps = 0.25, 2 % for eps = 1): both programs give 6.3 % / 6.5 % and 2.1 % / 2.0 %.
- The shares of 1-dominant modes after Proposition 17 (42 %, 16 %, 0.9 %, 0.015 %, 0.02 %) agree with the output of the author's script and, for eps = 0.25, 0.5, 1, with my own program (`audit6/scripts/rarity.py`: 0.92 %, 0.014 %, 0.022 %).
- `code/check6_second_event.out`: agrees with no. 40.
- My tests of (10.11), of the twist inequality and of a complete torus on dominant modes are in `AUDIT6.md`, Section 4. They are illustrations.

**Literature.** I compared every description, quotation and theorem number in Sections 1 and 10 with a source, as far as I could get it.
- Text of the theorem read: BW08, Bo06, FKS12, LW24 (published version), SW26, GYZ14, HS26, BGR24, BMP23, FLS15, Po90, Po02, DHP25, DJY26, NNS13, Da11, St11, Yu12, CSZ26, AF88, JKA10, BoC26 (abstract and introduction). All right, except for the credit in change 1.
- First pages or abstract only, as the paper itself says: FSW86, CLZZ26, GSW23, GSW26. Right as far as visible.
- Wa26: abstract, Theorem 1.1 and the content of Remark 1.2 only through extracts of a search engine; they agree with the paper.
- Bibliographic data (journal, volume, number, pages or paper number, year) of all published items compared with Crossref or the publisher's page: no error.
- [CP1], [CP2]: titles, theorem numbers and descriptions agree with the versions `424d00b2...` and `94081ec2...`, and also with the later versions `bf9d1e51...` and `687fe780...`.

## 6. Exact list of changes (for the 16:09 version; all entered in the final version)

Changes 1, 2, 3, 5, 7 and 8 were entered as proposed, 4, 6, 9 and 10 in the author's words.

**To do**

1. **Section 1.5, credit.** Old: "The eigenvalues are simple by \cite[Theorem~1]{NNS13}." New: "The eigenvalues are simple by a theorem of Simon, see \cite[Theorem~1]{NNS13}." Reason: Naboko, Nichols and Stolz quote this theorem from B. Simon, *Cyclic vectors in the Anderson model*, Rev. Math. Phys. 6 (1994); [CP1] gives the credit to Simon, too.
2. **Provenance, first paragraph.** Old: "The checks were made for an earlier version of the text with the same proofs." New: "The checks were made for earlier versions of the text with the same proofs. The present text was then read as a whole by one of the auditors, who found no gap; this is not a further independent check." Reason: this report; I am the agent that audited Theorem 1 (`AUDIT4.md`) and Section 10 (`AUDIT6.md`).
3. **GATE comments** (not visible in the PDF). They can be removed: lines 50 and 190 (number and wording of Theorem A: right), 179 and 1163 (titles and content of the companions: right), 923 and 1140 (audit of Section 10: final), 1135 (this report). Line 1 is a true statement and may stay. If [CP1] is changed again, the numbers "Theorem 5(iii)" and "Proposition 6" have to be compared once more.

**Optional**

4. **Lemma 5, end of Step 5, measurability.** Old: "The event that a site $x$ is the centre of a $\gamma$-good mode is the translate by $x$ of the event for $x=0$." New: "The event that the site $0$ is the centre of a $\gamma$-good mode is measurable, because it says that the largest atom of $\mu_0$ is at least $1-\gamma$, and $V\mapsto\mu_0$ is weakly continuous. The event for a site $x$ is its translate by $x$." And add to "density": "(along the cubes $\{|x|\le N\}$)".
5. **Section 2.1, null sets.** After "Let $Q(x,y)=\dots$ and $\mu_1<\mu$." add: "(It is enough to do this for a sequence of numbers $\mu_1$ that tends to $\mu$.)" Reason: (P3) is claimed almost surely for all $\mu_1<\mu$ at once.
6. **After Theorem A.** Add: "By \cite[Theorem~3(i)]{CP1} one can take $\tau_r=d(4r+5)+1$; the proof of that theorem is different, and the proof of Theorem~5 there does not use it." Reason: the reader learns that the only input without an independent check has two proofs in the companion paper. (Both proofs were audited and neither was reconstructed, so this is a remark, not a new check.)
7. **Section 10.1, numbers.** After "for at least $3\cdot10^4$ modes for every value of $\eps$" add: "(modes near the ends of the intervals were not counted)". Reason: `code/check6_rarity.py` leaves out 100 sites at each end.
8. **Section 1.3, [BGR24].** "\cite[Theorem~1.2]{BGR24}" → "\cite[Theorem~1.2 and Corollary~1.5]{BGR24}". Reason: Theorem 1.2 is about the tori, the almost-periodic solutions are in the corollary.

**Added at 16:32 UTC (sent to the coordinator)**

9. **Third companion paper.** `papers/p218-almost-periodic-solutions-positive-density.tex` is there since 16:22 UTC, and [CP2] (version of 16:26) cites it as [CP3]. If it is released, the amplitude paper has to name it: (a) Section 1.1, end of the last paragraph, add "In a third companion paper \cite{CP3} the method of \cite{CP2} is extended, and for small $|\eps|$ a set of modes of positive density is excited; these tori are not of full dimension either."; (b) Section 1.3, "apart from \cite{CP2}, found none" → "apart from the companion papers \cite{CP2,CP3}, found none", and "part (ii) is also proved in \cite{CP2}" → "part (ii) is also proved in \cite{CP2} and \cite{CP3}"; (c) bibliography, entry [CP3]. I read only the introduction and the section Provenance of that paper, not its proofs.
10. **Provenance, Theorem A** (follows from change 6). Old: "Its proof was audited twice, but there is no independent proof of it, and none is planned." New: "Its proof was audited twice, but there was no independent reconstruction, and none is planned. (The other proof mentioned after Theorem~A comes from an agent that had audited the first one.)" Reason: agrees with the section Provenance of [CP1].

No change of a statement, of a constant or of a proof is needed.

## 7. What I could not check

- Theorem A. I compared the quotation only. I have not audited its proof in [CP1].
- The proofs of [CP2] and [CP3]. The paper describes these results but does not use them.
- FSW86 after its second page, CLZZ26 after its second page, GSW23 and GSW26 beyond abstract or first pages, the full text of Wa26. The paper has the right reservations for the first four.
- That no paper with almost-periodic solutions for eps != 0 exists. The searches in `AUDIT4.md` and `AUDIT6.md` found none except [CP2].

## 8. Verdict

**Final version, 16:37 UTC (`a1f51a8a...`): VALID**, conditional on Theorem A, which is quoted from [CP1] and was not audited here. All fixes are entered. No error and no gap is known to me. The text may be printed as it is.

(Version of 16:09 UTC, `cb08af3a...`: VALID WITH MINOR FIXES, conditional on Theorem A; changes 1 to 3 were needed, the others were optional.)
