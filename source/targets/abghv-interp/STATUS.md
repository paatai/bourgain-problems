# abghv-interp -- DEEP STATUS (catalog ZB-056)

Role: DEEP STATUS + state of the art (BOURGAIN72). Written 2026-12-05, 12:40-13:30 PT.
Files: this note; scripts in `code/` (Python 3 + numpy/scipy/mpmath). Raw outputs and downloads are in
`/agent/work/abghv/` (not committed). Numerics are evidence only; they use mpmath/FFT/LP, not certified
interval arithmetic.

Tags: PROVED (only literature results, proved by their authors) / CONDITIONAL (our claim with a complete proof
sketch here, pending hostile audit + blind reconstruction per PROTOCOL) / NUMERICAL / CONJECTURE / FAILED.

---------------------------------------------------------------------------------------------------------------

## 0. Bottom line

| Item | Status |
|---|---|
| ABGHV conjecture \(b_0(E)\lesssim\log(1/\mathrm{por}\,E)\) | **STILL OPEN in the literature**: no work after 1995 treats it. Most recent statement: Vymenets 1995, p. 131 (quoted in 1.7). |
| Special case \(E=\mathcal E_n\) (n-th roots of unity), \(b_0(\mathcal E_n)\asymp\log n\) | **SOLVED** by Vymenets 1995, Theorem 2 (constants not explicit). So the catalog's "This is a new special case of the conjectured upper bound." is incorrect. |
| **NEW: the conjecture is FALSE** | **CONDITIONAL**. Two explicit families of porous sets give \(b_0\ge c/\mathrm{por}\) and \(b_0\ge c/\mathrm{por}^2\) (Section 5). The proof is elementary and uses ABGHV's own duality (5) and test functions; numerics agree (Section 7). |
| NEW: Vymenets' companion conjecture \(\gamma_{A^1}(E)\le C/\mathrm{por}\,E\) is FALSE | **CONDITIONAL**. Follows from Family B together with \(\gamma_{\mathcal H_1}\lesssim\gamma_{A^1}\) (Vymenets p. 130). |
| NEW: the ABGHV Section 0.3.2 wish (\(\psi(\mathrm{por})\le b_k\le\Psi(\mathrm{por})\) with \(\psi\asymp\Psi\)) is impossible | **CONDITIONAL** (rigorous for non-increasing \(\Psi\)). |
| NEW: sharp constant \(\lim_n b_0(\mathcal E_n)/\log n=2/\pi\) | **CONDITIONAL** (Section 6.3); numerics in 7.3. |

Suggested OPEN_STATUS entry:
`ZB-056 abghv-interp -- STATUS: STILL OPEN (literature); special case E_n SOLVED (Vymenets 1995 Thm 2); our
counterexample (CONDITIONAL, pending audit) indicates the conjecture is FALSE (b_0 can be >= c por^-2).`

---------------------------------------------------------------------------------------------------------------

## 1. Source, definitions, exact statements

**Paper.** A. Aleksandrov, J. Bourgain, M. Giesecke, V. Havin, Yu. Vymenets, "Uniqueness and free interpolation
for logarithmic potentials and the Cauchy problem for the Laplace equation in R^2", Geom. Funct. Anal. 5 (1995)
529-571. DOI 10.1007/BF01895831, Zbl 0833.31001. Preprint: IHES/M/94/24 (March 1994).
Source of text: the journal scan (pages read as images, `/agent/work/abghv/pg-*.png`; pdf page p = journal page
527+p). Cross-checked against the IHES preprint text, whose formulas are garbled.

**[Vy].** Ю. Я. Выменец, "О единственности и свободной интерполяции гармонических функций в единичном круге",
Алгебра и анализ 7:4 (1995) 123-156. English translation: Yu. Ya. Vymenets, "On the uniqueness and free
interpolation of harmonic functions in the unit disk", St. Petersburg Math. J. 7:4 (1996) 595-618.
Zbl 0846.31002; Math-Net.Ru id aa564. Source of text: the journal pdf from Math-Net.Ru (text layer plus page
images, `/agent/work/abghv/vym*.png`).

### 1.1 Definitions (ABGHV Sections 0.3, 0.4, 0.7)
- **Porosity** (Section 0.3, p. 530): "E is porous if there is a positive c such that any arc I ⊂ T contains a
  subarc J free of E and satisfying m(J) ≥ cm(I); the maximal of such c, por(E), is called the porosity of E".
- \(\mathcal H^1\) is the set of harmonic \(u\) in \(\mathbb D\), \(C^1\) up to \(\mathbb T\). The norms are (0.7, p. 534):
  \(\|f\|_{C^1(\mathbb T)}=\max(|f(1)|,\|D_\tau f\|_{C(\mathbb T)})\) (9) and
  \(\|u\|_{\mathcal H^1}=\max(|u(1)|,\|D_\tau u\|_{C(\mathbb T)},\|D_n u\|_{C(\mathbb T)})\) (10).
  \(C^1(E)=C^1(\mathbb T)|E\) carries the quotient norm.
- **Classes and constants** (Section 0.3.1-0.3.2, p. 531).
  - \((S_0)\): \(u\mapsto(u|E,D_\tau u|E,D_nu|E)\) from \(\mathcal H^1\) onto \(\mathrm{Jet}(E)\times C(E)\) is surjective.
  - \((S_1)\): the same for \(u\mapsto u|E\) on \(\{u:D_nu|E=0\}\).
  - \((S_2)\): \(u\mapsto u|E\) from \(\mathcal H^1\) onto \(C^1(E)\).
  - \(b_k(E):=\|(\hat\tau_k(E))^{-1}\|\). For example, "\(b_2(E)\) is the infimum of all numbers c > 0 such that
    for any f ∈ C^1(E) there is a u ∈ H^1 satisfying u|E = f, ‖u‖_{H^1} ≤ c‖f‖_{C^1(E)}" (p. 531).
- **Conjugate function** (0.4 (5), p. 532): \(\tilde f(e^{i\theta})=\mathrm{p.v.}\frac1{2\pi}\int_{-\pi}^{\pi}f(e^{i\tau})\cot\frac{\theta-\tau}2\,d\tau\).
  Class \(\mathcal A=\{f\in C(\mathbb T):\int f\,dm=0,\ \tilde f\in C(\mathbb T)\}\).
- **Step** (2.3.1): "the set of all real functions f ∈ L^1(m) which coincide with a constant on every ℓ ∈ L and
  vanish on E". Here L is the family of arcs complementary to E.
