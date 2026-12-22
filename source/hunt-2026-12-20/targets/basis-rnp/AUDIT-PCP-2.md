# AUDIT-PCP-2: hostile audit of PCP-PARTIAL-2.md

22 December 2026, 15:44–16:35 UTC. Auditor: an AI worker who had not worked on P003 before. One core, no git.

**Audited file:** `PCP-PARTIAL-2.md`, sha256 `950f9df66a778b4fe178fcbf591572c10f616cebd6cd1adba82e4b9585dc9805`, 152 lines. Frozen copy: `audit-PCP-2/PCP-PARTIAL-2.frozen-950f9df6.md`. The file did not change during the audit.

## 0. Result

1. **Verdict: VALID WITH MINOR FIXES.** Lemma H, Theorem Q, Theorem Q' and Corollary (a)–(c) are right as stated, for real and complex scalars, with the stated constants. The fixes are credits and a few added words (Section 6).
2. **The second proof (`audit-PCP/P2-local-basis-property.md`) is right too.** It is the same proof with other details. It is not an independent confirmation.
3. **Novelty:** Theorem Q is Lemma H plus Proposition 5 of Girardi and Johnson (1995). I found Lemma H nowhere. The nearest result is Szarek (Acta Math. 1987), Proposition 5.5 and Corollary 5.6. No text of the project mentions it.
4. **Label:** "audit only". **Sentence S3:** accepted with corrected credits (Section 7).
5. **New, and not part of the audited text:** Lemma H gives more than the author claims. With a compactness argument it shows that *every* Banach space has the property (**-K) of Girardi and Johnson with an absolute K. With their Corollary 4 it follows that every Banach space that fails the CCP has a subspace with a Schauder basis that fails the CCP. They call this open. This is my own observation, checked only by me (Section 8 and `audit-PCP-2/NOTE-CCP.md`). It needs another auditor.

## 1. The claim as stated

- **Theorem Q.** Let every finite-dimensional subspace of X C-embed in every finite-codimensional subspace of X. If X fails the PCP, then X has a subspace with a Schauder basis (basis constant ≤ 2+8000C) that fails the PCP.
- **Theorem Q'.** The same conclusion without this hypothesis, if the number of elements of the k-null families at y has a bound n(y,k) that does not depend on the weak neighbourhood of y.
- **Corollary.** Let X fail the PCP. The conclusion holds if (a) X does not have finite cotype, or (b) X contains C-copies of ℓ_p^n(F) for all n and all finite-dimensional F ⊂ X, or (c) X is isomorphic to a subspace of L_1(μ).
- **Lemma H.** Let F ⊂ X have dimension D, let X_0 have finite codimension with ‖x‖ ≤ 2‖x+z‖ (x ∈ F, z ∈ X_0), and let j_i : F → X_0 be C-embeddings such that (j_iF) is a decomposition with constant 2. Then F+G has a basis with constant ≤ 2000C for some finite-dimensional G ⊂ X_0 with F ∩ G = {0}.

## 2. Does it answer the question of the sheet?

No, and the text says so. The sheet asks about the RNP and the PCP. The PCP question stays open in general. The text gives a sufficient condition that contains the known cases "no finite cotype" and "subspace of L_1".

## 3. Step-by-step check

