# besicovitch-52: LIT.md (literature / novelty report)

Literature worker, project BOURGAIN72 (owner Paata Ivanisvili), 2026-12-05.

Questions examined (from the assignment):
- Q1. Is it known, i.e. stated anywhere, that a Kakeya maximal function estimate in R^4 at dimension > 3 implies that (5,2)-Besicovitch sets have positive measure, or that the 2-plane maximal operator on R^5 is bounded on some L^p?
- Q2. Has anyone claimed (5,2) after the Guth–Zahl (2018) and Katz–Zahl (2019–2021) R^4 maximal estimates?

Conventions:
- Text in quotation marks or blockquotes is verbatim from the source named. TeX is kept as it appears in arXiv e-print sources. "[...]" marks an omission.
- In TeX quotes, some displayed formulas are written inline: equation environments and labels are removed, and line breaks and paragraph breaks are joined. The words and symbols are unchanged.
- Text-layer or OCR artifacts are flagged in square brackets.
- Company names inside quotations are replaced by "[an AI research lab]" (project rule). Citation keys that contain company names are replaced by "[..]". URLs containing company names are omitted.
- Downloads and working files are in /agent/work/bes52l/ (not committed).

---

## 0. Verdict

**FOLKLORE / KNOWN IMPLICATION. The explicit (5,2) conclusion is apparently written down nowhere, and no obstruction was found.**

1. **The implication is explicitly in print, for (n,2)-sets in exactly the form needed.**
   - T. Wolff's 1999 survey, Section 2.4, display (16) (full quote in §1.2): if the R^{n-1} Kakeya maximal operator satisfies ‖f_δ^*‖_{L^q(S^{n-2})} ≲ δ^{-α}‖f‖_{L^p(R^{n-1})} with α < 1/p, "Then (n, 2)-sets have positive measure." Wolff attributes this to "The argument in [7], section 4", where [7] is Bourgain's GAFA 1991 paper.
   - For n = 5, (16) is an R^4 maximal estimate beating Wolff's own dimension-3 bound. Wolff's 1995 bound in R^4 sits exactly at the borderline α = 1/p, up to ε.
   - The same lift appears in general (d,k) form in:
     - R. Oberlin, Math. Res. Lett. 2007, Proposition "bourgainrecursive": a bound δ^{-α/p} with α < 1 and p ≥ 2 gives N^k bounded on L^p.
     - Oberlin's 2007 thesis.
     - Mattila's 2015 book, Ch. 24: Bourgain's range k > (n+1)/3 "relies on Kakeya maximal function inequalities". (5,2) is the first borderline case n = 3k−1.
     - L. Li, arXiv:2610.33734 (2026), Theorems 1.4 and 1.5. With (m,k) = (3,2), these are literally the (5,2) statement conditional on an R^4 hypothesis.
2. **The hypothesis has been available since 2017–2021.**
   - Guth–Zahl (Proc. LMS 2018) combined with Katz–Rogers (GAFA 2018) or Zahl (2018) gives (unit-weight form) dimension 3+1/40, as stated by Katz–Zahl.
   - Katz–Zahl (Rev. Mat. Iberoam. 2021) gives 3.059. The corrected arXiv v3 (Oct 2025) gives 3.049.
   - Neither paper mentions k-planes or (n,k)-sets. None of their citers (39 and 16 in Semantic Scholar) deduces anything about (n,k)-sets.
3. **No source combines the two.** Every source that states the (n,k) status after 2017 still gives Oberlin's range (1+√2)^{k-1}+k > n as the best known, so it implicitly treats (5,2) as open (§3). These are:
   - Mattila (2018)
   - Fraser–Harris–Kroon (2021)
   - Di Plinio–Parissis (2021)
   - Dhar (2023)
   - Bright–Dhar (2024)
   - Lai–Pang–Sethi–Wang (Oct 2026)
   - Bell–Fleissner-Kates–Keleti v1 (Oct 2026)
   - Li v1/v2 (Oct/Dec 2026)

   As a *stated theorem*, (5,2) is therefore apparently new. As *mathematics*, it is a short corollary of published statements: Wolff (16), or Oberlin/Li, plus the GZ+KR or KZ estimate after conversion to operator form. Hence "folklore-level".
4. **Novelty risk: a conditional all-(n,k) statement has been in print since 3 Dec 2026.** Bell–Fleissner-Kates–Keleti, arXiv:2610.37419v2: "More recently, the Kakeya maximal conjecture, together with Oberlin's arguments, implies the positive-measure conclusion for $k>1$."
   - This sentence directly follows their report that an unrefereed Oct 2026 local smoothing manuscript yields the Kakeya maximal conjecture in every dimension (§4.3).
   - So (5,2), as part of all (n,k) with k ≥ 2, is already asserted, conditionally on an unrefereed claim, in one sentence and without details.
   - Their v1 (27 Oct 2026) instead called Oberlin's range "The strongest established result".
   - Nowhere stated: that the *refereed* R^4 estimates alone already give (5,2).
5. **Other 2026 claims do not reach (5,2).** Y. Lin's Lean repository "NKBesicovitch" (Sep 2026; cited in BFK v1) claims positive measure for n < p_c^{k-1}+k with p_c ≈ 2.4812. For k = 2 this means n ≤ 4.
6. **Obstruction: none found** (§5).
   - Wolff's caution ("It may therefore be unlikely that the (n, 2)-sets problem can be solved without a full understanding of the Kakeya problem") concerns needing (16) in *every* dimension to solve *all* (n,2). It does not concern n = 5.
   - Li's "Obstruction when 2k ≤ n" is specific to his translation-removal L^2 method. In the same section he says the lifting argument still works there (his Thm 1.4).
   - Oberlin's remarks concern mixed-norm X-ray inputs being borderline.
   - No source says the GZ/KZ estimates are of the wrong form.
   - Two pieces of fine print for the proof, relevant to NOTE L2:
     - (i) The R^4 estimates are stated in unit-weight ("dual") form for direction-separated tubes. Zahl's ICM survey asserts the equivalence of the forms (at conjecture level). Hong–Liang–Shen (2026) tabulate the d = 4 estimate as an operator bound, citing Mattila §22.1. No source I read writes out the conversion for partial (dimension-d) estimates.
     - (ii) The published versions of both R^4 papers contain errors that were corrected only in arXiv revisions: Guth–Zahl v3 (Apr 2019), 3+1/28 → 3+1/40; Katz–Zahl v3 (Oct 2025), a Lemma 7.1 fix, 3.059 → 3.049 for the maximal estimate. The corrected exponents still exceed 3.

