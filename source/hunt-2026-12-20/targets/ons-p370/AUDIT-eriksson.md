# Hostile audit: L. Eriksson, "A uniformly bounded subgaussian orthonormal system with no finite Sidon cover (Bourgain-Lewko Problem 10.4)"

- Target problem: P370 = Bourgain-Lewko Problem 10.4 (sheet problems/p370-uniformly-bounded-orthonormal-system-finite-unio).
- Audited source: AIRR.SCIENCE working paper ARR-2026-2BW50K12FP9PRBJT, version v1, dated 15 December 2026
  (deposited 2026-12-15 15:57:19 UTC), 4 pages, https://airr.science/papers/ARR-2026-2BW50K12FP9PRBJT/versions/v1/.
  **AI-DEVELOPED, UNREFEREED.** metadata.json: "Developed with OpenAI GPT-6.3 Astra under Lluis Eriksson; pre-deposit
  audit by Google Gemini 4 Neon (PASS, 0 material objections) and blind ARR-ASSESS-2.0 evaluation by Anthropic
  claude-opus-5-5"; `screening.human_signoff = False`; `verification.lean4 = not_applicable`; editorial statement
  "Public working-paper deposit authorized for this exact version; no AIRR acceptance or peer review is claimed."
  The landing page (refs/landing_v1.html) says both "Working paper — not yet screened for the AIRR collection" /
  "Not peer reviewed" and, in its verification record, "Frontier-model screening Pass · 1 models", "Lean 4 Not
  applicable". The editorial screening has not been done; only the automated one-model screening has.
- Lean files: github.com/lluiseriksson/bourgain-problems-lean, folder P370, commit 6888100d3a48 (HEAD of `main`,
  pushed 2026-12-15 23:27 UTC; P370 added in commit b4d1db03 of 2026-12-15 17:11 UTC). **AI-developed**, same author.
- Auditor: worker bc-69071bb6 (hostile auditor role from 05:58 UTC, 22 Dec 2026), following AUDIT_PROTOCOL.md.
- Files in this folder: `refs/` (downloads, not committed), `audit/rebuild.py` + `audit/rebuild.out` (independent
  exact rebuild), `audit/lean_check.sh` + `audit/lean_check.out` (Lean build and axiom audit), `LOG.md`.
- Disclosure: a repository-wide grep for "P370" that I ran printed five short lines of
  targets/strong-elton/CONSTRUCTOR2.md (its lines 66, 87, 88, 626, 631: the Lean folder "not checked by me", a
  repository grep, a 05:36 alert). Nothing else of that file was read before the verdict in Section 7 was written.

## 0. Summary

**Verdict: VALID WITH MINOR FIXES.** The fixes are editorial: one missing bibliography entry, plus three one-line
expansions of compressed arguments. No mathematical step needs repair. I found no error.

**Does it answer P370 as asked?** Yes, negatively, and in the strongest reading. The system is real, orthonormal,
bounded by A = √((s+1)/s) ≤ √2, and ψ₂ with constant A√(8/3) ≤ 4/√3. It is not a finite union of Sidon systems for
any number of pieces and any positive Sidon constants. Its finite blocks also refute the uniform finite version
(k(C, M) pieces with Sidon constants f(C, M)), with the same M and C throughout.

**Lean.** The Lean files prove a finite core only: integer and combinatorial facts about one tree and the integer
arithmetic of the final contradiction. They do not state or prove Theorem 1. There are no probability spaces or
expectations, no L² orthonormality, no ψ₂ norm, no L∞ norm, no definition of a Sidon set, and no statement about the
normalized real system. The file imports only `Init` and has no `sorry`, `axiom`, `native_decide`, `unsafe` or
`implemented_by`. It builds with Lean 4.36.0, passes `leanchecker` and `leanchecker --fresh`, and all 57 theorems
depend only on `propext`, `Classical.choice` and `Quot.sound`.

**Three most serious issues** (none is a mathematical error):

1. Status. The paper is AI-developed and unrefereed, with no human sign-off and one screening model. The analytic
   half of the proof (Section 4: filtration, independence across trees, the η-bijection, the ψ₂ bound) and the
   final Sidon contradiction are verified only by hand: by me here, and by the AIRR screening model. The Lean files
   do not reach them. For the problem bank this should read "SOLVED (claimed; unrefereed)" until a human referee
   confirms it.
2. The formal certificate is much narrower than advertised. The repository describes "Lean 4.36.0 proofs", but
   `noFiniteColoring` is only an integer surrogate (raw values in {−1, 0, 1}, a factor 2 standing in for A ≤ √2,
   seeds ranging over all of ℕ). The orthogonality lemma is a pairing identity with no summation. AIRR's own record
   says Lean is "not applicable". The shipped `verify.sh` cannot run, because `lake-manifest.json`, `proof.tex`,
   `proof.pdf` and `evidence/` are missing from the folder although the README promises them. The
   manifest-listed source files are not retrievable at the deposit's URLs.
3. Citation and credit. The paper cites "the author's manuscript *The Bourgain–Lewko partition problem for unit
   vectors has threshold one*, on Problem 10.5". That manuscript is not in the bibliography, and I did not find it
   on AIRR or arXiv on 22 Dec. It is not used in the proof. Separately, and important for this hunt: the same author
   deposited on the same day ARR-2026-7PS6KN0T34826TC6, "Three Is the Sharp Tensor Threshold for Rademacher-Sidon
   Systems (Bourgain-Lewko Note p. 1349)" (P372). Its abstract claims both statements of our own P372 claim in
   targets/rs-tensor. I did not audit it.

## 1. Claim as stated

Verbatim from the PDF, page 1. The radicals were checked on a 110 dpi rendering of the page, because `pdftotext`
garbles them.

