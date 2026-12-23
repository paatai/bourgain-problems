# Builds Section 11 of AUDIT.md from fixes.json and appends it to the first 41995 bytes (Sections 1-10, unchanged).
import json, subprocess, hashlib
base = "/agent/repos/bourgain-problems/source/hunt-2026-12-20/targets/scout-dispersive/P301/"
F = {n: (o, w) for n, o, w in json.load(open(base + "audit/paper/fixes.json"))}
now = subprocess.run(["date", "-u", "+%H:%M"], capture_output=True, text=True).stdout.strip()
def tex(s): return "```tex\n" + s.strip("\n") + "\n```\n"
def onw(n): return "Old:\n\n" + tex(F[n][0]) + "\nNew:\n\n" + tex(F[n][1])
sheet_new = open(base + "audit/paper/sheet_new.txt").read().strip()

T = f"""
---

## 11. Final paper (22 December 2026, {now} UTC)

By the same AI referee. No human has checked the paper or this section. I read `papers/p301-schroedinger-observability-rough-potentials.tex`, version of 13:21:14 UTC, SHA-256
`40c59463ef7b1f47ebb3de4b99ca77ff750a2397fa0f6bc37a3eb6140b7fc9f8`, twice completely and Sections 2 to 7 a third time, and I recomputed every formula. The PDF (14 pages, SHA-256
`dc555ac874f90987a47822a32246698a4979c41e60e52cb1b966cbe89087593b`) is the compiled file. Numbers of theorems and formulas are those of the PDF, abbreviations like [BGSZ26] those of the paper.

**Verdict: VALID WITH MINOR FIXES.** No step of a proof has to be changed.

- **Theorems 1 and 5** (main proof, Sections 2 to 6, uniform constant): **VALID**.
- **Theorem 2** (closed set E, d ≥ 3): **VALID**.
- **Theorem 3** (unbounded potentials, more general observation sets): **VALID as a conditional statement**. The condition is [BZ25, Theorem 2.1], which is not refereed.
- **Section 9** is an outline of the proof that I audited in Sections 3 and 10 of this report, and it agrees with it.

Five corrections are required. They concern credit, wording and one interval in a quotation. The most important one is fix 1: Section 1.3 calls a method new that [BGSZ26] used for eigenfunctions in
the proof of its Theorem 8.1. I had not seen this before: my earlier sections mention only the formula (8.1) of that paper, not the method of its proof.

### Line by line

| Place | Result | What I checked |
|---|---|---|
| Lemma 4 | OK | (a) The average over z gives a constant C(d,s). (b), (c) The projection to frequencies in Λ and the truncation V_M (kernel J ≥ 0 with integral 1) are averages of translates of V, so B does not grow. (2.4) follows from the L¹ and the L^∞ bound. (d) Kolmogorov and Riesz |
| Theorem 5 implies Theorem 1; rank 0 | OK | C depends on ω only through the radius of a ball. Rank 0 is an exact formula |
| Lemma 6 | OK | [BD15, Theorem 2.4] is quoted for the right torus, with the right endpoint p_d and with the loss N^ε. Galilean shift; transfer to `H_0^Λ` by (2.2) |
| Lemma 7, cut-offs | OK | The constants depend on V only through B. (2.7) is exact |
| Lemma 8 | OK | See point 3 |
| Lemma 9 | OK | Gram matrix, path argument, all exponents: κ = d(2d+1)+1, a_d = (c+1)(d−1)+2c+d+3. a_d and m_d depend only on d. The argument also excludes infinite clusters |
| Lemma 10 | OK | See point 1 |
| Proposition 11 | OK | A cluster that meets the shell Z contains a point of length at least N/2, and N/2 > N^{{1/2}} = M^{{a_d}}, so it has lower rank. The change to the lattice `Λ_Ω`, to the averaged potential and to the restricted graph is right. C_1 = 8C_0, and N_0 is uniform |
| Lemma 12 | OK | The commutators sum up to `C_2 4^(-K)`; C_2 is uniform |
| Lemma 13 | OK | See point 5 |
| Lemma 14 | OK | Finite dimension by Proposition 11 and Lemma 12 for the time T'; invariance under the flow; an eigenfunction that vanishes on the open set where b ≠ 0 |
| Section 6, Case 1 | OK | Truncated at ℓ_j, the potential V_j has all its frequencies in Λ', which has lower rank. So the induction hypothesis applies on every coset of Λ' |
| Section 6, Case 2 | OK | Finitely many cosets up to vectors orthogonal to Λ; weak limit; u = 0 by Lemma 14; finite rank of `χ_0(4^(-K) H_0^Λ)`; first j → ∞, then K → ∞ |
| Section 7 (Theorem 2) | OK | (F1), (F2), measure, fractional seminorm, perimeter, the covering (7.1), both cases of α, the remark at the end |
| Lemmas 15, 16, Theorem 3 | OK (conditional) | Exponents, θ_2 < 1, hypotheses (a) and (b) of the quoted theorem. The shorter proof of case (ii) is right: the first part of the bound for h_n is small in L¹ in time and is treated with `sup_t ‖u(t)‖ ≤ C‖u‖_{{X^b}}`, the second with Lemma 16 |
| Section 9 | OK (outline) | [AM14] Lemma 26, Remark 28, Proposition 29 are the journal numbers; [BDL24, Theorem 3.8] is right |

### The points named in the assignment

1. *Normal form, (3.3) and (3.4).* Right for every M ≥ 1. For different clusters at distance at most M the values of |n|² differ by more than M^d. So `‖S‖ ≤ M^(-d) (3M)^(d/2) B`, and `[H_0,S] = W − D`
   holds exactly. Integration in t gives the factor 2+2TB. In (3.4) the entries of b² at distance more than M give `T M^(-1) ‖b²‖_*`, the other entries give `(2+2TB) M^(-d) ‖b²‖_*`.
2. *Uniformity in V.* Right. V enters every constant only through B, and B is bounded by the L^∞ norm and the W^{{s,1}} seminorm (Lemma 4(a)). The class is closed under everything that the proof does with V:
   averages over sublattices, truncation, translation, limits. The constants depend on d, s, b, T, B, not on Λ, n_0, V, u_0. N_0, C_1 and C_2 are fixed before the contradiction argument of Section 6 begins.
3. *Truncation.* M = N^δ with δ = 1/(2a_d). The part of the solution in the shell has Strichartz norm at most `C N^ε (1+TB) ‖u_0‖`, the rest is `O(N^(-2))` in L². Hölder with 1/2 = 1/(d+2) + 1/p_d and (2.4)
   give the operator norm error `C (N^ε M^(-s/(d+2)) + N^(-2)) = C (N^(-ε) + N^(-2))` for ε = δs/(2(d+2)). Right.
4. *Induction hypothesis.* It is assumed for all primitive Λ of rank r' < r, all cosets, all V in 𝒱_B(Λ), all T and all B, with one constant for each triple (r',T,B). It is used with the same T and B in
   Proposition 11 and in Case 1, and with shorter times in Lemma 14. There are no lower-dimensional tori in this proof: all functions stay on T^d, in the spaces `L²_{{n_0+Λ}}`, and the observation function b
   (smooth, not zero) is the same in the whole induction. So ω is never projected, and the difference between Λ and P_ΛZ^d (audit step 9) is not a difficulty here; it enters only in Case 2, where it is treated.
5. *Unique continuation.* Lemma 13 is the classical theorem for φ in H² with |Δφ| ≤ c_0|φ|. The paper proves it (Carleman estimate with the weight e^(2τ/|x|)), so nothing is quoted. It is used only for
   eigenfunctions of −Δ+V with V real and bounded. The proof is right, also for d = 1.
6. *Theorem 2.* Right, see the table. For V = 1_E itself the estimate already follows from the criterion [BZ25, Theorem 1.8]; the paper says this only at the end of Section 7, see fix 7.
7. *Theorem 3.* That it is conditional is said in the heading of the theorem, in the sentence before it, in the abstract and in the title of Section 8.
8. *Quotations, credit, "as far as we know".* The quotations are verbatim and the theorem numbers are right, except for the interval in fix 4. "As far as we know" occurs five times. Four are right: Theorem 1 is new
   for d ≥ 4 (twice), the case of all bounded V is open, the uniform integrability for eigenfunctions is open. The fifth, on the method, is wrong, see fix 1.

### Required fixes

**Fix 1 (Section 1.3, "The method"; credit).** [BGSZ26], proof of Theorem 8.1 for d ≥ 3 (pp. 22-23, formula (8.2)): the frequencies of an eigenfunction lie on a sphere of radius ρ. The clusters have distance more
than N = C_n ρ^(2/(n+2)!). The density g is split into P_N g and (1−P_N)g. The first part couples only points of the same cluster and is treated by induction on the dimension, with a constant that depends on g only
through its norm. For the second part Hölder and the decoupling theorem of Bourgain and Demeter lose N^(ε/2), and the smoothness of g gains N^(−ε). These are the steps (1) and (2) of Section 1.5 of the paper, for
eigenfunctions instead of the evolution equation. So only the use for a rough potential in the equation can be called new. The abstract claims nothing new about the method and can stay.

{onw("1")}
**Fix 2 (abstract).** For d ≤ 2 the sentence is false: every bounded function of x is then a function of at most two variables and belongs to the algebra of Burq and Zhu.

{onw("2")}
**Fix 3 (Provenance, two places).** The text describes the state before this check.

{onw("3a")}
{onw("3b")}
**Fix 4 (Section 8, quotation of [BZ25, Theorem 2.1]).** Burq and Zhu assume in (1.6) that the support of χ is contained in (−π,π) × T^d. For a measurable set whose closure reaches t = ±π this is not satisfied. The proof
of Theorem 3 uses only sets in (−3,3) × T^d.

{onw("4")}
**Fix 5 (Section 1.2, definition of 𝒜 and [BZ25, Theorem 1.2]).** A locally Riemann integrable function of (t,x) need not be bounded in t, so it need not be in L^∞. And V does not depend on t in [BZ25].

{onw("5a")}
{onw("5b")}
### Optional fixes

Fixes 6 to 8 concern credit, and I recommend them. Fixes 9 to 12 only make the reading easier.

**Fix 6 (abstract).** The introduction says this under "A shorter way"; a reader of the abstract alone does not see it.

{onw("6")}
**Fix 7 (Section 1.2, after Theorem 2).**

{onw("7")}
**Fix 8 (Section 1.1).** [BZ12], introduction: "The methods of this paper can be extended to the case of V ∈ C⁰(T²) by first showing that the constant in the high frequency estimate (3.1) is independent of V for V in a
bounded subset of L^∞ and then using approximation and a perturbation argument." Fix 1 refers to this remark.

{onw("8")}
**Fix 9 (Section 8, after the first sentence).** The letters b and θ change their meaning.

{onw("9")}
**Fix 10 (end of the proof of Lemma 10).** The proof treats f in the domain of H_0.

{onw("10")}
**Fix 11 (proof of Lemma 10, domain of H_0).** The reason was missing.

{onw("11")}
**Fix 12 (before Theorem 3).** Burq and Zhu assume that −Δ+V is essentially self-adjoint on C^∞. For d ≥ 2 or r ≥ 2 this is true by the theorem of Kato and Rellich, and the closure is the form sum. Only for d = 1 and
3/2 < r < 2 can V fail to be in L².

{onw("12")}
I tested all fixes on a copy outside the repository: every old text occurs exactly once, and the file compiles without warnings. With the required fixes alone, and also with all fixes, the paper has 15 pages. The same
texts are in `audit/paper/fixes.json`.

### Texts for the sheet

**SHEET-PAPER.md** (SHA-256 `6fd9fe7320c7cf79f3815cb26dc6466626d14fb3de95fd9780e1a063a5d06e61`) is right except for the two sentences on the audit, which are out of date, and the number of pages.

- Old: "The proof described above passed a hostile audit by another AI agent. Of the main proof the auditor checked only three lemmas; the other steps were checked by the AI agents that read it and wrote it up."
  New: "The proof described above is outlined in Section~9 of the paper. Both proofs passed a hostile audit by another AI agent."
- Old: "(14 pages, 2026, …)". New: the number of pages of the final version (15 with the fixes above).
- Optional. "Quotes only the Strichartz estimate" is a little too strong, because standard theorems are quoted too. The paper itself says "the only theorem on dispersive equations that we use".

The whole corrected paragraph (it compiles in the sheet):

{tex(sheet_new)}
**The writer's proposal** ("A second proof, found in the blind reconstruction, is the main proof of the paper ..."). I had only these words, not the whole text. They are right in content. But "second proof" is misleading:
in the paper "A second proof of the estimate (outline)" is the title of Section 9, and that is the other proof, the one through Anantharaman and Macià. Write "Another proof, found in the blind reconstruction, is the
main proof of the paper". The paragraph above already says the same, so only one of the two texts should go on the sheet. I recommend the paragraph above.

**The sheet itself** (`problem.tex`, section "Our progress") needs no other change. It does not claim a new method, and the label "verified (passed hostile audit and blind reconstruction)" stays right.

### Computations and limits

`audit/paper/check_paper.py`, output in `check_paper.out.txt` (one core, 48 seconds): (3.3), (3.4) and the bound for S in nine cases with d = 1, 2, 3; the largest quotients of left and right side are 0.035, 0.011 and 0.119,
and `[H_0,S] = W − D` holds up to 10⁻¹⁴. For d = 2 the clusters of rank 2 lie in |n| ≤ 5.4, 20.8, 67.2 for M = 2, 3, 4. (2.7) holds up to 2·10⁻¹⁶. The exponents were checked exactly for d ≤ 8. For Λ of rank 1 in d = 2 the smallest
eigenvalue of the observability form is positive in all cases and tends to T times the mean of b² for long lattice vectors, as Case 1 predicts. `audit/paper/check_carleman.py`: the identities in the proof of Lemma 13 hold up to
10⁻¹⁵ for d = 1, 2, 3. These are tests of formulas, not proofs.

**Not checked.** Of [Bo14] I read only the abstract, and [Ja90] I could not open; the paper says the same about itself. I read the proofs of [BZ25, Theorem 2.1] and [BGSZ26, Theorem 8.1], but this was not a referee's check.
[AM14] omits the detailed proofs of its Section 4; only the outline in Section 9 depends on them. I judged the text of the paper and did not compare it line by line with BLIND.md; the other set E in BLIND.md, Part II, is not
used in the paper, and I did not check it. The search on arXiv finds only part of the literature, so "as far as we know" is all that can be said about Theorem 1.
"""
p = base + "AUDIT.md"
old = open(p, "rb").read()[:41995]
assert hashlib.sha256(old).hexdigest() == "903eb51fe66df9d0666f476c08f0bd489563832e800ba258d577fcd3b776efe8"
open(p, "wb").write(old + T.encode())
print("written", len(old + T.encode()), "bytes at", now, "UTC")