**Direct answers.**
- Q1: Yes. The implication is stated explicitly for (n,2) by Wolff (1999, §2.4), in general (d,k) form by Oberlin (2007) and Li (2026), and is implicit in Bourgain (1991) and Mattila (2015, §24.3). No source applies it to the post-2017 R^4 estimates.
- Q2: No one has claimed (5,2) on the basis of Guth–Zahl or Katz–Zahl. The only (5,2)-covering claim found is the conditional one in BFK v2 (3 Dec 2026), which goes via the unrefereed Oct 2026 claim of the full Kakeya maximal conjecture.

---

## 1. Statements of the implication (chronological)

### 1.1 J. Bourgain, Geom. Funct. Anal. 1 (1991) 147–187

Text from IHES preprint IHES/M/90/62 (July 1990). GAFA pagination is from my OCR of the journal pages.

- Remark (3.5), GAFA p. 161:
  > "The result of this section may be rephrased in the language of [Fal] by saying that there are no (4,2) “Besicovitch sets”. The case (3,2) was known and proved by various authors, using either geometric or Fourier Analysis techniques. The reader is referred to [Fal] for a survey. In [Fal2] it is claimed that (d, 2) Besicovitch sets do not exist in any dimension d. Unfortunately, the proof is incorrect and although the statement is most likely true, the problem is open in general (the case d ≥ 5 is open, to the best of the author’s knowledge)."

  [The GAFA OCR reads "gase d > 5". NOTE.md records the page-image check "d >= 5".]
- Remark (3.6), GAFA p. 161:
  > "In proving Proposition 3.3, we will rely on the K3 (p, δ) estimate (1.9) and standard Fourier transform techniques appearing in the study of Radon transforms."
- After Proposition 3.3, GAFA pp. 162–163:
  > "A direct adaptation of the previous argument yields that there are no (7,3) Besicovitch sets."
- Remark (3.24), GAFA p. 163:
  > "When studying the (d, k)-properties for larger k, it is more efficient to apply geometric dimension estimates to sets containing translates of k’-cubes, k’ > 2, rather than using a Kakeya-maximal function estimate on a (k — 1)-Radon transform in dimension d — k + 1."
- Section 4, opening, GAFA p. 163:
  > "The (d,k)-property for k > d/2 has been obtained by several authors and may be derived from the L 2-boundedness of the corresponding maximal function. In the previous section, we proved the (4,2) and the (7,3) property."

### 1.2 T. Wolff, "Recent work connected with the Kakeya problem", Prospects in Mathematics (Princeton, 1996), AMS 1999, 129–162

Also published in Wolff's *Lectures on Harmonic Analysis*, AMS University Lecture Series 29 (2003). I read the author's DVI file hosted on I. Łaba's Wolff lecture-notes page and converted it to PDF; the passage is on p. 15 of that file.

**Section 2.4, the key statement:**
> "Another classical problem is the problem of (n, 2) sets: suppose that E is a set in Rn which contains a translate of every 2-plane. Does it follow that E has positive measure? At present this is known only when n = 3 [33] or n = 4 [7]. The argument in [7], section 4 shows the following: suppose that (2) can be proved in dimension n − 1, or more precisely that a slightly weaker result can be proved, namely that for some p and q there is an estimate
>
> ∥fδ∗ ∥Lq (S n−2 ) ≲ δ −α ∥f ∥Lp (Rn−1 ) with α < p1   (16)
>
> Then (n, 2)-sets have positive measure.
> However, note that (16) would imply by Lemma 1.6 that Kakeya sets in Rn−1 have dimension ≥ n − 2. In fact if an estimate (16) is true for every n then one could answer question 1 affirmatively by an argument based on the fact that the direct product of Kakeya sets is Kakeya. It may therefore be unlikely that the (n, 2)-sets problem can be solved without a full understanding of the Kakeya problem. However, the most recent results on it are those of [1]."

Notes on this passage:
- The text layer prints the fraction 1/p as "p1" and drops sub- and superscripts. Display (16) is ‖f_δ^*‖_{L^q(S^{n−2})} ≲ δ^{−α}‖f‖_{L^p(R^{n−1})} with α < 1/p.
- Wolff's references: [7] = Bourgain GAFA 1991; [1] = "D. Alvarez, Berkeley thesis, 1997, and to appear."; [33] = Marstrand (the (3,2) case).

Supporting passages from the same survey:
- Display (2), the Kakeya maximal conjecture:
  > "Open question 2: Is there an estimate ∀ϵ > 0∃Cϵ : ∥fδ∗ ∥Ln (S n−1 ) ≤ Cϵ δ −ϵ ∥f ∥n ∀f (2)"
- Lemma 1.6:
  > "Lemma 1.6 Assume an estimate in Rn ∥fδ∗ ∥q,∞ ≤ Cδ −α ∥f ∥p,1 (7) Then Kakeya sets have dimension at least n − pα."
- After his bound (15), p = (n+2)/2:
  > "However in every dimension n ≥ 3 it is unknown whether (15) holds for any p > n+2/2 and whether dim(Kakeya) > n+2/2."

  [The fraction (n+2)/2 is flattened in the text layer.] In R^4 this open question was answered by Guth–Zahl with Katz–Rogers/Zahl, and by Katz–Zahl (§2).

**Reading.** For n = 5, (16) asks for an R^4 estimate with α < 1/p. At p = q = d, the "maximal function estimate at dimension d" has loss α = 4/d − 1 + ε, and α < 1/d iff d > 3 (for small ε). So Wolff's 1999 statement is exactly "R^4 Kakeya maximal estimate at dimension > 3 ⇒ (5,2)-sets have positive measure", provided the R^4 estimate is in operator form (see §2.5).

### 1.3 R. Oberlin, "Bounds for Kakeya-type maximal operators associated with k-planes", Math. Res. Lett. 14 (2007) 87–97 (arXiv math/0512377, Dec 2005)