> Theorem 1. Fix an integer s ≥ 1 and put A = √((s + 1)/s). There is a real orthonormal martingale difference
> sequence (ϕ_v), taking values in {−A, 0, A}, such that for every finitely supported complex family a,
>
> ‖∑_v a_v ϕ_v‖_{ψ2} ≤ A √(8/3) ‖a‖_2.   (2)
>
> For all integers r, m ≥ 1, every r-coloring of the indices admits a monochromatic set L of size m with
>
> ‖∑_{v∈L} ϕ_v‖_∞ ≤ A max{1, ⌈√(sr(m − 1))⌉}.   (3)
>
> In particular the sequence has no finite Sidon cover.

The paper's definitions, on the same page:

- "‖f‖_{ψ2} = inf{u > 0 : E exp(|f|²/u²) ≤ 2}".
- "A set of indices J of a bounded orthonormal system (ϕ_v) is Sidon if some γ > 0 satisfies
  ‖∑_{v∈J} a_v ϕ_v‖_∞ ≥ γ ∑_{v∈J} |a_v| (1) for every finitely supported complex family on J. We use essential
  suprema."

The paper's statement of the question: "Bourgain and Lewko [1, Problem 10.4, p. 1348] ask whether every uniformly
bounded subgaussian orthonormal system is a finite union of Sidon systems."

Source integrity:

- PDF: sha256 1bae849d3156e42b6a8505dcb047c8b33b5e3b2b36dda176b806c18151488b6b, 188104 bytes. This equals
  `paper.pdf` in the deposit's MANIFEST.sha256 and the canonical SHA-256 shown on the landing page.
- The landing page was fetched normally (HTTP 200, no anti-bot page). The original sha256 was 832a83b0…6611; the
  stored copy has one contact address removed.

## 2. Does it answer the sheet's question?

Side by side:

| Source | Text |
|---|---|
| Sheet, "Verbatim quotation" | "Is a uniformly bounded $\psi_2(C)$ OS a finite union of Sidon systems?" |
| BL arXiv TeX (main.tex l. 617, `\label{pro:Decomp}`) | "Is a uniformly bounded $\psi_2(C)$ OS a finite union of Sidon systems?" |
| BL published, Ann. Inst. Fourier 67 (2017), p. 1348 | "Problem 10.4. — Is a uniformly bounded ψ2 (C) OS a finite union of Sidon systems?" |
| Eriksson, Theorem 1 | real orthonormal MDS, values in {−A, 0, A}, (2), and no finite Sidon cover (quoted in Section 1) |

Notes on the table:

- The published PDF was fetched from aif.centre-mersenne.org on 22 Dec, sha256 54098cb3…a282. It was deleted
  afterwards because it embeds contact addresses. The text extract is kept with the two addresses removed.
- Section 10 of the published version is "Some related problems". Problem 10.4 is on printed page 1348, and 10.5
  runs onto p. 1349, as the paper says.

Bourgain-Lewko's definitions (Introduction, TeX l. 50 and l. 72-74):

- An OS is an orthonormal system "of complex-valued functions" on a probability space.
- "A uniformly bounded OS is said to be Sidon with constant γ if for all complex numbers {a_j} one has
  sup_{x∈Ω} |∑ a_j φ_j(x)| ≥ γ ∑ |a_j|".
- The ψ₂(C′) condition is ‖∑ a_j φ_j‖_{ψ₂} ≤ C′(∑|a_j|²)^{1/2}, where ‖·‖_{ψ₂} is "the Orlicz norm associated to
  the function ψ₂(x) := e^{|x|²} − 1".

Checking the theorem against each element of the question:

- **Uniformly bounded:** OK. |ϕ_v| ≤ A for every v, and A ≤ √2.
- **Orthonormal:** OK, and real-valued, which is a special case of BL's complex-valued OS. Pairwise orthogonality
  comes from the martingale-difference property, and E ϕ_v² = A²p = 1.
- **ψ₂(C):** OK, with C = A√(8/3) for all finitely supported complex a. The paper's ‖·‖_{ψ2} is exactly the
  Luxemburg norm of e^{x²} − 1 (E exp(|f|²/u²) ≤ 2 ⇔ E ψ₂(|f|/u) ≤ 1), so (2) is BL's ψ₂(C) condition verbatim.
  It is also Pisier's "β-subgaussian" condition (JFAA, Introduction: ∫ e^{|∑x_nφ_n|²/β²} ≤ e for ∑|x_n|² ≤ 1) with
  β = A√(8/3), since 2 < e.
- **"A finite union of Sidon systems":** OK. The theorem excludes every finite cover, with any number r of pieces
  and any positive constants. BL take a pointwise supremum and the paper takes an essential supremum. These agree
  here: each finite sum depends on finitely many coordinates of a countable product of finite probability spaces
  whose atoms all have positive mass, so sup = ess sup.
- **Which quantifiers matter:** OK.
  - For a finite OS the question is trivial, since a singleton is Sidon with γ = ‖φ‖∞ ≥ 1. So 10.4 means either
    (a) infinite systems, or (b) uniform control: Pisier's reading (JFAA, problem after Remark 6) is "the union of
    k(β, C) Sidon sequences with Sidon constant at most f(β, C)".
  - The paper refutes both. Reading (a) is Theorem 1. For (b), the block (r, m−1, B_m) with B_m =
    max{1, ⌈√(sr(m−1))⌉} is a finite OS with the same bound A and the same ψ₂ constant. By (3), in every r-coloring
    some color class has a subset L with |L| = m and ‖∑_L ϕ‖∞/|L| ≤ A·B_m/m → 0.
  - What must be uniform is the L∞ bound M and the ψ₂ constant C, and both are fixed (A and A√(8/3)). The number
    of pieces and the Sidon constants are arbitrary in the refutation.