- Vymenets' \(\gamma_{\mathcal H_1}(E)\) (p. 130) is the least \(\gamma\) such that for all \(f\in C^1(\mathbb T)\) and
  \(g\in C(\mathbb T)\) there is a \(u\in\mathcal H_1\) satisfying (1.4) with \(\|u\|_{\mathcal H_1}\le\gamma\max(\|f\|_{C^1(\mathbb T)},\|g\|_{C(\mathbb T)})\).
  This is the same constant as \(b_0(E)\). \(\gamma_{A^1}(E)\) is "аналогичную константу для класса A^1" (the analogous
  constant for the class A^1).

### 1.2 Section 0.3.2, pp. 531-532 (main statement of the question)
"It is an interesting problem to get satisfactory upper and lower estimates of b_k(E) in terms of geometric
characteristics of E. To be more precise, it would be nice to find functions ψ and Ψ such that
ψ(por(E)) ≤ c_k(E) ≤ Ψ(por(E)) ,   ψ(δ) ≍ Ψ(δ) (δ ↓ 0)
(we have a partial solution). But now we only emphasize that
b_0(E) = b_1(E) = b_2(E)   (E ∈ S_0)   (3)
(if the norms in the respective spaces are defined properly). Equalities (3) mean that properties (S_k),
k = 0,1,2, are equivalent not only qualitatively, but quantitatively as well. This fact (proved in section 2)
can be used to experiment with the set E = E_n of all n-th roots of unity and get quite satisfactory estimates of
b_k(E_n) for n ↑ +∞ (see [Vy]). As to the general case, we show in 3.4 that (for small values of por(E))
b_0(E) ≥ A log (1/ por(E)) .   (4)
The question of whether the opposite estimate is true remains open."
(The scan reads "c_k(E)" in the display, presumably meaning b_k(E).)

### 1.3 Section 0.6, p. 533
"...and proved Theorem 2 and its more delicate version stated in §4.9 (to appear in [Vy] which will contain some
improvements of Theorem 3 and sharp estimates of constants b_k(E_n))."

### 1.4 Section 1.5.1, pp. 539-540 (the conjecture, in its most explicit form)
"This proof deserves a serious criticism. Based upon the Bruna theorem on analytic interpolation it is not
adjusted to harmonic functions and cannot provide a precise upper estimate of b_0(E) in terms of por(E). (The
dependence of the interpolation constant on por(E) is not made explicit in [Dy1] and [Br]. However, this
constant is essentially larger than b_0(E) (as is shown in [Vy]).) It would be interesting to find an honest
"harmonic" proof with good estimates of b_0(E). We believe that b_0(E) ≍ log(1/por(E)) which is corroborated by
the result of 3.4 (see below) and experiments with E_n = {exp(2πik/n)}_{k=0}^{n−1} in [Vy]. Maybe, a good proof
can be given just replacing "∂̄-formulas" of [Dy1] and [Br] by "Δ-formulas". See also 3.4 below about another
possible approach."

### 1.5 Section 2.5.2, p. 544 (the duality used below)
"there exists a c > 0 such that for any s ∈ Step
c inf_{h∈H^1, c'∈R} ( ∫|h| + ∫|s − h̃ − c'| ) ≥ inf_{c'∈R} ∫|s − c'| .   (5)
But it is easy to see that actually (5) implies (4) so that these assertions are equivalent, and the least
possible constants c in (4) and (5) coincide. Recall that the first constant is b_0(E)."

### 1.6 Sections 3.1-3.4, pp. 546-548 (the known lower bound and its method)
- Main Lemma (p. 546): "Suppose |E| = 0, 0 < α < 1/2. If there is an α-arc I with the endpoints in E such that
  |I| < 1/2,* then there are h ∈ H^1 and s ∈ Step such that (a) ∫|h| ≤ c/log(1/α) (c is an absolute constant);
  (b) ∫|h̃| = 1; (c) ∫|s − h̃| ≤ c/log(1/α)." The footnote reads "Recall that |A| = m(A)." An "α-arc" is defined
  there as follows: "We call I an α-arc (with respect to E) if any arc J ⊂ I free of E satisfies |J| ≤ α|I|."
- Section 1.4.5 (p. 539), the \(\mathcal A\)-reformulation used in 6.1: "Suppose |E| = 0, 1 ∈ E, k = 1 or 2.
  Then E ∈ S_k ⇔ E ∈ S^a_k, and b_k(E) = b^a_k(E)". Here \(\tau^a_2(\varphi)=\tilde\varphi_{\rm av}\) maps
  \(\mathcal A\) to the sequences of complementary-arc averages.
- Section 3.4 (p. 548): "...b(E) ≥ B log(1/δ) with an absolute constant B. The following estimate looks very
  plausible: b(E) ≍ log [1/por(E)] (E ∈ S_0) (see [Vy]). Maybe, this estimate would follow from a direct proof of
  the following fact: any porous E satisfies (5) from 2.5. Our proof of this fact involves the Bruna theorem
  which cannot yield the precise order of b(E) in terms of por(E)."
- Sublemma 1 (p. 548) supplies the test functions: \(\tilde f\) is supported on \(\pm[\gamma,\beta]\), odd,
  \(\ge 0\) and decreasing on \([\gamma,\beta]\), comparable to \(\cot(\theta/2)\), with
  \(\int|f|\le c(\log(\beta/\gamma))^{-1}\) and \(\int|\tilde f|=1\).

### 1.7 Vymenets [Vy] (the cited "experiments"; the latest statement of the conjecture)
- p. 131: "В §3 получены двусторонние оценки для множеств E_n корней n-й степени из 1, n > 1. А именно,
  C_1 · log n ≤ γ_{H_1}(E_n) ≤ C_2 · log n, C_3 · n ≤ γ_{A^1}(E_n) ≤ C_4 · n."
- p. 131: "В общем случае мы не располагаем никакими оценками сверху, которые соответствовали бы оценкам (1.5) и
  (1.6). Мы предполагаем, что γ_{H_1}(E) ≤ C · log(1/por E), γ_{A^1}(E) ≤ C · 1/por E с абсолютными постоянными C."
  Translation (ours, not a quote): "In the general case we have no upper estimates matching (1.5) and (1.6). We
  conjecture that ... with absolute constants C." Here (1.5) is \(\gamma_{\mathcal H_1}(E)\ge C\log(1/\mathrm{por}E)\)
  (ABGHV) and (1.6) is \(\gamma_{A^1}(E)\ge C/(\mathrm{por}E\log(1/\mathrm{por}E))\) (his Theorem 1).
- p. 130: "Из сказанного в 2.0 ясно, что γ_{H_1}(E) ≲ γ_{A^1}(E)."
- p. 141, Theorem 2: "C_1 · log(n + 1) ≤ γ_{H_1}(E_n) ≤ C_2 · log(n + 1), где C_1 и C_2 — абсолютные постоянные."
  Proof: the lower bound is ABGHV's (1.5) with por E_n = 1/n. The upper bound uses the linear extension by bumps
  g = Σ f_k η((θ − 2πk/n)n/2π), with constants C(η). No sharp constants are given.

---------------------------------------------------------------------------------------------------------------

## 2. Literature search (all queries)

- **Citations of ABGHV.** OpenAlex (work W2321522050, `cites:` filter) lists 13 citing works; Semantic Scholar
  (DOI:10.1007/BF01895831) lists 11; I also ran a Crossref bibliographic query. Citing works:
  - Hedenmalm (Holmgren-type uniqueness, arXiv:1312.4348, Math. Z. 2015)
  - Ivashkovich-Rosay (arXiv:0902.4800, IMRN 2010)
  - Marin-Elliott-Ingham-Lesnic (2002; 2003/04)
  - Vymenets 1997 (J. Math. Sci. 87:5, uniqueness sets)
  - Aparicio-Pidcock 1996
  - Isakov 2017 (book chapter)
  - "Kolmogorov's Heritage" 2007; Kahane 2007
  - Havin-Nikolski 2000 (biographical)
  - Baratchart-Bourgeois-Leblond 2015/16 (inverse Robin problems)
  - van Berkel 2008 (thesis)

  **None estimates \(b_0\) in terms of porosity.**
- **zbMATH author search** `au:Vymenets`: the 1995 Algebra i Analiz paper, the 1997 uniqueness-sets paper, and
  the 1997 St. Petersburg candidate thesis (autoreferat "О задаче Коши для уравнения Лапласа на плоскости").
  Math-Net.Ru person 45519 lists only two papers. Nothing after 1997.
- **Vymenets' Bordeaux thesis** (theses.fr 1994BOR10548, advisor Ph. Charpentier; jury includes V. Havin and J.
  Bruna). Title: "Sur l'unicité et l'interpolation libre des fonctions harmoniques dans le disque unité", the same
  as [Vy]. The abstract ends: "On etudie l'aspect quantitatif de l'interpolation libre et on obtient quelques
  estimations precises". This is consistent with its content being that of [Vy]; the thesis itself (microfiche)
  was not read.