- Introduction:
  > "A limiting and rescaling argument shows that if $\na^k$ is bounded for some $p < \infty$ from $L^p(\rea^d)$ to $L^1(G(d,k))$, then $(d,k)$ sets must have positive measure."
- Attribution paragraph preceding the proposition:
  > "The idea of expressing an average over a $k$-plane as the average over a $k-1$-plane of the $x$-ray transform and then ``unraveling'' the integration over $G(d,k)$ into a product integral over $\sph^{d-1}$ and $G(d-1,k-1)$ is also due to Bourgain, as he used it in Propositions 3.3 and 3.20 of \cite{bg}. There, he gave bounds for $\na^k$ with $(d,k)=(4,2)$ and $(d,k)=(7,3)$. We state a generalization of this result below, omitting a few details from the proof, as it is essentially the same as in \cite{bg}."
- Proposition (label bourgainrecursive):
  > "Suppose $k,p \geq 2$ and that a bound for $\ma^{k-1}_\delta$ on $L^p(\rea^{d-1})$ of the form $\|\ma^{k-1}_\delta f\|_{L^p(G(d-1,k-1))} \lesssim \delta^{-\frac{\alpha}{p}} \|f\|_{{L^p}(\rea^{d-1})}$ is known. Then if $\alpha \geq 1$ we have the bound $\|\ma^k_\delta f\|_{L^{p}(G(d,k))} \lesssim \delta^{-\frac{\alpha - 1}{p}}\|f\|_{L^{p}(\rea^d)}$ for $f \in L^p(\rea^d)$. If $\alpha < 1$ we have the bound $\|\na^k f\|_{L^{p}(G(d,k))} \lesssim \|f\|_{L^{p}(\rea^d)}$ for $f \in L^{p}(\rea^d)$ supported on $B(0,1)$."

With (d,k) = (5,2), this is: an L^p(R^4) Kakeya maximal bound δ^{−α/p} with α < 1 and p ≥ 2 implies N^2 is bounded on L^p(R^5), and hence (5,2)-sets have positive measure.

### 1.4 R. Oberlin, PhD thesis, "The (d,k) Kakeya problem and estimates for the X-ray transform", Univ. of Wisconsin–Madison, 2007

Text layer of the thesis PDF; superscripts are lost there, so "2k−1 + k" means 2^{k−1}+k.

- p. 3:
  > "Nonetheless, it is conjectured that (d, k) sets have positive measure when k ≥ 2, and soon after Marstrand’s work this was shown to be the case when k > d2 by Falconer [14] (the papers [15] and later [26] are erroneous)."

  [The text layer prints d/2 as "d2".]
- p. 9:
  > "It follows from Theorem 2.4 that (d, k) sets must have positive measure when 2k−1 + k > d. This range of k could be improved to match Bourgain’s original 2k−1 + k ≥ d by starting with Bourgain’s bound for M1δ , and indeed there are now even better bounds to start with, but the statements of the theorems are slightly cleaner as written."
- p. 12, the analogous borderline case (8,3):
  > "We point out that the (8, 3) estimate starts with a bound for M1δ on R6 , and the best known bound is Wolff’s. By plugging this bound into Bourgain’s original method, one may see that (8, 3) sets have full Hausdorff dimension, but not positive measure. Thus, a mixed-norm estimate was necessary for the improvement."
- p. 13:
  > "The estimates given by Theorems 1.4 and 1.5 are superior to those given by the direct use of the bush or hairbrush arguments such as [1] and [27]. In fact this would still be the case without the introduction of the mixed-norm estimate, if one were to update Bourgain’s proof with Wolff’s maximal operator bound."

(5,2) is the same borderline as (8,3): Wolff's bound in R^{d−k+1} gives exactly α = 1 at the last lift step. The pp. 9 and 12 remarks show Oberlin regarded better line-maximal bounds as direct inputs to the range.

### 1.5 P. Mattila, *Fourier Analysis and Hausdorff Dimension*, Cambridge Univ. Press, 2015