- **Pisier's martingale variant:** OK, as a corollary that the paper does not state. Pisier asks: "Is this true for
  uniformly bounded martingale difference sequences normalized in L₂?". Eriksson's system is such a sequence. The
  filtration starts from F₀ = σ(all seeds). For s = 1 each seed is a fair bit, so the filtration can be taken to be
  generated by fair coins alone.

**Known text error on the sheet** (recorded in STATE.md l. 297, lit-checks/P023.md §8-9, lit/M3.md, and lit/L10.md
under P370). The "What remains" paragraph reads: "the whole problem. For characters, the analogue (Sidon sets are
finite unions of quasi-independent sets) is still open over $\mathbb{Z}$; Lewko (2026) proves it only for
bounded-torsion groups (see P023)." Two things are wrong with it:

- It is out of date if Lewko's Palomar entry of December 2026 holds (lit/L10.md, lit/M3.md).
- It does not describe the character analogue of 10.4. For characters, ψ₂ already implies Sidon (BL Introduction:
  "a ψ₂ system of characters must be Sidon"; Pisier 1978), so the character version of 10.4 is trivially yes. The
  quasi-independent decomposition is a different problem (P023).

The error sits in a side remark only. The quoted question is correct, and the paper answers the quoted question.
The sheet title also has a TeX glitch ("$\psi{}${}$_{2}$"). The sheet's "Literature verdict recorded on 5 December
2026: OPEN" and "No progress yet" predate the deposit (15 Dec).

## 3. Step-by-step check

Notation is as in the paper: s, r ≥ 1, h ≥ 0, B ≥ 1, D = rh, B² ≥ sD, p = s/(s+1) = A⁻². A "history" at a word
w of depth d is the seed together with the d strict-ancestor signs.

1. **Setup (4)-(6). OK.**
   - The vertices are the words of length 0..D over [r], each with an independent fair sign ε_w, plus one uniform
     seed Z ∈ {0, …, s} per tree.
   - S(∅) = 0, X_w = 1_{H_w} ε_w, S(wj) = S(w) + X_w e_j, and ϕ_w = A X_w.
   - H_w must be a function of the history, which holds by construction.
   - The states at depth D+1 carry no function. They are used only in Lemma 3.

2. **Lemma 2, feasibility of (5). OK.**
   - By the induction hypothesis E‖S(w)‖₂² = pd. Markov gives P(‖S(w)‖₂² ≥ B²) ≤ pd/B² = sd/((s+1)B²) ≤ 1/(s+1),
     because d ≤ D and sD ≤ B².
   - The (s+1)2^d histories are equally likely, so at most 2^d are unsafe and at least s·2^d are safe.
   - Taking the first s·2^d safe histories gives P(H_w) = s2^d/((s+1)2^d) = p exactly, with
     H_w ⊆ {‖S(w)‖₂² < B²}.
   - The order chosen is irrelevant: my rebuild uses three different admissible choices (Section 4).

3. **Lemma 2, energy identity. OK.**
   - E‖S(wj)‖² = E‖S(w)‖² + 2E[X_w S_j(w)] + E X_w².
   - The cross term vanishes because ε_w is a fair sign independent of (1_{H_w}, S(w)), which are functions of the
     history. And E X_w² = P(H_w) = p.
   - So E‖S(wj)‖² = p(d+1), including at the terminal depth D+1.

4. **Lemma 2, pointwise bound. OK.**
   - On H_w the integer vector S(w) has ‖S(w)‖₂ < B, so each |S_i(w)| ≤ B−1, and the child moves by ≤ 1 in one
     coordinate.
   - Off H_w the state is unchanged.
   - By induction ‖S(w)‖∞ ≤ B for every word and every outcome.