| No. | Step | Result |
|---|---|---|
| 1 | The definition of the PCP by small weakly open sets is equivalent to the usual one | OK. The weak topology is regular, so the sets V_n exist |
| 2 | Remark after Lemma H: the maps j_i exist | OK. The functionals must be taken in B_{X*} (not said) |
| 3 | Claim 1, bound ‖x_r‖ ≤ 4ν_s(x) | OK. (ii) is used with zeros at the indices outside s |
| 4 | Claim 1, Ramsey, (2.1) | OK. m is fixed before the subsequence is chosen (m = 2^h−1, and h depends on D only). So one application for 2m-tuples is enough. No subsequence that is good for all m is needed. \|ν_s−ν_{s'}\| ≤ max‖x_r‖/16 ≤ ν_s/4 |
| 5 | (N1) | OK: ‖i_l x‖ ≥ ½‖j_{2l−1}x‖ |
| 6 | (N3) | OK, even with 5/4. The remaining places are filled with larger indices and zero vectors |
| 7 | (N2) | OK. The largest index of place l is lL+P < (l+1)L. The average telescopes. (5/4)(5/4+8Cm/P) → 25/16 < 2 |
| 8 | (N4), (N5) | OK. (N4) is for *real* multipliers. All multipliers that occur (θ_I, q_{ji}, c_j, ±1) are real, so complex scalars are fine |
| 9 | (2.2)–(2.4), chain | OK. If t = odd·2^{−g}, the chain has exactly the levels 0,…,g−1. The bounds for c_j and q_{ji} are attained (exact check, Section 5) |
| 10 | (2.5), F ∩ G = {0} | OK: ‖u‖ ≤ 2‖g‖, ‖v‖ ≤ 3‖g‖, ‖g‖ ≤ 3‖x+g‖, so 2+15 = 17 and 2·17 = 34 |
| 11 | (A), a'_0 | OK: ½·3.42·4 = 6.84 ≤ 7 |
| 12 | (A), N(b'), the diagonals | OK. The places are ordered by level first, so I_{j−d} → I_j and I_{j+d} → I_j are increasing. (N3) speaks about sums over l_1 < … < l_p. So the zeros in the gaps do no harm. One diagonal costs 2·4·2^{−d/2}/2; the sum is 2+19.36 ≤ 22 |
| 13 | (A), the terms c_j a_0 | OK: 3.42C ≤ 4C |
| 14 | (A), ℋ(b'), (2.6) | OK. The weights give 2^{d/4} against 2^{−d/2}: ½(5.29+1.47) ≤ 3.4. The a_0-part is ≤ 0.93·\|a_0\| ≤ D^{1/2}‖a_0‖ |
| 15 | (A), sum | OK: 2+4C, 29 and 5 are all ≤ 29C |
| 16 | (B), first part | OK: 6C2^{−h/2}·3D2^{h/4} = 18CD2^{−h/4} |
| 17 | (B), ℋ-part | OK. The coordinates of 1_J v are those of 1_J a or 0. Two uses of (2.6) give 10 |
| 18 | Order of the choices | OK: D → h (2^{h/4} ≥ D) → m → subsequence and i_I → H_1 → X_1 → U on ℓ_2^{mD}. The estimates (A) and (B) contain neither m nor U. h enters only through 2^{h/4} ≥ D |
| 19 | Constant | OK: 34·57C = 1938C < 2000C |
| 20 | (N), k-null families | OK (weak* compactness of (B_{X*})^k) |
| 21 | Section 3, construction | OK. F and G lie in X', so E_{n+1} ⊂ X'. F ≠ {0} |
| 22 | Section 3, Schauder basis | OK: ‖w_0+…+w_{p−1}‖ ≤ 2‖x‖, ‖w_p‖ ≤ 4‖x‖, so 2+4·2000C |
| 23 | Section 3, Y fails the PCP | OK. The f_i ∈ B_{Y*} are extended to X; \|f_i(w')\| < 1/k+ε_{n+1} < η; ‖w'‖ ≥ δ/4. Only the points x_t in Y are used |
| 24 | Theorem Q', compactness | OK. The dimensions lie in {1,…,n_0}, so infinitely many F_i have the same dimension and mutual distance < 2 |
| 25 | Theorem Q', hypotheses of Lemma H | OK: F_{i(r)} ⊂ X'_{i(r)−1} ⊂ X'_{i(0)}, C = 2 |
| 26 | Corollary (a), real | OK, C = 4 |
| 27 | Corollary (a), complex | OK, but the text needs two more lines. See M3 in Section 6 |
| 28 | Corollary (b) | OK. hD equations, m > hD unknowns, ‖(t_i x)_i‖ = ‖x‖ |
| 29 | Corollary (c) | OK. The hypothesis of Theorem Q is invariant under isomorphisms, with another C. This is enough, because C is arbitrary |

**Does Lemma H prove too much? Tests against known results.** I found no conflict.

1. *Szarek 1987.* His space Z (Proposition 4.1) has no local basis structure, and neither has X ⊕ B for his X and every B of cotype 2 (Proposition 1.5). By Lemma H the finite-dimensional subspaces of these spaces do not embed uniformly in the finite-codimensional subspaces. This is so. In Z the subspaces of a fixed dimension are 2-Euclidean far out (p. 90), and the summands Y_{q_k} are not uniformly Euclidean. They have bounded type-2 constants, so a B of cotype 2 does not contain them uniformly (Kwapień).
2. *Reinov 1988, Lemma 4.* For Szarek's n-dimensional spaces Y = Y_q^n and every E: bc(Y ⊕_2 E) ≥ β[T_2(Y)C_2^n(E)]^{−1/2} n^{½(½−1/q)}, where C_2^n(E) is the largest cotype-2 constant of a subspace of E of dimension ≤ n. Lemma H with X = ℓ_2(Y) gives an E ⊂ ℓ_2(Y) with bc(Y ⊕_2 E) ≤ 2000. For such E the lower bound is empty: C_2^n(E) ≤ C_2(Y), and T_2(Y)C_2(Y) ≥ γ_2(Y) ≥ (9/(20d_1))n^{1/2−1/q} by his Lemmas 1–3. So the right side is at most d_2/3 < 1, for all n and q.
3. *Mankiewicz and Tomczak-Jaegermann, Proc. AMS 117 (1993), 459–465.* There are n-dimensional spaces for which every superspace of dimension (1+γ)n has a large basis constant. If the space is to be well complemented in the superspace, a dimension of order n^{3/2} is needed (quoted there). In Lemma H F is 2-complemented in F+G, and dim(F+G) = 2^hD ≥ D^5.
4. *A false alarm.* The automatic summary of a web search says that Szarek proved that ℓ_2(X) can fail the local basis structure. This would contradict Lemma H. It is not in his paper; I looked at every place where the notion occurs.
5. *Not tested:* Mankiewicz and Nielsen, Israel J. Math. 70 (1990), 188–204 ("no large subspace has a basis"; it also has results on direct sums). I saw only the abstract. Somebody with access should compare it with Lemma H.

Lemma H says nothing on the approximation property of X.

## 4. The second proof, `P2-local-basis-property.md`

I wrote down my verdict on Lemma H (15:49 UTC, `LEMMA-H-VERDICT-before-reading-P2.md`) before I opened this file.

**It is right.** Checked: Step 1 (i)–(iv), with 4+6+6 = 16 in (iv); Step 3, 7C+6; Step 4, where both parts are ≤ 1.2; the constant 16(7C+9).

**It is the same proof up to details.** Both use F-valued functions on dyadic intervals, the given copy of F as the constant functions, Haar coefficients in differences of a Ramsey subsequence of copies of F, a weighted Hilbert space from Dvoretzky's theorem, and the order "interval, then coordinate". The differences are small:

| | `PCP-PARTIAL-2.md` | P2 |
|---|---|---|
| Position of F | next to X_0 | inside X_0 |
| (N2) | all places at once, factor 2 | one place after the other, factor 1.001 |
| Weight of the Hilbert part | D^{−1/2} | D^{−1} |
| Condition on h | 2^{h/4} ≥ D | 2^{h/4} ≥ 10D^{3/2} |
| ℋ(1_J v) | difference of two truncations | computed directly |
| Constant | 2000C | 16(7C+9) |

P2 names the constructor's notes as the source of the idea. So there are two write-ups of one proof.

**Lemma H gives (*-K).** For a finite-codimensional Z and F ⊂ Z take for X_0 the intersection of Z with the kernels of functionals that norm F up to the factor 2. Then F ⊂ F+G ⊂ Z. So X has (*-K) with K = 2000C, and the finite-codimensional subspace is Z itself.

## 5. Computations

- `check1_exact_identities.py`: exact rational check of (2.2)–(2.4) and of the coefficients in (B) for h = 1,…,6, all t and all pairs of intervals. No violation. The bounds for c_j and q_{ji} are attained. All numerical sums in the text are right.
- `check2_basis_constant.py`: search for bad vectors by subgradient ascent. F has an Auerbach basis with basis constant D/2, and N is the ℓ_1-, ℓ_2- or ℓ_∞-sum or the Garling norm (spreading and unconditional, but not symmetric). Largest ratio |||partial sum|||/|||a|||:

| D, h | N | with Hilbert part | without |
|---|---|---|---|
| 4, 8 | ℓ_1 / ℓ_2 / ℓ_∞ / Garling | 2.39 / 1.75 / 1.60 / 2.04 | 2.68 / 2.21 / 3.94 / – |
| 8, 12 | ℓ_1 / ℓ_2 / ℓ_∞ | 2.20 / 1.74 / 1.60 | 4.00 / 4.00 / 4.61 |
| 4096, 48 | ℓ_1, one explicit vector | 2.34 | 2048 |
| 4096, 4 (h too small) | ℓ_1, the same vector | 1196 | 2048 |

  So the Hilbert part and the condition 2^{h/4} ≥ D are both needed, and the test sees it when one of them is missing. The constant 57 is far from sharp in these tests.
- The author's test (`checks-C/check_haar_lemma.py`) uses random vectors only (largest ratio 1.33). It is weaker than the search above.
- **A second derivation of the core** (`SPECIAL-CASE-lp.md`, one page): for every finite-dimensional E and 1 ≤ p ≤ ∞ there is a finite-dimensional G ⊂ ℓ_p^M(E) such that E ⊕_p G has a basis with constant ≤ 100. Here Ramsey's and Dvoretzky's theorems are not needed. I computed all formulas and constants again (`check3_special_case.py`: exact test of the formulas, no violation; search for large norms, at most 2.6). The idea is the constructor's. This case is enough for the spaces ℓ_2(X) in S3.

## 6. Fixes

- **M1 (credit).** Girardi and Johnson, Canad. Math. Bull. 38 (1995), Proposition 5: (*-K) and failure of the PCP give the subspace with a basis. So Section 3 of the text is a detailed proof of a known proposition. The case "no finite cotype" is theirs as well. (c) also follows from known results: for subspaces of L_1 the RNP and the PCP are equivalent (Bourgain and Rosenthal), so Theorem 1 of the paper applies.
- **M2 (credit).** Lemma H is a variant of constructions of Pełczyński (Studia Math. 40 (1971), 239–243), Johnson–Rosenthal–Zippin (Israel J. Math. 9 (1971), 488–506, Corollary 4.12(a), which I know only from a quotation in arXiv 2607.17388) and Szarek (Acta Math. 159 (1987), Proposition 5.5 and Corollary 5.6). Remark 4 of the text names only the first two, and without a place.
- **M3 (Corollary (a), complex scalars).** Say how the theorem of Maurey and Pisier is used. It holds for complex spaces, too. A reduction to the real case: as a real space X contains x_1,…,x_n, 2-equivalent to the real ℓ_∞^n basis. Then Σ|f(x_i)| ≤ 4 for every complex f ∈ B_{X*}. So ‖Σ t_i x_i‖ ≤ 4 max|t_i| for complex t. For the lower estimate one passes to a subset of the x_i of size ≥ n/32 (random subsets) and improves the constant with James's argument.
- **M4.** In the Remark after Lemma H and in Section 2.3 say that the norming functionals are in B_{X*}. In Claim 1 say that (ii) is used with some x_i = 0.
- **M5.** In (N4) the numbers q_l are real. For complex q_l the constant would be larger. The text says "real numbers"; a half-sentence should add that no others occur.
- **M6.** In Theorem Q' only dim span W ≤ n(y,k) is used, not the number of elements.
- **M7.** Remark 2 uses Theorem B, which is proved for real scalars. It can be sharpened: a counterexample fails (*-K) for every K.

## 7. Novelty, label and sentence

**Literature, read by me.**

- *Girardi and Johnson 1995*, published version, all pages. They prove (*-K) for spaces that contain the ℓ_∞^n uniformly and for Banach lattices.
- *Szarek 1987*, all pages (81–98). Proposition 1.3 (p. 83): local basis structure if X contains the ℓ_∞^n uniformly. Remark 4.3 (p. 90): is this so for X that contains the ℓ_q^n uniformly for some q > 2? (open there). Proposition 5.5 (p. 93): bc(Y ⊕_2 ℓ_2) ≤ ½(1+D^{1/2}) if d(Y,ℓ_2^n) ≤ D. Corollary 5.6 (p. 94): each finite-dimensional Y ⊂ X lies in some Y_1 ⊂ X with bc(Y_1) ≤ d(Y,ℓ_2^{dim Y})^{1/2}. The proof writes the identity of Y as a path of operators, with the Walsh matrix. The other coefficients live in a Hilbert space only, so the bound depends on Y. In Lemma H the Haar system replaces the Walsh system, and copies of F are added. This makes the bound absolute.
- *Lists of citing papers* (OpenAlex, Semantic Scholar), by title: Szarek 1987 (80), Girardi–Johnson (2), Pełczyński 1971 (115), Johnson–Rosenthal–Zippin 1971 (276). Nothing similar.
- *Pełczyński 1971*, p. 241, Remark 2: every n-dimensional E is 1-complemented in a space F of dimension n² with basis constant ≤ 1+n^{−1/2}. F is an abstract space. In Lemma H the larger space lies in X. This is the point of Lemma H.
- *Reinov 1988* (Mat. Zametki 43, 220–228; Russian original, all pages): spaces without local basis structure, and a space with it but without a basis. He quotes only the case of ℓ_∞^n (from Szarek).
- *Also looked at:* Pujara (thesis 1971, parts), Casazza (arXiv math/9205207), Lusky 1996 and 2003 (text extracts), López–Mena 1997, Mankiewicz–Tomczak-Jaegermann 1993 (Theorem 1, text extract) and 1994, arXiv 2612.20015, arXiv 2607.17388 (A. and P. Acuaviva, a machine search for open problems) with its public archive of 3144 records. None of them contains Lemma H or Theorem Q.

**Not seen:** Johnson–Rosenthal–Zippin in full, Pujara 1975 (Math. Japon.), Casazza's chapter in the Handbook (2001), the Memoir of Ghoussoub, Godefroy, Maurey and Schachermayer, MathSciNet. **Only the abstract:** Mankiewicz–Nielsen 1990, Ghoussoub–Maurey 1985. So "we did not find it in the literature" is the strongest statement that is justified. Specialists may regard Lemma H as a routine extension of Pełczyński's and Szarek's constructions.

**Label:** "audit only". There was one hostile audit of the final text and of the second write-up, both by me. There is no blind reconstruction.

**S3: accepted with these corrections.** The label must say what was checked. Szarek and Pełczyński must be named. It must say which part is new.

> *Audit only (AI-generated; one hostile audit by another AI worker, who also checked a second write-up of the same proof; no blind reconstruction; not checked by a human).* Let X be a real or complex Banach space, and suppose that there is a constant C such that every finite-dimensional subspace of X is C-isomorphic to a subspace of every finite-codimensional subspace of X. If X fails the PCP, then X has a closed subspace with a Schauder basis that fails the PCP. In particular, any Banach space X has the PCP if and only if every closed subspace of ℓ_2(X) with a Schauder basis has it. The new part is a lemma: such spaces have the local basis property (*-K) of Girardi and Johnson, and their Proposition 5 (1995) then gives the subspace. The proof of the lemma is a variant, with Haar functions, of constructions of Pełczyński (1971) and Szarek (1987, Proposition 5.5). We did not find the result in the literature.

"In particular" uses two more facts: ℓ_2(ℓ_2(X)) = ℓ_2(X), and the PCP passes from X to ℓ_2(X). The second is proved in `AUDIT-PCP.md`, Section 1. I checked this proof; it is right.

**One public sentence** (if there is room for only one): "If all finite-dimensional subspaces of X embed uniformly in all finite-codimensional subspaces of X, and X fails the PCP, then X has a subspace with a Schauder basis that fails the PCP (AI-generated, audit only; it rests on a theorem of Girardi and Johnson, 1995)."

**Not to be used:** "The PCP question is answered." "A new method." S3 without Girardi and Johnson.

## 8. A stronger consequence (mine, not audited)

Full proof: `audit-PCP-2/NOTE-CCP.md`, sha256 `76cb9b4b9f36b817358ac5543889eaf9e9dfb66e350f34ecee1db25c515e8918`. (Since the version `b864d254…` of 16:03 UTC: one sentence in Step C on the dimension, more literature, and Section 7.)

1. **Lemma H needs its hypothesis for the space F only.** P2, Remark 1, says the same.
2. **For a fixed dimension the hypothesis is free.** Fix n. For finite-codimensional V' let S(V') be the closure, in the compact Banach–Mazur space of dimension n, of the set of the n-dimensional subspaces of V'. These sets are not empty and directed downwards, so they have a common point. By compactness, every finite-codimensional Z contains a finite-codimensional V such that each n-dimensional F ⊂ V (1+ε)-embeds in every finite-codimensional subspace of X.
3. **Theorem R.** So every infinite-dimensional Banach space has (**-K) with an absolute constant K (2001; or 257 with the constants of P2). Girardi and Johnson write (p. 211): "We do not know any example of a space which fails the (**-K)-property for all K." There is no such space.
4. **Corollary.** By their Corollary 4 (p. 212), every Banach space that fails the CCP has a subspace with a Schauder basis that fails the CCP. This answers the CCP half of their question on p. 207: "It is open whether a space has the RNP (respectively, CCP) if every subspace with a basis has the RNP (respectively, CCP)." The RNP half is Theorem 1 of the paper.

**Why this does not settle the PCP.** In the proof for the CCP the block of step n has 2^n new vectors. This number is known before the finite-codimensional subspace is chosen. In the proof for the PCP the size of the k-null family depends on this subspace. Theorem Q' is the case where it does not. So Theorem Q' follows directly from Theorem R.

**Is it known?** I found no answer to the CCP question and no proof that every space has (**-K): web, arXiv, the lists of citing papers above, and the archive of arXiv 2607.17388. The compactness step is standard (Maurey, Milman and Tomczak-Jaegermann, *Asymptotic infinite-dimensional theory of Banach spaces*, 1995). MathSciNet and Casazza's chapter must still be checked.

**What is needed before anybody uses it:** a hostile audit by a worker who is neither the constructor nor I. Section 7 of the note lists the places to attack. A blind reconstruction is possible as well, because Theorem R can be given to a worker without its proof. The paper (line 146) and the sheet (line 99) now say that the CCP question is not treated. This would change.

## 9. Independence and files

- I had no part in the work on P003 before 15:44 UTC. I read `PCP-PARTIAL-2.md` first, then P2, `AUDIT-PCP.md` and `PCP-NOTES.md`, in this order.
- Section 8 and `NOTE-CCP.md` are my own work. My verdict does not depend on them.

| File in `audit-PCP-2/` | Content |
|---|---|
| `PCP-PARTIAL-2.frozen-950f9df6.md` | the audited text |
| `P2-local-basis-property.frozen.md` | the second proof, sha256 `2d32db30…83bdf9a3` |
| `AUDIT-PCP.frozen.md` | the audit of `PCP-PARTIAL.md`, sha256 `6f32a188…9222d002` |
| `LEMMA-H-VERDICT-before-reading-P2.md` | my verdict of 15:49 UTC |
| `check1_exact_identities.py`, `.out` | exact check |
| `check2_basis_constant.py`, `.out` | search for large basis constants (47 s) |
| `SPECIAL-CASE-lp.md` | second derivation of the core, for ℓ_p(E) |
| `check3_special_case.py`, `.out` | exact check and search for it (114 s) |
| `NOTE-CCP.md` | Section 8 with proofs |
| `refs/` | Szarek 1987, Reinov 1988, page images, lists of citing papers |

## 10. Verdict

**VALID WITH MINOR FIXES** (M1–M7).
The three most serious issues: (1) the credit to Girardi and Johnson for the step from the local property to the subspace is missing (M1); (2) the credit to Szarek is missing (M2); (3) Corollary (a) does not treat complex scalars (M3). None of them touches the proofs of Lemma H, Theorem Q or Theorem Q'.