**Not read beyond the front matter.** The relevant §§22.1 and 24.3–24.4 are behind a paywall, and an online book-preview service returned rate-limit errors. Secondary evidence verbatim:
- Introduction (publisher's preview PDF, text layer):
  > "In Chapter 24 we study (n, k) Besicovitch sets; sets of measure zero containing a positive measure piece of a k-plane in every direction. Following Marstrand and Falconer we first give rather simple proofs that they do not exist if k > n/2. Then we shall present Bourgain’s proof which relies on Kakeya maximal function inequalities and extends this to k > (n [+] 1)/3, and even further with more complicated arguments which we shall only mention."

  [The text layer renders "+" as "C".]
- Table of contents (OCR): "24.3 Bourgain and the case k > (n + 1)/3 … 361"; "24.4 Further comments … 365".
- Hong–Liang–Shen (2026, §1.6) cite "\cite[(24.5)]{MR3617376}" and "\cite[Lemma~24.5 and the proof of (24.7)]{MR3617376}" for Bourgain's comparison. They cite "\cite[Section~22.1]{MR3617376}" for the equivalence of the operator and dual forms. MR3617376 is this book.

The range k > (n+1)/3 is exactly Bourgain's lift fed with Wolff's (n+2)/2 bound in dimension n−k+1. Its boundary n = 3k−1 contains (5,2), (8,3), (11,4).

### 1.6 Longhui Li, "On the positive Lebesgue measure of (n,k,t)-sets", arXiv:2610.33734 (v1 24 Oct 2026; v2 1 Dec 2026)

Quotes are from the v2 TeX source.

- Sec. 1.1:
  > "For the range $k\leq n/2$, Bourgain \cite{Bou91} improved Falconer's result to $2^{k-1}+k\geq n$. Oberlin \cite{Obe05} then gave a simple proof of Bourgain's result. Later, Oberlin \cite{Obe10} improved it to $(1+\sqrt{2})^{k-1}+k>n$, which is the best result so far."
- On the difficulty of 2k ≤ n:
  > "Thus, the case $2k\leq n$ is quite different from the case $2k>n$, and we believe this explains why there are many proofs of positive measure for $(n,k)$-sets in the range $2k>n$, while there are few results in the range $2k\leq n$."
- Immediately after that:
  > "Nevertheless, in the range $2k\leq n$, we can still obtain the following result for $\mathcal{M}^{n,k}$ with the $\epsilon$-loss Kakeya maximal estimate. The idea follows the lifting argument of Bourgain \cite{Bou91} and Oberlin \cite{Obe05}."
- Theorem 1.4 (label Kakeya-imply-(n,k,t)):
  > "Suppose $m,n,k$ are positive integers with $n-k=m$ and $k\geq 2$. Let $t>k(n-k-1)+1$. Suppose that for some $0<\epsilon<t-k(n-k-1)-1$ and some $2\leq p<\infty$, we have $\|\mathcal{M}^{m+1,1}_{\delta}(g)\|_{L^p(G(m+1,1))}\lesssim\delta^{-\epsilon/p}\|g\|_{L^p(\R^{m+1})},\;\supp g\subset B(0,1).$ Then we have $\|\mathcal{M}^{n,k}(f)\|_{L^p(\mu)}\lesssim\|f\|_{L^p(\R^n)},\;\supp f\subset B(0,1).$ where $\mu$ is a $t$-dimensional Frostman measure on $G(n,k)$."
- Theorem 1.5 (label quantitative-Kakeya-imply-sharp-(n,k,t)):
  > "Assume that the quantitative Kakeya estimate in $\R^{m+1}$ holds. Then for $k\geq 2$ and $(n,k)=(k+m,k)$, $(n,k,t)$-sets have positive measure if $t>k(n-k-1)+1$."
- Corollary:
  > "$(4,2,t)$-sets have positive measure if $t>3$."
- Remark:
  > "To obtain $L^p$-estimates for $p>n/k$, we need some methods other than the lifting argument."

Li applies these only with Wang–Zahl in R^3. Li does not spell out the Haar-measure case of Thm 1.4. Taking μ = Haar measure, so t = k(n−k), the condition on ε is ε < k−1. For (n,k) = (5,2) (m = 3) this is again "an R^4 Kakeya maximal bound δ^{−ε/p} with ε < 1 and p ≥ 2 ⇒ M^{5,2} bounded on L^p". Li's v2 text cites only Bes1928, Bou91, Cor77, Dha22, Dha23, DMObe07, Fal80, Fra22, JKR22, Mar79, Obe05, Obe07, Obe10, PP22, PS00, Rub24, WZ25. It does not cite Wolff, Guth–Zahl or Katz–Zahl.

### 1.7 Other published descriptions of the same mechanism

- **J. Bueti**, arXiv math/0609337 (2006):
  > "In the Euclidean case, Bourgain \cite{bourgain:kakeya} showed that $(n,k)$ sets have positive $n$-dimensional Lebesgue measure whenever $n \leq2^{k-1} +2$. Furthermore, Oberlin (\cite{oberlin:kplanes}, \cite{oberlin:recursive}) has generalized this result to the corresponding maximal function estimate, and improved the result for certain values of $n$ and $k$ by making use of recent advances concerning the X-ray transform (\cite{wolff:x-ray}, \cite{lt:x-ray}, \cite{kt:kakeya2})."

  ["+2" is as printed; it should be "+k".]
- **F. Di Plinio, I. Parissis**, arXiv:2107.02109 (2021):
  > "In analogy to the case $d=1$, suitable $L^p(\R^n)\to L^q(\mathrm{Gr}(d,n))$ bounds for the $(d,n)$-Kakeya operator, or for corresponding $d$-plane transforms, relate to the existence and dimension of $(d,n)$-Besicovitch sets; see \cite{Mattila}*{\S24}, \cites{Oberlin,Oberlin_thesis}"
- **M. Dhar**, arXiv:2312.02495 (Dec 2023):
  > "The argument in \cite{Bourgain1991BesicovitchTM,Oberlin2005BoundsFK} and \cite{DDL-2,dhar2022linear} both linearly project the set to one lower dimension and then use known Kakeya bounds in the lower dimensional space. The pullback of $k-1$ dimensional planes under the projection are $k$ dimensional planes."
- **P. Bright, M. Dhar**, arXiv:2412.18193 (Dec 2024):
  > "Firstly, the above bound was obtained by Bourgain assuming $n \leq 2^{k_0-2} + k_0$ using the Kakeya maximal function bounds (associated to lines); the larger range of $k_0$ was obtained by Oberlin by using better bounds for the Kakeya maximal function by Katz and Tao."
- **C. Pohoata, D. Zakharov**, arXiv:2411.13395 (Nov 2024):
  > "Oberlin \cite{Oberlin2} observed that a certain `homogeneous' strengthening of arithmetic Kakeya estimates can be iterated to obtain bounds on Lebesgue measure of $(n,d)$-Besicovitch sets and the related maximal operators."
- **G.-D. Hong, C.-W. Liang, C.-Y. Shen**, arXiv:2607.00366 (1 Jul 2026):
  > "Our Euclidean argument follows this suggestion: we reformulate the Peres--Schlag proof using Littlewood--Paley pieces and then apply Bourgain's Kakeya maximal mechanism back into the nonempty-interior problem."

  They give a table of current Kakeya maximal estimates for use in Bourgain's mechanism, including the row "4 & $(159+\sqrt{145})/56$ & Borges--Chan--Chen--Liu--Xi--Zhan". They apply only the d = 3 row (Cor. 1.7, projections in R^4) and draw no (n,k)-Besicovitch consequence.
- **G. Yi**, arXiv:2612.02710 (1 Dec 2026):
  > "The same trick has already been used in \cite{Bourgain1991,Oberlin2007}. For each $W\in\operatorname{Gr}(d,\ell+1)$, we identify $W$ with $\mathbb R^{\ell+1}$ and apply the Kakeya maximal conjecture in dimension $\ell+1$."

  Also:
  > "Since the local smoothing conjecture implies the Kakeya maximal conjecture, verification of the proposed AI-generated proof of the former would remove the conjectural assumption."

---

## 2. The R^4 inputs: exactly what is in print

### 2.1 L. Guth, J. Zahl, "Polynomial Wolff axioms and Kakeya-type estimates in R^4", Proc. LMS 117 (2018) 192–220; arXiv:1701.07045 (v3, 19 Apr 2019)

- The theorem is for tubes satisfying the polynomial Wolff axioms. From the v3 source:
  > "Theorem \ref{mainThm} does not tell us anything about the Kakeya conjecture, because we do not know whether every direction-separated set of tubes satisfies the polynomial Wolff axioms. However, we conjecture that this should be the case."

  And:
  > "If Conjecture \ref{KakeyaWolffConj} is true, then Theorem \ref{mainThm} would imply a Kakeya maximal function estimate at dimension $3+\gain$."

  Here \gain is defined as 1/40.
- Correction note in v3:
  > "\emph{Added April 9, 2019:} In a previous version of this manuscript, a variant of Theorem \ref{mainThm} was claimed with exponent $d=3+1/28$ instead of $d=3+\gain$. The previous version of the manuscript contained an error (an exponent was not propagated properly from \eqref{WolffBoundOnTubes} to \eqref{pointwiseMuBdInsideTube}). This has now been corrected."
- arXiv v3 comment:
  > "v3: An error has been corrected, which weakens the dimension of our maximal function estimate to 3 + 1/40. Previously, a bound of 3 + 1/28 was claimed."
- No published corrigendum was found. A web search found only the arXiv correction.

### 2.2 Polynomial Wolff axioms for direction-separated tubes

The references are N. Katz, K. Rogers, GAFA 28 (2018) 1706–1716, and J. Zahl, arXiv:1801.05106. As reported by Katz–Zahl (v3 source):
> "In \cite{Z} and \cite{KR}, the second author, and independently Rogers and the first author showed that collections of direction-separated tubes satisfy these requirements"

and
> "Theorem \ref{maximalFunctionEstimateBound} improves upon the earlier result of Guth-Zahl, Zahl, and Katz-Rogers \cite{GZ, Z, KR}, which established \eqref{maxmlFnBdConj} for $d=3+1/40=3.025$\footnote{Guth-Zahl \cite{GZ} originally claimed \eqref{maxmlFnBdConj} for $d=3+1/28$, but that proof contained an arithmetic error that has since been corrected; the correct bound established by that argument is $3+1/40.$}."

### 2.3 N. Katz, J. Zahl, "A Kakeya maximal function estimate in four dimensions using planebrushes", Rev. Mat. Iberoam. 37 (2021) 317–359 (online 21 Aug 2020); arXiv:1902.00989 (v1 3 Feb 2019, v2 15 Oct 2019, v3 7 Oct 2025)

- Conjecture 1 (v3 source):
  > "Let $\tubes$ be a set of $\delta$-tubes in $\RR^n$ that point in $\delta$-separated directions. Then for each $d\leq n$ and each $\eps>0$, there exists a constant $C_{\eps}$ so that [display (1), label maxmlFnBdConj:] \Big\Vert \sum_{T\in\tubes}\chi_T \Big\Vert_{d/(d-1)} \leq C_{\eps} \Big(\frac{1}{\delta}\Big)^{n/d-1+\eps}."
- Theorem 2 (arXiv HTML of v3):
  > "Let $\mathbb{T}$ be a set of $\delta$-tubes in $\mathbb{R}^{4}$ that point in $\delta$-separated directions. Then for each $\varepsilon>0$, there exists a constant $C_{\varepsilon}$ so that [...] (2), where $d=3+\frac{2195737-13925\sqrt{17665}}{6959096}\geq 3.049$. Furthermore, every Besicovitch set in $\mathbb{R}^{4}$ has Hausdorff dimension at least $3+\frac{1}{600}(\sqrt{17665}-97)\geq 3.059$."
- Interpretation given by the authors:
  > "For a given value of $n$ and $d$, the bound (1) implies that every Besicovitch set in $\mathbb{R}^{n}$ must have Hausdorff dimension at least $d$."
- Published / v2 abstract:
  > "In particular, we establish a maximal function estimate in $\mathbb{R}^4$ at dimension $3.059$."
- arXiv v3 comment:
  > "v3: thanks to Mingfeng Chen for pointing out a mistake in Lemma 7.1; this has been fixed"

  The v3 abstract states the maximal estimate at 3.049 and Hausdorff dimension 3.059. No journal corrigendum was found.

### 2.4 Later, unrefereed

Borges–Chan–Chen–Liu–Xi–Zhan: (159+√145)/56 ≈ 3.054, as tabulated by Hong–Liang–Shen, who give the citation key BCCLXZ. I did not read it, and the target's main claim should not use it.

### 2.5 The form question (NOTE L2): sources only, no new mathematics claimed

- Zahl, "A Survey of the Kakeya conjecture, 2000-2025", arXiv:2512.09397 (ICM 2026 proceedings). The conjecture is stated in unit-weight form, `\Big\Vert \sum_{\tubes}\chi_T \Big\Vert_{p}\lessapprox 1,\quad 1\leq p \leq \frac{n}{n-1}`, then in shading form, then as an operator bound. Then:
  > "Conjectures \ref{kakeyaMaxmlConjA}, \ref{kakeyaMaxmlConjA}$'$ and \ref{kakeyaMaxmlConjA}$''$ are equivalent."

  The survey also says:
  > "In \cite{Wolff1995}, Wolff proved a Kakeya maximal function estimate in $\RR^n$ at dimension $\frac{n+2}{2}$."
- Hong–Liang–Shen (2026):
  > "We remark that the maximal Kakeya inequalities in \cite{BCCLXZ,MR4521046,MR3868003,MR4201413} are formulated in the dual form of (\ref{KakeyaConj}). The equivalence of (\ref{KakeyaConj}) and its dual formulation is discussed in \cite[Section~22.1]{MR3617376}."

  Here (\ref{KakeyaConj}) is the operator bound ‖f*_δ‖_{L^p(G(d,1))} ≤ K_d(p,δ)‖f‖_{L^p(R^d)}.
- Wolff (1999), on his bound (15):
  > "This is the estimate on Lp which would follow by interpolation with the trivial ∥fδ∗ ∥∞ ≲ δ −(n−1) ∥f ∥1 if the bound (2) could be proved."

  Wolff's (16) allows any p, q (an L^p → L^q bound). Oberlin's proposition needs L^p → L^p with p ≥ 2.
- I found no source that writes out the passage from the KZ/GZ unit-weight bound for partial estimates (dimension d < n) to an operator bound of type (16). Mattila §22.1 is the cited reference and was not read. The proof worker must supply this step.

### 2.6 Neither R^4 paper mentions planes

A grep of both TeX sources for "(n,k)", "(d,k)", "k-plane" and Bourgain's (d,k) problem found nothing. Guth–Zahl mention Bourgain only for the Bourgain–Guth multilinear theorem, and "2-planes" only inside their proof.

---

## 3. Status statements after 2017: no one claims (5,2) or applies the R^4 bounds

- **K. M. Rogers**, Math. Res. Lett. 13 (2006) (background):
  > "J. Bourgain [2] proved that (4, 2)-sets have strictly positive Lebesgue measure, so that there are no, so called, Besicovitch (4, 2)-sets. Similarly, there are no Besicovitch (3, 2)-sets. T. Mitsis [9] recently claimed that (n, 2)-sets have full Hausdorff dimension when n ≥ 5, although unfortunately the argument is incomplete."
- **P. Mattila**, arXiv:1712.09199 (v2 2 Jan 2018):
  > "Wolff’s estimate $\dim B\geq 3$ is still the best known in $\mathbb{R}^{4}$."

  And:
  > "Extending earlier results of Marstrand [Ma3] ($n=3,k=2$), Falconer [F1] ($k>n/2$) and Bourgain [B1] ($2^{k-1}+k\geq n$) R. Oberlin [Ob] proved that there exist no $(n,k)$ Besicovitch sets if $(1+\sqrt{2})^{k-1}+k>n$. For other values of $k\geq 2$ their existence is unknown."
- **J. Fraser, T. Harris, N. Kroon**, arXiv:2105.11414 (2021):
  > "As far as we know the state of the art is that $(d,k)$-sets necessarily have positive Lebesgue measure when $(1+\sqrt{2})^{k-1}+k>d$, see \cite[Chapter 24]{mattila_2015} and the survey \cite{mattila_2019}."
- **M. Dhar** (2023):
  > "The main conjecture about them is that $(n,k)$-Besicovitch sets do not exist for $k\ge 2$. So far, we only know this result for $k\ge \log_2(n)$ due to a work of Bourgain~\cite{Bourgain1991BesicovitchTM}."
- **P. Bright, M. Dhar** (2024):
  > "Note that the $(n,k)$-Besicovitch set conjecture is clearly strictly stronger than the statement: every $(n,k)$-Besicovitch set $K\subset \R^n$ satisfies $\dim K = n$ (though both statements are currently unknown over $\R^n$ for small $k$)."
- **J. Fiedler**, arXiv:2508.18257 (2025):
  > "Bourgain proved that the conjecture holds for $k$ above a certain threshold \cite{bourgain1991nkbesicovitch}, and R. Oberlin achieved the same bound with a different proof that also gave more precise information about the associated maximal operator \cite{roberlin2007nkBesicovitch}."
- **C.-K. Lai, Y. Pang, R. Sethi, C. Wang**, arXiv:2610.10603 (7 Oct 2026):
  > "Currently, it is still an open problem to decide if an $(n,k)$-Besicovitch set exists for $k>1$."

  Followed by Falconer, Bourgain, and "Oberlin \cite{Oberlin2010Xray} later extended the range to $(1+\sqrt{2})^{k-1} + k > n$."
- **L. Li** (24 Oct and 1 Dec 2026): "which is the best result so far" (§1.6).
- **J. Bell, E. Fleissner-Kates, T. Keleti**, arXiv:2610.37419v1 (27 Oct 2026):
  > "The strongest established result, due to Oberlin \cite{Oberlin2010} in 2010, proves this whenever $n<k+(1+\sqrt2)^{k-1}$. More recently, Y.~Lin \cite{Lin26} has claimed a slight improvement of the constant $1+\sqrt2$."
- **Hong–Liang–Shen** (Jul 2026): tabulate the d = 4 maximal estimate for Bourgain's mechanism but say nothing about (5,2) (§1.7).

---

## 4. The 2026 conditional context

### 4.1 Claimed local smoothing manuscript

"Local smoothing for the Euclidean wave equation", manuscript dated 25 October 2026, released by an AI research lab. It is unrefereed and not on arXiv. Its release repository says parts are Lean-formalized.

- Abstract:
  > "We also prove the Kakeya and Nikodym maximal conjectures; in particular, every Euclidean Kakeya set has full Hausdorff dimension."
- Sec. 1.1:
  > "This proves the Kakeya maximal conjecture: the operator that takes f to the largest average of |f| on a unit δ-tube in each direction has norm Oε (δ −ε ) from Ln (Rn ) to Ln (S n−1 ) for every ε > 0."
- Cor. 9.1:
  > "∥Kδ f ∥Ln (S n−1 ) ≤ Cn [log(2/δ)]4/pc ∥f ∥Ln (Rn )"
- Lean scope document:
  > "The Kakeya maximal operator satisfies an $L^n$ bound with loss $\delta^{-\varepsilon}$ for every $\varepsilon>0$ at tube radii $0<\delta\le 1$."
- Release repository README:
  > "Not all have accompanying Lean formalizations."

  And:
  > "Some of the unformalized results could have issues."

As of the catalogue state of 4 Dec 2026, the manuscript is not withdrawn, and no (n,k) or k-plane result is listed in that catalogue.

### 4.2 Same-source releases of 23–24 Sep 2026 (catalogue entry 074)

- "We prove the Kakeya maximal conjecture in three dimensions." This gives nothing new for (n,k): with n − k + 1 = 3, only (k+2,k) is affected, and (4,2) was already known.
- "We prove the four-dimensional Hausdorff-dimension Kakeya conjecture: every subset of ℝ4 containing a unit line segment in every direction has Hausdorff dimension four."

The second is a set-dimension statement, not a maximal estimate. It does not feed the lift (NOTE §4: "Hausdorff-dimension-only results [...] do not suffice").

### 4.3 J. Bell, E. Fleissner-Kates, T. Keleti, arXiv:2610.37419v2 (3 Dec 2026), Sec. 1.1

This is the only source found that draws an (n,k) consequence:
> "In 2026, [an AI research lab] [..] released a proof of the $n=4$ case. Subsequently, [an AI research lab] [..] announced a proof of Sogge's local smoothing conjecture for the Euclidean wave equation for dimensions $n\geq2$, from which the Kakeya maximal conjecture, and consequently the Kakeya dimension conjecture, follow in every dimension. The Kakeya conjecture has motivated a number of related questions. One example is the Besicovitch-$(n,k)$ problem, which asks whether every subset of $\RR^n$ containing a $k$-dimensional affine subspace in every direction must have positive Lebesgue measure, for $2\leq k<n.$ In 2010, Oberlin \cite{Oberlin2010} established this conclusion whenever $n<k+(1+\sqrt{2})^{k-1}$, improving earlier work of Bourgain. More recently, the Kakeya maximal conjecture, together with Oberlin's arguments, implies the positive-measure conclusion for $k>1$."

No details are given. Nothing else in the paper returns to it.

### 4.4 Other citers of the manuscript (no (n,k) consequences drawn)

- **N. Kulkarni**, arXiv:2611.41538 (30 Nov 2026), abstract:
  > "A recent manuscript released by [an AI research lab] proves Sogge's local smoothing conjecture in all dimensions. Because local smoothing implies the Kakeya conjecture, that manuscript resolves the Kakeya conjecture in full."
- **L. Korobenko, C. Rios, E. Sawyer**, arXiv:2611.33608 (25 Nov 2026):
  > "Just recently, [an AI research lab] has announced a proof of the diagonal inequality $p=q$ in all dimensions with $L\exists\forall N$ certification [..], as well as a proof of the local smoothing conjecture in all dimensions, with a Lean formalization, which is stated there to imply the Kakeya conjecture and Stein's restriction conjecture [..]."
- **G. Yi** (1 Dec 2026): see §1.7.
- **X. Wang**, arXiv:2611.30274 (23 Nov 2026): an exposition of the claimed proof. The title is omitted because it contains a company name. It has no k-plane content.

### 4.5 Y. Lin, "NKBesicovitch"

A Lean 4 code repository, created 7 Sep 2026 and cited as [Lin26] in 2610.37419v1 with access date 2026-10-18. Its README:
> "The project also proves **positive volume** for Lebesgue measurable sets whenever $$ n < p_c^{k-1}+k. $$ Here $p_c$ is the unique root in $(2,3)$ of $$ p_c^3-2p_c^2-2p_c+2=0. $$"

And: "The approximation is $p_c\approx2.481194304$." For k = 2 this gives n < 4.48, so the claim does not reach (5,2). The README calls itself a claimed advance pending "independent mathematical review".

---

## 5. Obstruction analysis: none found

- **Wolff (1999).** "It may therefore be unlikely that the (n, 2)-sets problem can be solved without a full understanding of the Kakeya problem." The reason he gives is that (16) for *every* n would answer the Kakeya question. For n = 5 only R^4 beyond dimension 3 is needed, and that was achieved in 2017–2021.
- **Li (2026), "Obstruction when $2k\le n$".**
  > "In this section, we show that our method fails when $2k \leq n$."

  And:
  > "But when $p>2$, $L^p$-estimate of $C_{\delta}$ cannot imply $L^p$-estimate of $\mathcal{M}^{n,k}_{\delta}$."

  Prop. translation-not-remove:
  > "For $2k\leq n$, there exists a $k(n-k-1)+1$-dimensional Frostman measure $\mu$ such that if $\supp f\subset B(0,1)$, [...] But we can find functions $g_{\delta}$ such that for all $1\leq p<\infty$, [...] $\to+\infty,\;\delta\to0.$"

  This rules out translation removal and uniform L^2 estimates, i.e. his Theorem 1.1 method. It does not rule out the lift, which Li states as Thm 1.4 in the same range.
- **Oberlin.** The (8,3) remark (§1.4) shows that plugging Wolff's bound into the borderline case gives only full dimension. That is the α = 1 situation, which an R^4 bound beyond dimension 3 avoids. The mixed-norm X-ray route (Wolff, Łaba–Tao) is borderline, as in NOTE §4.
- **Bourgain (3.24)** is about efficiency for large k, not an obstruction.
- **No source claims the GZ/KZ estimates are of the wrong form.** The only caveats found are the form conversion (§2.5, unproved in the literature I read) and the version issues (§2.1, §2.3).
- **Why do experts still call (5,2) open?** No source explains it. The likely explanation, judging from citation patterns, is an oversight: the R^4 papers never mention planes; the (n,k) papers (Li, LPSW, BFK v1) do not cite the post-2017 R^4 papers; and Hong–Liang–Shen, who tabulate the d = 4 bound for Bourgain's mechanism, use it only for projections.

---

## 6. Consequences for the target write-up

1. Do not present the implication as new. Cite Bourgain 1991 §§3–4, Wolff 1999 §2.4 (16), Oberlin 2007 (MRL Proposition, thesis pp. 9, 12), Mattila 2015 Ch. 24, and Li 2026 Thms 1.4–1.5.
2. Frame the contribution as the first explicit, unconditional observation that the refereed R^4 maximal estimates give (5,2). Refereed here means: Guth–Zahl + Katz–Rogers or Zahl, at 3+1/40 as corrected in GZ arXiv v3; and/or Katz–Zahl, at 3.049 per arXiv v3, or 3.059 as published.
   - Give the exact operator-form conversion (NOTE L2) in full, since no source writes it out for partial estimates.
   - Say which versions are used and that the published constants were later corrected.
3. Cite BFK v2 (3 Dec 2026) and the 25 Oct 2026 manuscript. State that if the manuscript is correct, all (n,k) with k ≥ 2 follow, as BFK v2 assert, and that the present argument does not depend on it.
4. Possible remark: the other cases on the same borderline n = 3k − 1 with k ≥ 3, i.e. (8,3), (11,4), …, are already inside Oberlin's range. For example (1+√2)^2 + 3 ≈ 8.83 > 8. So (5,2) is the only new full-Grassmannian case that an R^4 input can give. Also, Hong–Liang–Shen's table still lists Wolff's bound (p ≤ 4) as the best in R^6. Whether C2-type (n,k,t) corollaries add anything is for the proof worker to check.

---

## 7. Search log and coverage

**Primary sources read (TeX source unless noted):**
- Bourgain IHES/M/90/62 (text) and GAFA OCR.
- Wolff 1999 survey (author's DVI).
- Oberlin math/0511646, math/0512377, math/0610942; Oberlin thesis (PDF text).
- Li 2610.33734 v1 and v2.
- Guth–Zahl 1701.07045 v3; Katz–Zahl 1902.00989 v3, plus v2/v3 abstracts.
- Zahl survey 2512.09397.
- Mattila survey 1712.09199v2; Mattila book front matter.
- Hong–Liang–Shen 2607.00366; Lai–Pang–Sethi–Wang 2610.10603; Bell–Fleissner-Kates–Keleti 2610.37419 v1 and v2.
- Yi 2612.02710; Kulkarni 2611.41538; Korobenko–Rios–Sawyer 2611.33608; X. Wang 2611.30274.
- Bright–Dhar 2412.18193; Dhar 2312.02495; Pohoata–Zakharov 2411.13395; Fraser–Harris–Kroon 2105.11414; Di Plinio–Parissis 2107.02109, 2610.02483.
- Fiedler 2508.18257, 2510.11645; Fiedler–Jing 2604.06119; Gan 2305.14544, 2404.04290; Chen–Yan–Zhong 2304.03633.
- Héra 1809.04666; Héra–Keleti–Máthé 1701.02299; Keleti 1409.5992; Keleti–Nagy–Shmerkin 1408.1029; Chang–Csörnyei–Héra–Keleti 1701.01405; Orponen 1208.1877.
- Bueti math/0609337; Łaba–Tao math/9909032; Katz–Tao survey math/0010069; Tao math/0008098 and math/0311181.
- Wang–Zahl 2502.17655; Guth 2505.07695; Guth–Wang–Zahl 2601.14411; H. Wang 2210.09581; Wang–Zakharov 2609.22035; Zahl 1908.05314; Ren 1908.06000; Łaba et al. 2507.09605; Du 2510.16671; Kroc–Lee–Pramanik 2608.23871; Germain–Latocca 2606.29993; X. Wang 2610.17752.
- Rogers MRL 2006 (full-text page).
- The claimed manuscript, its release catalogue and Lean scope; Lin's repository README.

**Expository texts checked for any (n,k)/k-plane remark, with none found:** Guth 2505.07695, GWZ 2601.14411, Wang–Zahl 2502.17655, Wang 2210.09581, Wang–Zakharov 2609.22035, Tao math/0311181 and math/0008098, Zahl 1908.05314. Katz–Tao math/0010069 explicitly excludes them:
> "We will focus on the standard Kakeya problem for line segments and not discuss other important variants (such as Kakeya estimates for circles, light rays, or $k$-planes; see e.g. \cite{wolff:survey}, \cite{wolff:cone}, \cite{wolff:smsub}, \cite{erdogan})."

That pointer led to Wolff's §2.4.

**Citation screens:**
- Semantic Scholar: citers of Katz–Zahl 1902.00989 (16) and Guth–Zahl 1701.07045 (39). Titles with plane, projection or Besicovitch content were inspected:
  - 2611.41538, 2607.00366, 2510.16671, 1704.07210.
  - "Restricted Families of Orthogonal Projections in R^n" (ICM 2026 proceedings, DOI 10.1137/25m1806156): not readable, publisher page blocked by a bot check.
  - "On martingale methods and some Besicovitch type sets" (Studia Math. 2021): closed access, not read.
  - None deduces (n,k) positivity.
- OpenAlex citers:

  | Cited work | Citers |
  | --- | --- |
  | Bourgain 1991 | 341 (27 k-plane / Besicovitch titles inspected) |
  | Oberlin MRL 2007 | 17 |
  | Oberlin Math. Z. 2010 | 15 |
  | Falconer 1980 | 41 |
  | Mitsis 2004 | 8 |
  | Rogers 2006 | 10 |
  | Katz–Zahl 2021 | 20 |
  | Guth–Zahl 2018 | 37 |
  | Katz–Rogers 2018 | 38 |

  No citer states (5,2) or applies the post-2017 R^4 bounds to (n,k)-sets. One related older title: T. Mitsis, "Mapping properties of the maximal averaging operator associated to the 2-plane transform" (2000), which predates the R^4 work.
- arXiv API title and abstract queries: (n,k)/(d,k) Besicovitch, k-plane and Kakeya, Besicovitch and Grassmannian, planebrush, local smoothing, restricted projections. The status report STATUS.md lists further queries.
- General web search (this run):
  - '"(5,2)" Besicovitch sets 2-planes in R^5 positive measure Kakeya maximal'
  - 'mathoverflow (n,k)-Besicovitch sets k-planes positive measure open problem Bourgain Oberlin'
  - '"Kakeya maximal" "k-plane" Besicovitch "R^4" OR "four dimensions" implies 2-planes R^5'
  - 'local smoothing conjecture proof 2026 Kakeya maximal conjecture consequences "(n,k)" Besicovitch k-planes'
  - '"Kakeya maximal conjecture" implies "(n,k)" Besicovitch sets positive measure all k Oberlin 2026'
  - 'Katz Zahl four dimensions Kakeya maximal planebrush consequence 2-plane Besicovitch R^5 Bourgain lift'
  - corrigendum searches for Guth–Zahl and Katz–Zahl
  - Wolff survey location; Alvarez thesis

  Top hits were the sources above. **No MathOverflow thread** on (n,k)- or (5,2)-Besicovitch sets was found.

## 8. Not read or not available (stated explicitly)

- Mattila 2015, §§22.1, 24.3–24.4: paywalled, and the book-preview service was rate-limited. Secondary quotes are in §1.5.
- Falconer 1980 and Falconer's erroneous (d,2) paper ("[Fal2]"): paywalled, not read.
- Originals of Mitsis (2004 and the incomplete (n,2) claim) and of D. Alvarez's Berkeley thesis (1997): not read. Oberlin's description of Alvarez is "a geometric-combinatorial “bush”-type argument" and a "“hairbrush” argument to show that $(d,2)$ sets have Minkowski dimension at least $\frac{2d+3}{3}$" (arXiv abstract page of math/0512377). "Kinney" (from the assignment list) was not located.
- Guth's polynomial-method book (chapters on Kakeya): not read. His arXiv expository texts were read.
- ICM 2026 article "Restricted Families of Orthogonal Projections in R^n" (DOI 10.1137/25m1806156): blocked.
- Borges–Chan–Chen–Liu–Xi–Zhan (≈3.054): not read; it is unrefereed and not needed.

Prepared for project BOURGAIN72; author of any resulting paper: Paata Ivanisvili.