5. **Lemma 3. OK.**
   - Follow the coloring: w₀ = ∅ and w_{t+1} = w_t χ(w_t). This path depends on χ only, not on the outcome.
   - By the recursion (6), S_i(w_t) = ∑_{u<t, χ(w_u)=i} X_{w_u}, which is identity (7).
   - The vertices w₀..w_D give D+1 = rh+1 readings, so by pigeonhole some color reaches h+1 readings. Stop just
     after the first color to do so, at t ≤ D+1.
   - The selected set L has exactly h+1 distinct vertices (distinct depths), all of color i and all of depth ≤ D,
     so all carry functions.
   - Its X-sum is S_i(w_t), which is bounded by B for every outcome by step 4.
   - The worked example ("readings 1, 2, 2, 1, 2 select the vertices 1, 12, 1221 of color 2 … second coordinate at
     12212") is correct; rebuild.py reproduces it.

6. **§4, product, order and martingale property. OK (MINOR: compressed).**
   - There is one independent tree per admissible triple (r, h, B), with s fixed.
   - Only finitely many triples have a given r+h+B, so "increasing r+h+B, ties lexicographic" is a well-defined
     enumeration of type ω.
   - Within a tree the order is by depth, then lexicographic, so every strict ancestor precedes its descendants.
   - Take F₀ = σ(all seeds) and F_n = F₀ ∨ σ(the first n signs in the global order). Then ϕ_n is F_n-measurable,
     because H_w uses the seed and ancestor signs, all revealed earlier. And E(ϕ_n | F_{n−1}) = 0, because ε_n is
     independent of F_{n−1}.
   - Pairwise orthogonality follows, also across trees, and the squared norms are A²p = 1.
   - The paper says all this in three sentences. A referee would want the filtration written out (fix F2).

7. **§4, η-bijection. OK (MINOR: compressed).**
   - Define η_w = (2·1_{H_w} − 1) ε_w. Then η_w = ε_w on H_w and η_w = −ε_w off it, so X_w = (ε_w + η_w)/2
     pointwise.
   - Fix the seeds. On any initial segment of the order, which is ancestor-closed, the map ε ↦ η is invertible by
     forward recursion, since H_w is a function of earlier ε's that have already been recovered.
   - So η restricted to the segment is uniform on {±1}^segment for every value of the seeds, and the η-array is
     i.i.d. fair, including across trees.
   - Rebuilt exhaustively on small trees, where the bijection holds for every seed.

8. **§4, Rademacher bound. OK.**
   - For real b with ‖b‖₂ = 1 and Y = ∑ b_v ξ_v: E_ξ e^{tY} = ∏ cosh(t b_v) ≤ e^{t²/2}.
   - With G standard normal and independent, e^{3Y²/8} = E_G e^{(√3/2)GY}. By Fubini,
     E e^{3Y²/8} = E_G E_ξ e^{(√3/2)GY} ≤ E_G e^{3G²/8} = (1 − 3/4)^{−1/2} = 2.

9. **§4, complex coefficients. OK.**
   - For a = b + ic with ‖a‖ = 1: |∑ a_v ξ_v|² = ‖b‖²(∑ (b_v/‖b‖) ξ_v)² + ‖c‖²(∑ (c_v/‖c‖) ξ_v)². This is a
     convex combination, since ‖b‖² + ‖c‖² = 1.
   - Convexity of exp then gives E e^{3|∑ a ξ|²/8} ≤ 2. Zero weights are omitted, as the paper says.

10. **§4, midpoint step and scaling. OK.**
    - z ↦ e^{3|z|²/8} is convex on ℂ, and ∑ a X = (∑ a ε + ∑ a η)/2. So E e^{3|∑aX|²/8} ≤ (2 + 2)/2 = 2, using
      only the two marginal laws.
    - Hence ‖∑ a X‖_{ψ₂} ≤ √(8/3)‖a‖₂ and ‖∑ a ϕ‖_{ψ₂} ≤ A√(8/3)‖a‖₂, which is (2).
    - The infimum in the definition makes "≤ 2 at u" imply ‖·‖ ≤ u.

11. **§5, inequality (3) and the contradiction. OK (MINOR: one-line heredity).**
    - The block (r, m−1, B_m) is admissible: B_m ≥ 1 and B_m² ≥ sr(m−1) = sD. Lemma 3 and ϕ = AX give (3).
    - Suppose J₁, …, J_r cover the system and J_i is Sidon with constant γ_i > 0. Color each vertex by one J_i
      containing it, and let γ = min γ_i > 0.
    - The selected L lies inside one J_i, and the Sidon inequality on J_i applies to coefficients supported in
      L ⊆ J_i. This is the "heredity" the screening report mentions, and it is immediate from the definition.
    - So γ m ≤ ‖∑_L ϕ‖∞ ≤ A B_m, i.e. γ ≤ A B_m/m → 0 as m → ∞ with r fixed. This is a contradiction.

12. **§5, "avoid the limit". OK.**
    - Take t = 2ksr+1, h = t², B = srt. Then B² = s²r²t² ≥ s·r·t² = sD, and kAB ≤ 2kB = 2ksrt = (t−1)t < t²+1
      = h+1.
    - With k ≥ 1/γ, the Sidon inequality on the h+1 selected terms gives γ(h+1) ≤ AB, so h+1 ≤ kAB < h+1, a
      contradiction.
    - Checked exactly in 275 cases (Section 4).

13. **Side remarks. OK.**
    - A = √(1+1/s) → 1, so A ≤ M for any M > 1, as the abstract says.
    - The √m order in (3) is sharp: ‖∑_L ϕ‖∞ ≥ ‖∑_L ϕ‖₂ = √m.

14. **Use of cited results. OK, with one MINOR defect.**
    - [1] BL: the bibliographic data match Crossref (Ann. Inst. Fourier 67 (2017), no. 3, 1321-1352). "Problem
      10.4, p. 1348" matches the published PDF. "Theorems 1.2 and 1.7" are thm:CE (finite ψ₂ systems with Sidon
      constants → 0) and thm:proportional (proportional Sidon subsystems), and the sentence describes them
      correctly.
    - [2] Pisier: the data match Crossref (J. Fourier Anal. Appl. 25 (2019), no. 3, 995-1007; arXiv:1704.02969).
      "Theorem 1" is his {−1, 0, 1}-valued predictable-gate example f_n = ε_n 1_{A_{n−1}} (arXiv v5, eq. (4)).
      "The problem after Remark 6" is the 10.4 paragraph, which ends "we believe that a more involved one with
      values in {−1, 0, 1} as in (4) but with a more subtle choice of the predictable sets A_{n−1}, should yield a
      counterexample".
    - No cited theorem is used as a lemma; the proof is self-contained.
    - MINOR: the in-text citation of "the author's manuscript *The Bourgain–Lewko partition problem for unit vectors
      has threshold one*, on Problem 10.5" has no bibliography entry. I did not find it on AIRR (catalog of 22 Dec,
      2568 records) or on arXiv (title and author queries, 22 Dec). The proof does not depend on it (fix F1).

15. **Measurability and sup versus ess sup. OK (MINOR: one line).**
    - Each ϕ_v depends on finitely many coordinates of a countable product of finite spaces.
    - Every cylinder has positive measure, so for finite sums BL's pointwise sup equals the paper's essential sup
      (fix F3).