- **Vymenets, Zap. Nauchn. Sem. POMI 222 (1995)** (= J. Math. Sci. 87:5, 1997): on uniqueness sets (class U),
  not on interpolation constants.
- **arXiv API** (2026-12-05):
  - `all:"free interpolation" AND all:porous` (0)
  - `all:"free interpolation" AND all:harmonic` (3, irrelevant: Nevanlinna/Hardy-Orlicz interpolation, vector
    fields)
  - `all:porous AND all:"Cauchy problem" AND all:Laplace` (0)
  - `all:"logarithmic potentials" AND all:uniqueness AND all:interpolation` (1, irrelevant)
  - `abs:"interpolation constant" AND abs:porosity` (0)
  - `all:"porous sets" AND all:"harmonic functions"` (0)
  - `all:porous AND all:interpolation AND all:"disc algebra"` (0)
  - `all:"Holmgren" AND all:"porous"` (0)
  - `all:Vymenets` (0)
  - `au:Havin` (5): Baranov-Borichev-Havin on majorants, Belov-Havin on Beurling-Malliavin,
    Havin-Nersessian-Ortega-Cerdà on separation of singularities, plus 2 unrelated. None relevant.
- **Web search:**
  - Vymenets "Cauchy problem" Laplace equation dimension two porous sets free interpolation
  - Выменец задача Коши уравнение Лапласа единственности гармонических функций
  - Vymenets "On the uniqueness and free interpolation of harmonic functions in the unit disk"
  - mathnet "Выменец" "свободной интерполяции гармонических функций" Алгебра и анализ 1995
  - "free interpolation" "porous" harmonic interpolation constant porosity log Havin Vymenets Bourgain
  - Dyn'kin Bruna porous free interpolation disc algebra: explicit dependence on porosity
  - porous set interpolation harmonic function gradient roots of unity constant log n (MathOverflow-oriented)
  - свободная интерполяция гармонические функции пористые множества константа интерполяции (Russian)
  - Havin/Mozolyako/Nazarov/Belov/Borichev/Kovalev harmonic Cauchy problem uniqueness porous interpolation

  Hits read: the survey "Peak sets and boundary interpolation sets for the unit disc" (arXiv:1905.07441; Bull.
  LMS), arXiv:2407.03675 (weakly porous sets), Kotochigov 2002/2004, Vasin 2008, Bruna (Pacific J. Math. 1983;
  TAMS 1981), Beliaev-Havin (Ark. Mat. 2001), Havin's Math-Net.Ru publication list. **None mentions
  \(b_0\) versus porosity, or an explicit porosity dependence of the Dyn'kin-Bruna constants.**
- **Conclusion:** after 1995 the only statement of the conjecture is Vymenets 1995 p. 131 (and ABGHV itself). No
  partial results, no counterexamples, and no explicit general upper bound appear in the literature.