16. **Hostile probes that did not produce a gap.**
    - Does the proof need P(H_w) = p exactly? Yes, but only for the common normalization. With unequal P(H_w) the
      normalized functions would carry different weights, and the unweighted Sidon test on L would no longer
      follow from (7). The paper says this ("the exact probability in (5) lets us normalize all terms by the same
      factor").
    - Is the ψ₂ bound uniform over sums that mix trees? Yes, because both the ε and η arrays are i.i.d. over all
      vertices of all trees. Checked on products of two trees (Section 4).
    - Could the selected L be empty, or contain a terminal vertex? No: |L| = h+1 ≥ 1 and all of its depths are ≤ D.
    - Does the coloring have to be "measurable" or depend on ω? No: colorings are of indices, and the path depends
      on χ alone.
    - Is "orthonormal system" in BL required to be complete, or on [0, 1]? No: any probability space is allowed
      (TeX l. 50).

## 4. Computations rerun

All runs used python 3.12.3 and mpmath 1.3.0; outputs are saved next to the scripts.

**(a) The author's `exact.py`** (GitHub P370/exact.py, sha256 15023916…d85f, identical to `src/verify/exact.py` in
the AIRR manifest). It prints `PASS  P370 integer and exact rational tests` in 0.5 s. It checks:

- energy, sup and exact P(H_w) at every vertex, with the minimal B only, for nine (s, r, h) triples;
- full-cube Gram and permutation checks on trees with ≤ 8 vertices;
- 129 coefficient checks of the Gaussian constant;
- 280 block-parameter checks.

**(b) Independent rebuild, `audit/rebuild.py` → `audit/rebuild.out`: ALL CHECKS PASSED (44 s).** I wrote it from
the paper's text, not from `exact.py`. It uses integer and Fraction arithmetic throughout, and mpmath interval
arithmetic for the exponentials, so the printed ψ₂ bounds are rigorous enclosures.

| Check | Parameter sets (s, r, h, B) | Result |
|---|---|---|
| Feasibility of (5); P(H_w) = p exactly; H_w inside the safe set | all trees below (34 distinct, incl. non-minimal B) | holds at every vertex |
| Lemma 2: E‖S(w)‖² = p\|w\| exactly; ‖S‖∞ ≤ B, terminal depth included | same | holds |
| Exact Gram matrix = identity; E X = 0; values in {−A, 0, A}; S recomputed from X | full outcome cube: (1,2,1,2), (2,2,1,2), (1,2,1,3), (3,2,1,3), (1,3,0,1), (1,1,6,3), (1,1,6,5), (2,1,5,4), (1,1,12,4) (up to 16384 outcomes) | holds |
| Exact E[ϕ_vϕ_w] = δ_vw by pairwise enumeration | (1,2,2,2) all 496 pairs; (2,2,2,3) 496; (1,3,1,2) 820; (4,2,2,4) 496; sampled pairs on (1,2,3,3), (1,3,2,3), (1,2,4,3), (1,4,1,2) | holds |
| η-bijection for every seed; every order prefix ancestor-closed | full-cube trees | holds |
| Lemma 3 over all r^{D+1} color sequences along the path; identity (7); max over all outcomes ≤ B | all trees in parts A, B, D | holds (bound attained: max = B in most cases) |
| Lemma 3 over literally all r^{\|V\|} colorings (e.g. 128 colorings of (1,2,1,2)) | tiny trees | holds |
| Robustness: H_w = last safe rows, or a random safe subset (any choice satisfying (5)) | (1,2,1,2), (1,2,2,2), (2,2,2,3), (1,3,1,2) | Gram and Lemma 3 still hold |
| Inequality (3) on blocks (r, m−1, B_m) | s ∈ {1, 2}, r ∈ {1, 2, 3}, m ≤ 5 with r(m−1) ≤ 8 | max \|∑_L X\| ≤ B_m |
| Product of two trees: cross-tree Gram entries 0; ψ₂ on mixed sums | (1,1,3,2)×(1,2,1,2); (2,1,4,3)×(2,2,1,2) | holds |
| ψ₂: rigorous upper enclosure of E exp(3\|∑aX\|²/(8‖a‖²)) | all full-cube trees and products: all-ones, single-coordinate, 20-40 random rational real and complex a, and a numerically optimised worst real direction | every enclosure ≤ 1.5562 < 2 |
| "Avoid the limit" arithmetic: (4) and (kAB)² < (h+1)² exactly | 275 (s, r, k) cases up to s = 10⁶, k = 10⁹ | holds |
| Sidon-ratio bound A·B_m/m | s ∈ {1, 2, 5}, r ∈ {1, 2, 3, 5}, m up to 10⁸ | decreases like m^{−1/2} (e.g. s = 1, r = 2: 0.212 at m = 100, 0.0002 at m = 10⁸) |

Observations from the rebuild:

- The worst directions found have ψ₂ norm of ∑aX about 1.30-1.42, against the proved bound √(8/3) ≈ 1.633. The
  constant √(8/3) is the ψ₂ norm of a standard Gaussian, so it is the natural limit of the method.
- **Negative controls**, which show the checks are not vacuous:
  - With B² < sD, feasibility of (5) really fails. For example, (1,1,9,2) has 32 safe histories < 64 needed at
    depth 6, and (1,1,20,3) has 1894 < 2048 at depth 11.
  - A monochromatic set not chosen by the path rule (the three depth-1 vertices of (1,3,1,2)) reaches |∑X| = 3 > B
    = 2.
  - So the coloring-following selection is essential.

**(c) Lean build and axiom audit, `audit/lean_check.sh` → `audit/lean_check.out`:**

- `lake build` succeeds.
- `#print axioms` on all 57 theorems gives exactly the union {propext, Classical.choice, Quot.sound}.
- `leanchecker` and `leanchecker --fresh` both replay P370 without error.

Numerical and exhaustive checks are not proofs. They confirm the finite statements (Lemmas 2-3, exact
normalization, orthogonality, the bijection) on small parameters, and they would have caught an off-by-one in the
pigeonhole count or a wrong normalization. The general statements rest on the hand verification in Section 3.

## 5. The Lean files: exactly what they prove

Repository and provenance:

- Repository README: "Public MIT verification archive by Lluis Eriksson … Lean 4.36.0 formalizations and exact
  rational checks". It lists P370 under "Wave 3 Additions (Live on airr.science, Blind Opus 5.5 Verified, 0 UMOs)".
- Folder P370 contains only `P370.lean` (674 lines), `exact.py`, `lakefile.toml`, `lean-toolchain`
  (leanprover/lean4:v4.36.0) and `verify.sh`.
- `P370.lean` has sha256 9d621901…2cf2693, identical to `src/lean/P370.lean` in the AIRR manifest.
- The file imports only `Init`. There is no Mathlib, so there are no real numbers, measures, exponentials or norms.

Main theorems, by name in `namespace P370`, with their informal content. "Rows" index the (s+1)·2^|w| equally
likely histories, in the paper's lexicographic order.

| Theorem | Content |
|---|---|
| `mass`, `block_mass` | if 0 < B and s·\|w\| ≤ B², exactly s·2^\|w\| rows are active: the counting form of P(H_w) = p and of feasibility (Lemma 2) |
| `energy_sum` | ∑_rows ‖S(w)‖₂² = \|w\|·s·2^\|w\|: the counting form of E‖S(w)‖² = p\|w\| |
| `path_bound` | \|S_i(w)\| ≤ B along every history (Lemma 2, sup part) |
| `walk`, `pigeonhole`, `picked_sum`, `witness` | Lemma 3: for every coloring χ there are a color i and a duplicate-free list L of h+1 words of color i and length ≤ rh with \|∑_{w∈L} raw\| ≤ B for every seed z ∈ ℕ and every sign array |
| `large_block`, `obstruction`, `noFiniteColoring` | integer form of §5's "avoid the limit": for every r-coloring of all blocks, no k satisfies \|L\| ≤ 2k·max_{z,ε}\|∑_L raw\| for all monochromatic L. The factor 2 stands in for A ≤ √2 |
| `midpoint`, `recover_permute`, `permute_recover` | 2·raw = sign(ε) + sign(η), and ε ↦ η is a bijection of all sign arrays (§4, pointwise and combinatorial part) |
| `negate_at`, `orthogonal_pair` | toggling ε_v negates raw_v and fixes raw_w for \|w\| ≤ \|v\|, w ≠ v, so the two paired products cancel (the combinatorial core of orthogonality inside one tree) |
| `square_mass`, `exact_norm` | ∑_rows raw_w² = s·2^\|w\| (exact normalization E X_w² = p) |

Not formalized:

- the probability space, independence, the product of trees and the global filtration;
- expectations as integrals, and the summation over the toggling pairing that would turn `orthogonal_pair` into
  E[X_vX_w] = 0;
- orthogonality across trees and the martingale-difference property;
- ψ₂ norms, the cosh and Gaussian step, and the two convexity steps;
- L∞ and essential suprema, the definition of a Sidon set, the normalization ϕ = AX, and the statement "no finite
  Sidon cover".

So the Lean files contain neither the main theorem nor its full finite part. They contain the integer and
combinatorial core of Lemmas 2-3, the integer arithmetic of §5, and the pointwise or bijective parts of §4. Within
that scope I found no mismatch with the paper.

Hygiene:

- No `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern` or `opaque` occurs.
- The three occurrences of `decide` are the kernel-checked tactic or a Bool test, not `native_decide`.
- The `warningAsError` option is set in lakefile.toml.

Discrepancies:

- AIRR's verification record lists "Lean 4: Not applicable".
- The README promises `proof.tex`, `proof.pdf` and `evidence/` in each folder, and `verify.sh` copies
  `lake-manifest.json`, `proof.tex` and `proof.pdf`. None of these is present in P370, so `verify.sh` fails at its
  first `cp`.
- The deposit's manifest also lists `paper.tex`, `src/lean/P370.lean` and `src/verify/exact.py`. These return 404 at
  https://airr.science/papers/ARR-2026-2BW50K12FP9PRBJT/versions/v1/<path>. The two source files I could get from
  GitHub match the manifest's hashes byte for byte.

## 6. Literature check: novelty and credit

Chronology, each item fetched and read at the place cited:

- **2015/2017.** Bourgain-Lewko pose the question (arXiv:1504.05290; AIF 67 (2017), Problem 10.4, p. 1348).
- **2017-2019.** Pisier, JFAA 25 (2019), arXiv:1704.02969v5 (10 Jan 2018), problem paragraph after Remark 6
  (refs: /home/ubuntu/work/rs-tensor/pdf_1704.02969.txt l. 218-226). He restates the question as open: "They ask
  whether any such system is actually the union of k(β, C) Sidon sequences … Is this true for uniformly bounded
  martingale difference sequences normalized in L₂ ? … we believe that a more involved one with values in
  {−1, 0, 1} as in (4) but with a more subtle choice of the predictable sets A_{n−1}, should yield a counterexample."
- **Oct 2018.** Pisier, slides "Sidon sets in uniformly bounded orthonormal systems", RAFA conference, 11-14 Oct
  2018 (refs/pisier-RAFA2018-slides.pdf, sha256 2c7d4a7b…2231): "Open Question: Are subGaussian systems finite
  unions of Sidon systems ?"
- **5 Dec 2026.** The hunt's deep-status file (/home/ubuntu/work/bourgain72/targets/sidon-union/STATUS.md, l. 20 and
  62-72) records E2-Decomp as STILL OPEN after extensive searches: 35 arXiv API queries, 13 MathOverflow queries,
  12 web searches, and all 14 BL citers by title and abstract.
- **15 Dec 2026.** Eriksson's AIRR deposit, AI-developed and unrefereed.
- **21 Dec 2026.** lit/L10.md (P370): "NO CHANGE"; AIRR was not searched. lit/L09.md (l. 549, under P075) noticed
  "Eriksson's Bourgain-Lewko records, tagged P367, P370 and P372" but treated them as other questions.