Side finding, not this target: arXiv:2608.01683 (Aug 2026, "Smooth Failure of Boundary Unique Continuation for
Harmonic Functions") claims to resolve, in the negative, the C^∞ case of the Bourgain-Wolff (1990) boundary unique
continuation question. This matters if a Bourgain-Wolff entry is in the catalog.

---------------------------------------------------------------------------------------------------------------

## 3. Verdict

- **Literature: STILL OPEN.** Most recent source: Vymenets 1995, p. 131 ("Мы предполагаем, что γ_{H_1}(E) ≤ C ·
  log(1/por E) ..."). ABGHV 1995 is the original source (1.4, 1.6).
- **Special case E_n: SOLVED** (Vymenets 1995, Thm 2), so attacking it is not a new result. Its sharp constant is
  new (Section 6.3, CONDITIONAL).
- **Our analysis: the conjecture is FALSE** (Section 5, CONDITIONAL). The obstruction is multi-scale: porosity
  only bounds the gap structure scale by scale, while the conjugate function accumulates over all scales. Porosity
  alone cannot control \(b_0\) beyond \(\mathrm{por}^{-2}\)-type bounds.

---------------------------------------------------------------------------------------------------------------

## 4. State of the art (10 lines)

1. \(b_0(E)\) is the Banach constant of free solvability of the Cauchy problem for Δ in \(\mathbb D\) with \(C^1\)
   data on \(E\subset\mathbb T\). \(b_0=b_1=b_2\) (ABGHV Section 2); dual form (5) of 2.5.2.
2. \(S_0=S_1=S_2=\mathrm{Por}\) (ABGHV Thm 1). Sufficiency comes from Dyn'kin-Bruna \(A^1\)-interpolation, whose
   constants are not explicit.
3. Lower bound \(b_0(E)\ge A\log(1/\mathrm{por}E)\) for all \(E\) with small porosity (ABGHV 3.4: Main Lemma +
   (5), PROVED).
4. Roots of unity: \(b_0(\mathcal E_n)\asymp\log n\) and \(\gamma_{A^1}(\mathcal E_n)\asymp n\) (Vymenets Thms 2, 3);
   \(\gamma_{A^1}(E)\ge C/(\mathrm{por}\log(1/\mathrm{por}))\) (Thm 1). No sharp constants.
5. The conjectures \(b_0\lesssim\log(1/\mathrm{por})\) (ABGHV 1.5.1, 3.4; Vymenets) and
   \(\gamma_{A^1}\lesssim1/\mathrm{por}\) (Vymenets) are untouched in the literature.
6. No explicit general upper bound for \(b_0\) in terms of por exists in print.
7. NEW (CONDITIONAL): porous sets with \(b_0\ge c/\mathrm{por}\) (geometric grids) and \(b_0\ge c/\mathrm{por}^2\)
   (dyadic blocks filled with Cantor sets). Both conjectures are false, and ψ ≍ Ψ (0.3.2) is impossible.
8. NEW (CONDITIONAL): a multi-scale lower bound \(b_0\gtrsim\min(L,L/Q)\) (Prop. C), where \(L\) counts scales and
   \(Q\) is the gap energy. The relevant geometry is the multi-scale gap energy, not porosity.
9. NEW (CONDITIONAL): \(b_0(\mathcal E_n)=\frac2\pi\log n+O(\log\log n)\). Numerically, \(b_0(\mathcal E_{64})\in[2.03,3.73]\)
   and the LP for the worst sign data gives 2.74.
10. OPEN: the order of \(M(\delta)=\sup\{b_0(E):\mathrm{por}E\ge\delta\}\) (we show \(\gtrsim\delta^{-2}\) and
    CONJECTURE \(\asymp\delta^{-2}\)), and a two-sided multi-scale characterization of \(b_0\).

---------------------------------------------------------------------------------------------------------------

## 5. NEW: counterexamples to \(b_0(E)\lesssim\log(1/\mathrm{por}E)\)   [CONDITIONAL]

Notation: points of \(\mathbb T\) are written \(e^{it}\), \(t\in(-\pi,\pi]\). All \(L^1\) norms are with respect to
\(dt\); the ratios below are scale invariant, so this agrees with ABGHV's \(dm\).

### 5.1 The lower-bound inequality
**Lemma 1.** For every closed \(E\), every real \(h\in H^1\) (that is, \(h,\tilde h\in L^1\)) and every \(s\in\)Step:
\[ b_0(E)\ \ge\ b_2(E)\ \ge\ \frac{\inf_c\|s-c\|_1}{\|h\|_1+\|s-\tilde h\|_1}. \]
This is ABGHV (5) with \(c=b_0(E)\), taking \(c'=0\) in the infimum. Self-contained proof:
- \(b_2\le b_0\): solve the \(S_0\) problem with data \((F|E,F'|E,0)\).
- Let \(F\in C^1(\mathbb T)\) with \(F(1)=0\) and \(\|F'\|_\infty\le1\), so \(\|F|E\|_{C^1(E)}\le1\). Pick \(u\in\mathcal H^1\)
  with \(u|E=F|E\) and \(\|u\|_{\mathcal H^1}\le b_2+\varepsilon\).
- Since \(|E|=0\) (porous sets are null) and the increments of \(u\) and \(F\) agree on each complementary arc,
  \(\int sF'=\sum_\ell s_\ell\,\Delta_\ell F=\int s\,D_\tau u\).
- Write \(u=\mathrm{Re}\,G\) and \(\psi:=D_nu=\mathrm{Re}(zG')\in\mathcal A\). Then \(D_\tau u=-\tilde\psi\).
- Since \((h+i\tilde h)(\psi+i\tilde\psi)\in H^1\) vanishes at 0, \(\int\tilde h\tilde\psi=\int h\psi\). Hence
  \(|\int sF'|\le\|s-\tilde h\|_1\|\tilde\psi\|_\infty+\|h\|_1\|\psi\|_\infty\le(\|s-\tilde h\|_1+\|h\|_1)(b_2+\varepsilon)\).
- Taking the supremum over admissible \(F'\) (continuous, mean 0, \(|F'|\le1\)) gives \(\inf_c\|s-c\|_1\) on the left.

### 5.2 Test pair (ABGHV Sublemma 1, explicit form)
For \(0<\gamma<\beta\le1\) let \(g(t)=\cot(t/2)\,\mathbf 1_{\gamma<|t|<\beta}\). Then \(g=\tilde h\) for
\[ h(x)=-\tfrac1\pi\cot\tfrac x2\,\big[L_\gamma(x)-L_\beta(x)\big],\qquad L_a(x)=\log\Big|\frac{\sin((x-a)/2)}{\sin((x+a)/2)}\Big|. \]
- The formula was checked by FFT (`code/check_conjugate.py`, \(2^{20}\) points, \(\|h\|_1\) agrees to 5 digits).
- \(\|g\|_1=4\log\frac{\sin(\beta/2)}{\sin(\gamma/2)}\).
- \(\|h\|_1\le C_h\) uniformly in \(\gamma\). Elementary estimate:
  - \(|h|\lesssim1/\gamma\) on \([0,\gamma/2]\);
  - \(|h|\lesssim\gamma/x^2+1/\beta\) on \([2\gamma,\beta/2]\);
  - \(|h|\lesssim\beta/x^2\) on \([2\beta,\pi]\);
  - logarithmic singularities of weight \(\lesssim1/\gamma\) (resp. \(1/\beta\)) on \([\gamma/2,2\gamma]\)
    (resp. \([\beta/2,2\beta]\)).

  Each piece has \(L^1\) norm \(O(1)\). This is Sublemma 1(a) up to normalization. Numerically
  \(C_h\approx10.57\) for \(\beta=1\), \(\gamma\to0\).
- For \(E\) symmetric under \(t\mapsto-t\) with \(1,e^{\pm i\gamma},e^{\pm i\beta}\in E\), put \(s:=\) the average of
  \(g\) on each complementary arc. Then \(s\) is odd, so \(\inf_c\|s-c\|_1=\|s\|_1\), and \(\|s\|_1=\|g\|_1\) because
  \(g\) has constant sign on each arc.
- The step error satisfies \(\|s-g\|_1=\sum_\ell\int_\ell|g-\mathrm{avg}_\ell g|\le\sum_\ell\frac{|\ell|}2\,\mathrm{osc}_\ell g\)
  (mean absolute deviation is at most half the range times the length; compare Vymenets' Lemma 6).

### 5.3 Family A: two-sided geometric grids
\(E^{(N)}=\{1\}\cup\{e^{\pm i2^{-j}(1+k/N)}:j\ge1,\ 0\le k\le N\}\) (closed and countable; accumulates only at 1).

**Theorem A [CONDITIONAL].** For every \(N\ge1\):
(i) \(\frac1{16N}\le\mathrm{por}(E^{(N)})\le\frac1{4N+2}\); numerically \(\mathrm{por}=\frac1{4N+2}\) exactly
    (NUMERICAL, Section 7.1);
(ii) \(b_0(E^{(N)})\ge 4\log2\cdot N\approx2.77N\); the exact certificate value is \(8\log2\cdot N\approx5.55N\)
    (NUMERICAL).

Hence \(b_0(E^{(N)})\ge\frac{\log2}{4}\,\mathrm{por}(E^{(N)})^{-1}\). Numerically \(b_0\cdot\mathrm{por}\ge1.12\)
for all \(N\ge2\), increasing to \(2\log2\approx1.386\).
In particular \(b_0/\log(1/\mathrm{por})\ge 4N\log2/\log(16N)\to\infty\).

*Proof sketch of (ii).* Take \(\beta=1\), \(\gamma=2^{-J}\) and the pair of 5.2.
- On block \(j\) (\(t\in[2^{-j},2^{-j+1}]\)) the \(N\) gaps have length \(\sigma=2^{-j}/N\), and the oscillations
  telescope: \(\sum_k\mathrm{osc}\,g=\cot2^{-j-1}-\cot2^{-j}=1/\sin2^{-j}\).
- So the block error is at most \(\frac{\sigma}{2\sin2^{-j}}\to\frac1{2N}\), while the block mass is
  \(2\log(2\cos2^{-j-1})\to2\log2\).
- Hence \(\|g\|_1\sim4J\log2\), \(\|s-g\|_1\le J/N+O(1)\) and \(\|h\|_1\le C_h\).
- Lemma 1 then gives \(b_0\ge\limsup_J\frac{4J\log2}{C_h+J/N+O(1)}=4N\log2\).
- With the exact mean absolute deviation instead of half the range, the per-block error is \(\frac1{4N}(1+o(1))\),
  which gives \(8N\log2\).

*Proof sketch of (i).*
- Upper bound: the arc \([-2^{-j+1}-2^{-j}/N,\ 2^{-j+1}+2^{-j}/N]\) has length \((4+2/N)2^{-j}\) and longest free
  subarc \(2^{-j}/N\).
- Lower bound, reduction: let \(I\) be any arc of length \(L\). If \(I\) crosses \(\pi\) and meets \(E\), it contains
  \([1,\pi]\) or \([-\pi,-1]\), a free arc of length \(\ge0.34L\). If \(I\cap\{|t|>1\}\) has length \(\ge L/8\), that
  part is free. Otherwise let \(K\subset I\cap[-1,1]\) be the subarc of length \(L/8\) at the end farther from 0.
  Then every point of \(K\) satisfies \(|t|\ge L/4\).
- Every gap whose left endpoint \(p\) satisfies \(|p|\ge L/4\) has length \(>|p|/(2N)\ge L/(8N)\). So either \(K\)
  contains at most one point of \(E\) (giving a free piece of length \(\ge L/16\)), or \(K\) contains a whole gap
  (length \(\ge L/(8N)\)).

### 5.4 Family B: dyadic blocks filled with Cantor sets (the \(\mathrm{por}^{-2}\) phenomenon)
Let \(C_\delta\subset[1,2]\) be the middle-\(\delta\) Cantor set: at each step remove the open middle interval of
relative length \(\delta\), so generation-\(m\) intervals have length \(\ell_m=((1-\delta)/2)^m\). Put
\(E_\delta=\{1\}\cup\{e^{\pm i2^{-j}t}:j\ge1,\ t\in C_\delta\}\).

**Theorem B [CONDITIONAL].** For \(0<\delta\le1/2\):
(i) \(\frac{\delta(1-\delta)}{128}\le\mathrm{por}(E_\delta)\le\delta\); numerically \(\mathrm{por}=\delta/6\) exactly
    (NUMERICAL);
(ii) \(b_0(E_\delta)\ge\log2/\delta^2\); numerically the certificate gives about \(3/\delta^2\) (NUMERICAL).

Hence \(b_0(E_\delta)\ge c\,\mathrm{por}(E_\delta)^{-2}\). The constant is \(c=\log2\,(1-\delta)^2/128^2\) from the
crude porosity bound, and about 0.085 numerically.

*Proof sketch of (ii).*
- Same certificate. In the scale-invariant limit \(g=2/t\), a gap \((a,b)\subset[1,2]\) of length \(\sigma\) has
  \(\mathrm{osc}\,g=2\sigma/(ab)\le2\sigma\), so its error is \(\le\sigma^2\).
- Summing over all Cantor gaps of a block: \(\sum\sigma^2=\delta^2/(1-(1-\delta)^2/2)\le2\delta^2\).
- So the per-block error/mass ratio is \(\le2\delta^2/(2\log2)\), and Lemma 1 with \(J\to\infty\) gives
  \(b_0\ge\log2/\delta^2\).

*Proof sketch of (i).*
- Upper bound: the generation-0 interval \([2^{-j},2^{-j+1}]\) has longest free subarc \(\delta2^{-j}\).
- Cantor lemma: every interval \(K\subset[1,2]\) of length \(\lambda\) contains a free subinterval of length
  \(\ge\delta(1-\delta)\lambda/8\). Choose the least \(m\) with \(\ell_m\le\lambda/4\). If \(K\) contains a whole
  generation-\(m\) interval, use its middle gap. Otherwise at most two generation-\(m\) intervals meet \(K\), and
  \(K\) minus them has a free piece of length \(\ge\lambda/6\).
- Reduction as in 5.3: \(K\) has length \(L/8\), all of its points satisfy \(|t|\ge L/4\), and \(K\) meets at most
  two consecutive blocks. Apply the Cantor lemma to the longer piece, of length \(\ge L/16\).

### 5.5 Consequences [CONDITIONAL]
1. **ABGHV/Vymenets conjecture false:** \(b_0(E)\le A\log(1/\mathrm{por}E)\) fails for \(E^{(N)}\) as \(N\to\infty\).
2. **Vymenets' \(\gamma_{A^1}(E)\le C/\mathrm{por}E\) false:** \(\gamma_{A^1}\gtrsim\gamma_{\mathcal H_1}=b_0\ge c\,\delta^{-2}\)
   for \(E_\delta\), while \(1/\mathrm{por}(E_\delta)\asymp\delta^{-1}\).
3. **Section 0.3.2 has a negative answer.** Let \(M(\delta)=\sup\{b_0(E):\mathrm{por}E\ge\delta\}\) and
   \(m(\delta)=\inf\{b_0(E):\mathrm{por}E\le\delta\}\); both are non-increasing.
   - \(m(1/n)\le b_0(\mathcal E_n)\le C\log n\) (Vymenets), and \(m(\delta)\ge A\log(1/\delta)\) (ABGHV).
   - \(M(\delta)\ge c\delta^{-2}\) (Theorem B).
   - So no non-increasing \(\Psi\) with \(\Psi\ge b_0\) on \(\{\mathrm{por}=\delta\}\) can be \(\asymp\) any
     \(\psi\le b_0\).
   - Without monotonicity the same conclusion follows from the numerically exact equality
     \(\mathrm{por}(E^{(N)})=1/(4N+2)=\mathrm{por}(\mathcal E_{4N+2})\) (NUMERICAL).
4. **Why the conjecture fails.** ABGHV's own Main Lemma uses one "α-arc", which contributes \(\log(1/\alpha)\)
   scales of conjugate-function growth at bounded step error. Porosity forbids long single-scale windows, but it
   does not forbid infinitely many scales, each carrying a small relative gap energy
   \(\eta=\sum(\sigma/r)^2\in[\delta^2,1]\). The certificate gains \(\log2\) per scale at cost \(\eta\) per scale,
   hence \(b_0\gtrsim1/\eta\). For \(\mathcal E_n\), by contrast, \(\eta(r)\approx1/(nr)\) is summable over scales,
   giving \(\log n\).

### 5.6 Proposition C: general multi-scale lower bound [CONDITIONAL]
Let \(x_0\in E\) and \(0<\gamma<\beta\le1\) with \(x_0e^{\pm i\gamma},x_0e^{\pm i\beta}\in E\). Define
\(L=\log(\beta/\gamma)\) and \(Q=\sum_\ell\sigma_\ell^2/(a_\ell b_\ell)\), summed over complementary arcs
\(\ell=\{x_0e^{it}:a_\ell<|t|<b_\ell\}\) inside \(\gamma<|t|<\beta\). Then
\[ b_0(E)\ \ge\ \frac{4L-1-1.09\,Q}{C_h+1.09\,Q}\ \gtrsim\ \min(L,\,L/Q)\quad(\text{if }Q\le L). \]
- Proof: use \(\inf_c\|s-c\|_1\ge\|g\|_1-\|s-g\|_1\) (no symmetry of \(E\) is needed) and the half-range bound with
  \(\sin(x/2)\ge\frac{23}{48}x\) for \(x\le1\).
- Special cases: \(\mathcal E_n\) gives \(Q\approx2\) and \(L\approx\log n\), recovering \(b_0\gtrsim\log n\).
  ABGHV 3.4 is the case of a single α-arc. Families A and B are the cases \(Q\approx L/N\) and
  \(Q\approx L\delta^2\).

**CONJECTURE (multi-scale characterization):**
\(b_0(E)\asymp1+\sup_{x_0,\gamma<\beta}\min(L,L/Q)\). It is consistent with all known examples, and heuristically
upper-bounded by a scale-by-scale "dipole" construction in the gaps.

### 5.7 Audit checklist
1. ABGHV (5) with least constant \(b_0\), or Lemma 1's self-contained proof. In particular, check
   \(\int\tilde h\tilde\psi=\int h\psi\) for \(h\in\mathrm{Re}H^1\) and \(\psi\in\mathcal A\).
2. The closed form of \(h\) and the uniform bound on \(\|h\|_1\).
3. The half-range (mean absolute deviation) bound and the telescoping identity \(\cot x-\cot2x=1/\sin2x\).
4. The porosity estimates (elementary case analysis).
5. The limit \(J\to\infty\): ratios of divergent sums, with \(\|h\|_1\) bounded.
6. \(\gamma_{\mathcal H_1}\lesssim\gamma_{A^1}\) (Vymenets p. 130; it follows by taking \(u=\mathrm{Re}\,G\)).
7. That "por" in the conjecture is exactly ABGHV's por. It is: definition quoted in 1.1.

---------------------------------------------------------------------------------------------------------------

## 6. Roots of unity: finite-dimensional formulation and sharp constant

### 6.1 Extremal formulation (exact)
Let \(\ell_k=(2\pi k/n,2\pi(k+1)/n)\) and \(V_n=\{y\in\mathbb R^n:|y_k|\le1,\ \sum_ky_k=0\}\). By \(b_0=b_2\) and the
\(\mathcal A\)-reformulation (or Vymenets (3.1)):
\[ b_0(\mathcal E_n)=\max_{y\in V_n}P_n(y),\qquad P_n(y)=\min\Big\{\max(\|\varphi\|_\infty,\|\tilde\varphi\|_\infty):\ \varphi\in\mathcal A,\ \tfrac n{2\pi}\int_{\ell_k}\tilde\varphi=y_k\ \forall k\Big\}. \]
- \(P_n\) is a norm on \(\{\sum y=0\}\), so the maximum is attained at a vertex of \(V_n\): for \(n\) even, all
  \(y_k=\pm1\) with \(n/2\) of each sign.
- Harmonic form: interpolate 1-Lipschitz data \(F|_{\mathcal E_n}\) (\(F(1)=0\), \(|F'|\le1\)) by \(u\in\mathcal H^1\)
  minimizing \(\max(\|D_\tau u\|_\infty,\|D_nu\|_\infty)\). Here \(y_k\) is the slope of the data on \(\ell_k\).
- Dual: \(b_0(\mathcal E_n)=\max_s\frac{\min_c\sum_k|s_k-c|\,(2\pi/n)}{N(s)}\), where
  \(N(s)=\inf_{h,c'}(\|h\|_1+\|s-\tilde h-c'\|_1)\) and \(s\) ranges over step functions on the \(\ell_k\).
- The conjectured worst case is two-block data (\(+1\) on \((0,\pi)\), \(-1\) on \((\pi,2\pi)\)). That LP has the
  symmetry \(\varphi\) even, \(\tilde\varphi\) odd, odd frequencies only.

### 6.2 Known (Vymenets Thm 2)
\(C_1\log(n+1)\le b_0(\mathcal E_n)\le C_2\log(n+1)\) (PROVED, literature).

### 6.3 NEW: sharp constant [CONDITIONAL]
\[ \tfrac2\pi\log n-\tfrac2\pi\log\log n-O(1)\ \le\ b_0(\mathcal E_n)\ \le\ \tfrac2\pi\log n+O(1). \]
- *Lower bound.* Apply Lemma 1 with \(h=P_r/2\pi\) (Poisson kernel, \(\|h\|_1=1\)),
  \(\tilde h=Q_r/2\pi\) with \(Q_r(t)=\frac{2r\sin t}{1-2r\cos t+r^2}\), and \(s=\) the arc averages of \(\tilde h\).
  - \(\|s\|_1=\frac2\pi\log\frac{1+r}{1-r}\), because \(Q_r>0\) on \((0,\pi)\).
  - \(\|s-\tilde h\|_1\le\frac{\pi}{n}\,\mathrm{TV}(\tilde h)=\frac{4r}{n(1-r^2)}\approx\frac2K\) for \(1-r=K/n\).
  - Taking \(K=\log n\) gives the bound.
- *Upper bound.* Vymenets' linear extension \(g=\sum_ky_k\psi_k\) with a fixed symmetric \(C^2\) bump of mean 1
  on each arc. Then \(\tilde\psi_k(x)=\frac1n\cot\frac{x-c_k}2+O(n^{-3}|x-c_k|^{-3})\), and the sum over \(k\) is a
  Riemann sum of \(\frac1{2\pi}\int_{|t|>\pi/n}|\cot\frac t2|\,dt=\frac2\pi\log n+O(1)\).
- **Result:** \(\lim_{n}b_0(\mathcal E_n)/\log n=2/\pi\), i.e. \(b_0(\mathcal E_n)\sim\frac2\pi\log\frac1{\mathrm{por}\,\mathcal E_n}\).

---------------------------------------------------------------------------------------------------------------

## 7. Numerics   [NUMERICAL]

### 7.1 Porosity (exact algorithm for finite sets, `code/common.py::porosity`, `code/porosity_check.py`)
Truncations used enough dyadic blocks (\(B\ge6+\log_2(1/\delta)\)) that the artificial inner gap never realizes
the infimum.

| Set | por (computed) |
|---|---|
| grid(N), N = 2..256 | \(1/(4N+2)\) to machine precision: 1/10, 1/18, ..., 1/1026 |
| Cantor-filled, \(\delta\) = 0.4, 0.2, 0.1, 0.05, 0.025 (depth 7) | \(\delta/6\) |
| \(\mathcal E_n\) | \(1/n\) |

### 7.2 Certificates for Families A and B (`code/certificate.py`, `code/summary_tables.py`)
\(e_\infty\) is the exact limit (\(J\to\infty\)) of \(\|s-g\|_1/\|g\|_1\), computed per block in the scale-invariant
kernel with mpmath; the lower bound is \(b_0\ge1/e_\infty\).

| N | por | \(\log(1/\mathrm{por})\) | \(e_\infty\) | LB \(=1/e_\infty\) | LB·por | LB / \(\log(1/\mathrm{por})\) |
|---|---|---|---|---|---|---|
| 2 | 1/10 | 2.303 | 8.90e-2 | 11.24 | 1.124 | 4.9 |
| 4 | 1/18 | 2.890 | 4.49e-2 | 22.26 | 1.237 | 7.7 |
| 8 | 1/34 | 3.526 | 2.25e-2 | 44.40 | 1.306 | 12.6 |
| 16 | 1/66 | 4.190 | 1.13e-2 | 88.74 | 1.345 | 21.2 |
| 32 | 1/130 | 4.868 | 5.64e-3 | 177.46 | 1.365 | 36.5 |
| 64 | 1/258 | 5.553 | 2.82e-3 | 354.90 | 1.376 | 63.9 |
| 128 | 1/514 | 6.242 | 1.41e-3 | 709.79 | 1.381 | 113.7 |
| 256 | 1/1026 | 6.933 | 7.04e-4 | 1419.57 | 1.384 | 204.7 |

\(1/e_\infty=8\log2\cdot N\) to 4 digits; LB·por tends to \(2\log2\).

| δ | por = δ/6 | \(e_\infty\) | LB \(=1/e_\infty\) | LB·δ² | LB·por² | LB / \(\log(1/\mathrm{por})\) |
|---|---|---|---|---|---|---|
| 0.4 | 0.0667 | 3.26e-2 | 30.7 | 4.91 | 0.136 | 11.3 |
| 0.2 | 0.0333 | 9.87e-3 | 101.4 | 4.06 | 0.113 | 29.8 |
| 0.1 | 0.0167 | 2.83e-3 | 353.8 | 3.54 | 0.098 | 86.4 |
| 0.05 | 0.00833 | 7.70e-4 | 1299.4 | 3.25 | 0.090 | 271.4 |
| 0.025 | 0.00417 | 2.03e-4 | 4919.9 | 3.08 | 0.085 | 897.7 |

**Finite-J check** with the true kernel \(\cot(t/2)\) and the true \(h\), for grid(16) on blocks \(1..J\):

| J | \(\|g\|_1\) | \(\|s-g\|_1\) | \(\|h\|_1\) | LB |
|---|---|---|---|---|
| 5 | 13.7 | 0.158 | 8.90 | 1.51 |
| 20 | 55.3 | 0.627 | 10.56 | 4.94 |
| 80 | 221.6 | 2.501 | 10.57 | 16.96 |
| 160 | 443.4 | 5.001 | 10.57 | 28.49 |

- For J = 160 the truncated set has 5121 points and \(b_0\ge28.5\) (rigorous given Lemma 1, up to quadrature
  accuracy). Its porosity is 1/66 (NUMERICAL). It is a subset of \(E^{(16)}\), whose porosity is 1/66 (7.1; the
  10-block truncation represents the infinite set), so its porosity is \(\ge1/66\). It also contains the extremal
  arc of 5.3(i), so its porosity is \(\le1/66\).
- \(\mathcal E_{66}\) has the same porosity, and \(b_0(\mathcal E_{66})\le\) UB\(_{\rm lin}\approx3.75\)
  (interpolated from the n = 64 and n = 128 rows below).

### 7.3 Roots of unity (`code/roots_of_unity.py`, `code/sharp_roots.py`)
Columns:
- LB\(_{\cot}\): Lemma 1 with the truncated cot pair.
- LB\(_{P}\): Lemma 1 with the Poisson pair, \(1-r=K/n\), best \(K\).
- LP: \(P_n\)(two-block \(y\)), symmetry-reduced, with \(8n\) odd frequencies and a \(16n\)-point grid on
  \([0,\pi/2]\). Values in brackets use \(24n\) frequencies and a \(48n\)-point grid.
- UB\(_{\rm lin}\): exact operator norm of the linear bump extension (FFT), best of 8 bumps.

| n | LB\(_{\cot}\) | LB\(_{P}\) | LP (two-block) | UB\(_{\rm lin}\) | \(\frac2\pi\log n\) |
|---|---|---|---|---|---|
| 8 | 0.711 | 1.137 | 1.746 | 2.404 | 1.324 |
| 16 | 1.007 | 1.425 | 2.055 [2.044] | 2.845 | 1.765 |
| 32 | 1.311 | 1.710 | 2.398 [2.383] | 3.286 | 2.206 |
| 64 | 1.604 | 2.031 | 2.767 [2.745] | 3.727 | 2.648 |
| 128 | 1.901 | 2.372 | 3.155 | 4.168 | 3.089 |
| 256 | 2.193 | 2.711 | - | 4.610 | 3.530 |
| 512 | 2.489 | 3.050 | - | 5.051 | 3.971 |
| 2^20 | - | 7.088 (K=12) | - | (fit: 9.90) | 8.825 |

- Both rigorous bounds grow like \(\log n\): UB\(_{\rm lin}\approx0.6366\log n+1.08\), slope \(2/\pi\).
- LB\(_P/\log n\) creeps up (0.489 at \(n=2^{12}\), 0.511 at \(2^{20}\)) towards \(2/\pi\), as predicted by
  \(\mathrm{err}\approx1/K\).
- LP \(-\frac2\pi\log n\) decreases (0.42, 0.28, 0.18, 0.10, 0.07). This is consistent with
  \(b_0(\mathcal E_n)=\frac2\pi\log n+o(\log n)\).

Run times: certificate 9 s; porosity 1.4 s; roots_of_unity 60 s; sharp_roots 100 s; LP refinement 160 s.

---------------------------------------------------------------------------------------------------------------

## 8. Top 3 feasible new-result ideas (with ~40 h feasibility)

1. **Disproof of the ABGHV/Vymenets conjectures** (Theorems A, B and consequences 5.5; Proposition C).
   - Status: complete elementary proof sketch here; numerics agree.
   - Work left: a rigorous write-up of about 4 pages (sharpen the porosity constants, give a clean proof of the
     uniform \(\|h\|_1\) bound or cite Sublemma 1), then hostile audit and blind reconstruction.
   - Feasibility: **very high (6-10 h)**. Value: answers the "remains open" question of ABGHV 0.3.2 in the
     negative and kills both Vymenets conjectures.
2. **Sharp asymptotics for roots of unity:** \(b_0(\mathcal E_n)=\frac2\pi\log n+O(\log\log n)\) (6.3), possibly
   improved to \(O(1)\) with an LP-guided certificate.
   - Companion question: the sharp constant in \(\gamma_{A^1}(\mathcal E_n)\asymp n\) (Vymenets Thm 3). His
     lower bound uses one explicit test function and a discrete-Fourier upper bound, so a sharp constant looks
     accessible.
   - Feasibility: **high (8-15 h)**. This upgrades the catalog's proposed special case, which is already known,
     to a genuinely new statement.
3. **The true order of \(M(\delta)=\sup\{b_0(E):\mathrm{por}E\ge\delta\}\).**
   - We have \(M(\delta)\gtrsim\delta^{-2}\). The goal is an explicit upper bound \(M(\delta)\lesssim\delta^{-K}\),
     ideally \(\delta^{-2}\), via an "honest harmonic proof" (ABGHV 1.5.1): a scale-by-scale dipole correction in
     the gaps, or the dual inequality \(\mathrm{dist}_{L^1}(s,\mathbb R)\lesssim\delta^{-2}N(s)\) for porous step
     functions.
   - Stretch goal: the two-sided multi-scale characterization (CONJECTURE in 5.6), whose lower half is
     Proposition C.
   - Feasibility: **medium-low** for the sharp \(\delta^{-2}\) in 40 h; **medium** for some explicit polynomial
     bound. No explicit bound exists in print, so any explicit bound is new.

Feasibility of the originally proposed special case (\(b_0(\mathcal E_n)\lesssim\log n\)): **not a target**. It is
Vymenets 1995 Thm 2, a one-page elementary proof.

---------------------------------------------------------------------------------------------------------------

## 9. Notes for the coordinator
- Catalog ZB-056 says "72h: very plausible to prove b_0(E_n) ≲ log n for the roots of unity (explicit Fourier
  construction)" and "This is a new special case of the conjectured upper bound." This is not new: it is Vymenets
  1995 Thm 2 (Algebra i Analiz 7:4, p. 141). Please amend.
- The catalog's "follow-ups found" (Zap. POMI 222 and the 1994 Bordeaux thesis) are checked in Section 2; neither
  goes beyond [Vy].
- The catalog quote of the 0.3.2 display uses "c_k(E)". The scan indeed shows "c_k(E)", presumably a misprint for
  b_k(E).
- Recommended next step: open `targets/abghv-interp/NOTE.md` with Theorems A, B, C, 6.3 as the claims to audit.
  The audit should focus on Lemma 1 and the uniform \(\|h\|_1\) bound; everything else is elementary.