My searches on 22 Dec:

- **arXiv API:** 12 queries, among them abs:"Sidon" AND abs:"orthonormal", all:"finite union of Sidon", abs:"Sidon"
  AND abs:"subgaussian", "Kaczmarz", "martingale", "Rademacher-Sidon", "union of Sidon", and "uniformly bounded" AND
  "Sidon" (output in refs/arxiv_search_22dec.txt).
  - Nothing after Pisier's 2016-2017 papers touches the question.
  - The "Sidon set systems" hits are about additive combinatorics.
- **OpenAlex:** the 14 works citing BL and the 1 work citing Pisier JFAA (refs/openalex_citers_22dec.txt; abstracts
  in refs/openalex_citer_abstracts_22dec.txt). None addresses 10.4.
  - The citers are Lewko 2026 (characters, bounded torsion), Limonova-Malykhin-Temlyakov 2024 (discretization),
    Bakas, Pisier (completely Sidon sets), Astashkin 2017 and two chapters of his 2020 monograph, a chapter of
    Talagrand's 2021 monograph, and Kashin 2024 (Gaussian maxima).
  - The two monograph chapters have no abstracts and were not read in full. This is a small residual risk; the
    bourgain72 status file had already checked all 14 citers.
- **AIRR catalog:** https://airr.science/catalog.json, 2568 records, sha256 e2fc6a54…9e39. Only
  ARR-2026-2BW50K12FP9PRBJT concerns 10.4. Matching records are extracted in refs/airr_catalog_extract_22dec.json;
  the full file was deleted because it contains contact addresses.
- **Web search** (three queries) returned only BL, Pisier's papers and his slides. One search engine's automatic
  summary claimed that "Pisier answered negatively in 2018 … two orthogonal martingale difference sequences, each
  Sidon … whose union is not Sidon". **This is a misreading and must not be propagated.**
  - Pisier's example is a union of two Sidon systems. It shows that Drury's union theorem fails, which is a positive
    instance for 10.4, not a counterexample.
  - Pisier's own paper and his October 2018 slides state 10.4 as open.

Conclusion on novelty and credit:

- As far as these searches reach, Eriksson's deposit of 15 Dec 2026 is the first claimed answer to 10.4. I found
  no earlier answer, positive or negative.
- The general direction was proposed by Pisier: {−1, 0, 1}-valued predictable gates with "a more subtle choice of
  the predictable sets". The construction realizes that suggestion. Pisier's own Theorem 1 already gates on the
  partial sum (S_n = S_{n−1} + ε_n 1_{A_{n−1}}, A_n = {|S_n| ≤ a_n}; arXiv v5, proof of Theorem 1). Eriksson's
  H_w ⊆ {‖S(w)‖₂ < B} is a vector-valued version of that gate, indexed by color histories.
- The decisive ideas appear to be new: a tree indexed by color histories that stores one partial sum per color, so
  that every coloring is followed along its own path, and a uniform seed that makes P(H_w) exactly p.
- Credit should read: L. Eriksson (with OpenAI GPT-6.3 Astra), AIRR working paper, 15 Dec 2026; unrefereed.

Related items found during the search, flagged to the coordinator and not audited here:

- (i) **P372.** ARR-2026-7PS6KN0T34826TC6 v1 (15 Dec 2026), "Three Is the Sharp Tensor Threshold for
  Rademacher-Sidon Systems (Bourgain-Lewko Note p. 1349)", same author, AI-developed (refs/p372_metadata_v1.json,
  sha256 5dfc1bc5…04c4). Its abstract: "For uniformly bounded orthonormal systems, the Rademacher--Sidon inequality
  implies the Sidon inequality for the diagonal tensor cube … We construct a real sign system for which the tensor
  square fails to be Sidon. On blocks of size 2n its square has Sidon lower constant of order n^-1/2". These are the
  two statements of the hunt's own P372 claim (targets/rs-tensor). It predates our work by about a week, so credit
  for P372 needs to be reassessed. The GitHub repository has a P372 folder.
- (ii) **P367.** ARR-2026-4X97MPCS9P9XCVZQ (15 Dec 2026, same author), "Sidon Subsystems of Size at Least (1-eps)n
  in Uniformly Bounded Subgaussian Orthonormal Systems".
- (iii) **Consequence for P371 (Problem 10.5).**
  - BL Theorem 1.5 (thm:RS, TeX l. 91-96) gives the Rademacher-Sidon inequality with γ̃ = γ̃(C) for any ψ₂(C)
    system normalized in L².
  - Apply 10.5 in X = L∞ to the unit vectors x_v = ϕ_v/A, using ‖ϕ_v‖∞ = A. The hypothesis of 10.5 then holds with
    γ = γ̃(A√(8/3))/A.
  - A partition into M(γ) pieces with lower constant β(γ) would contradict (3) on the finite block
    (M(γ), m−1, B_m) for large m.
  - So, if the paper is correct, 10.5 also has a negative answer, for this small γ. This is the implication already
    recorded in bourgain72 STATUS l. 21 and 76 ("any counterexample to 10.4 is one to 10.5"). The paper does not
    state it.

## 7. Verdict

**VALID WITH MINOR FIXES.** Every step of the proof checks out (Section 3), and the finite statements were confirmed
by an independent exact rebuild with negative controls (Section 4).

The paper answers P370 exactly as asked: Bourgain-Lewko's "uniformly bounded ψ₂(C) OS", with BL's own definitions.
The answer is negative, holds for both the infinite and the uniform-finite readings, and also covers Pisier's
martingale-difference variant.

Editorial fixes (none is needed for correctness):

- F1. Add the cited manuscript on Problem 10.5 to the bibliography, with a locator, or drop the sentence (step 14).
- F2. Write out the filtration: F₀ = σ(all seeds), then the signs in the global order. Note that every prefix of
  the order is ancestor-closed. This is what both the martingale property and the "finite initial segment"
  bijection use (steps 6-7).
- F3. Add one line each on sup = ess sup for finite sums here (BL use a pointwise sup), and on heredity of the
  Sidon inequality to subsets (steps 11 and 15).
- F4. Outside the paper (repository): make P370 match the README (`proof.tex`, `proof.pdf`, `lake-manifest.json`,
  `evidence/`), so that `verify.sh` runs. Describe the Lean file as a formalization of the finite combinatorial
  core, not of Theorem 1 (Section 5).

Recommended status for the bank: P370 "SOLVED (claimed; unrefereed, AI-developed)", negative answer, credit as in
Section 6. Upgrade it once a human referee or a published version confirms. Update the sheet's "What remains" text
in any case (Section 2).

Residual doubt: the main risk is not in the mathematics, which is short and which I checked line by line. It is
that the audit trail is entirely machine-generated or single-reviewer: the author's AI system, AI screening, and now
this audit. The strongest point a skeptic could press is the compressed treatment of the global filtration and the
η-bijection in §4. I reconstructed both in full (steps 6-7) and found them correct.

## 8. Comparison with targets/strong-elton/CONSTRUCTOR2.md

I read this file only after Section 7 was written, about 06:45 UTC on 22 Dec. Nothing above was changed because of
it, apart from the landing-page wording in the header (see Differences below). CONSTRUCTOR2 attacks P371 (BL 10.5).
Its Section 2.1 is its reading of the paper.

**Agreements.**

- Same PDF checksum (1bae849d…488b6b), same verbatim Theorem 1 (CONSTRUCTOR2 l. 68-73, my Section 1), same status
  reading (unrefereed, AI-developed).
- Correctness: CONSTRUCTOR2 checked the same steps and "found no error" (l. 75-80). This matches my steps 1-16.
  - Lemma 2: energy identity, Markov, exactly s·2^d safe histories, integrality.
  - Lemma 3.
  - §4: predictability and the martingale property; η i.i.d. by sequential conditional uniformity; the Gaussian
    trick E exp(3Y²/8) ≤ E exp(3G²/8) = 2; the two convexity steps.
  - §5: the block parameters.
- The worked example (two colors, h = 2, color readings 1, 2, 2, 1, 2, giving the words 1, 12, 1221 with sum
  S₂(12212); CONSTRUCTOR2 l. 275-276) is the one my rebuild reproduces.
- The cited manuscript on 10.5: CONSTRUCTOR2 also could not find it (searches at about 05:40 and 06:08 UTC). It adds
  that the author's repository has no P371 folder, which matches my listing (P370 and P372, no P371).
- The consequence for 10.5: CONSTRUCTOR2's Remark 2.3 is my item (iii) in Section 6 with A = √2: unit vectors
  ϕ_v/√2 and BL Theorem 1.5 give γ₀ = γ̃(√2·√(8/3))/√2. CONSTRUCTOR2 notes that BL Theorem 1.5 rests on BL
  Proposition 1.6, whose proof it did not check. I did not re-check it either, so item (iii) depends on BL Theorem
  1.5 as published.
- Before 22 Dec this repository had no mention of the paper (CONSTRUCTOR2 l. 87-88). This matches my finding that
  the hunt's literature files missed AIRR (Section 6).

**Differences (scope, not substance).**

- Lean: CONSTRUCTOR2 did not check the Lean files (l. 66, 561). Section 5 here did.
- Computations: CONSTRUCTOR2's `scripts2/verify_tree.py` tests its own tree without seeds, not the paper's seeded
  system. My `audit/rebuild.py` tests the paper's system: exact Gram matrix, exact P(H_w) = p, rigorous ψ₂
  enclosures, Lemma 3 over all colorings, negative controls. I did not read or run `scripts2/`.
- Landing page: CONSTRUCTOR2 quotes "not yet screened for the AIRR collection … Not peer reviewed". I had quoted the
  verification record ("Frontier-model screening Pass · 1 models"). Both are on the same page and do not conflict.
  The header now quotes both.
- Wording: CONSTRUCTOR2 calls the paper "AI-generated". The AI statement says "Developed with OpenAI GPT-6.3 Astra
  under Lluis Eriksson", so "AI-developed under a named human author" is more exact. Nothing depends on this.
- CONSTRUCTOR2's own Theorem 1 (10.5 negative for every γ < 1) is outside this audit. It uses a seedless version of
  the tree and a direct one-point Rademacher-Sidon bound (its Proposition 5.1).
  - I read its Lemmas 4.1, 4.3, 4.4 and Proposition 5.1 and found no error. This is a reading, not an audit.
  - If it holds, it strengthens my item (iii) from "some small γ, via BL Theorem 1.5" to "every γ < 1, without BL
    Theorem 1.5".
  - Its credit note says the construction is the paper's, and Eriksson's 10.5 manuscript may contain the result.
    This agrees with Section 6.

**Disagreements.** None, either on the mathematics of the paper or on how it answers P370 as asked.

**Post-verdict note on the bank (the verdict is unchanged).**

- Merged pull requests [#1](https://github.com/paatai/bourgain-problems/pull/1) and
  [#2](https://github.com/paatai/bourgain-problems/pull/2) (15 Dec 2026; read with read-only `gh`) added earlier
  claimed solutions of Eriksson under his name. PR #2 says the author's permission covered "these four" problems.
- Each sheet got an "Our progress" section and a green or half disk. P367 (BL 10.1) is recorded there as "full, no
  fatal gap", green.
- P370 and P372 are not covered by those pull requests. Under the same practice, P370 would be "full, no fatal gap
  (negative answer)", credited to Eriksson, once the same permission is given. This is consistent with Section 7.
  It is the maintainer's decision.
