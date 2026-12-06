# bck-sign: deep status (Bourgain–Clozel–Kahane, Ann. Inst. Fourier 2010: the sign uncertainty constants)

Written 2026-12-05, finished about 13:25 PT, by the deep-status worker (role: prompts/DEEP_STATUS.md). Catalog ID: LD-003 (catalog/attributions_from_abstracts.md, shortlist #6).
Source: J. Bourgain, L. Clozel, J.-P. Kahane, "Principe d'Heisenberg et fonctions positives", Ann. Inst. Fourier (Grenoble) 60 (2010), no. 4, 1215–1232, doi:10.5802/aif.2552 (open access). Also arXiv:0811.4360. Manuscript received 1 Dec 2008, accepted 15 May 2009.
Text: /agent/work/bck/bck2010.pdf, text layer bck2010.txt, page images pg-01.png … pg-19.png (pg-02 is journal p. 1215). The text layer merges the roman $B_d$ and the script $\mathcal B_d$; every quote that involves them was checked against the page images.
Downloads and scripts: /agent/work/bck/ (not committed). This holds TeX sources of 30 later papers under src/<arXiv id>/, the 2026 report tenadv.pdf, Cohn's 2025 slides cohn_slides3.pdf, and lp_laguerre.py, kop.py and arxq.py (see §9).

**Tags.** No claim below is PROVED in the PROTOCOL sense.
- ELEMENTARY: a few-line argument, checked by me only (§4.3).
- NUMERICAL: floating-point evidence only (§3.3, §6, §9).

Everything else is quoted or cited from the literature.

## 0. Verdict

**LD-003 (the BCK constant): PARTIALLY SOLVED. The exact value is known only for $d=12$ and is open in every other dimension. In $d=1$ it is now pinned to within about 0.1% by computer-assisted proofs from Oct–Dec 2026.**

1. **BCK's Problem** (infimum of $a_fa_{\hat f}$, i.e. $B_d=\mathbb A_+(d)^2$).
   - SOLVED only for $d=12$: $\mathbb A_+(12)=\sqrt2$ (Cohn–Gonçalves, Invent. Math. 217 (2019)).
   - STILL OPEN for every $d\ne 12$.
   - Rigorous $d=1$ bounds as of 5 Dec 2026: $0.5503<\mathbb A_+(1)\le 0.5508994$, i.e. $0.30283<B_1\le 0.30349006$ (§3.2).
     - The upper bound is Lean-checked.
     - The lower bound $0.5502$ has Lean proofs (Tomar). The $0.5503$ certificate of 5 Dec has so far passed only the first of Tomar's two checkers.
   - For $2\le d\le 11$, the rigorous lower bounds are 21–32% below the upper bounds. For example, $0.5302\le\mathbb A_+(2)\le 0.756207$ (§3.3).
2. **BCK's $L^1$ versus Schwartz remark (p. 1218).**
   - Settled for $d=1$ by Gonçalves–Oliveira e Silva–Ramos (GOeSR, J. Geom. Anal. 2021): $\mathbb A_+(1)=\mathbb A_+^{\mathcal B}(1)=\mathbb A_+^{\mathcal S}(1)$, where $\mathcal B$ means bandlimited.
   - For $d=12$ the Schwartz half holds because the minimizer is an explicit Schwartz function. The same is true for the $-1$ cases $d=1,8,24$ (GOeSR 2021, §1).
   - Open otherwise (GOeSR Conjecture 1).
3. **BCK's remark that the value $X(d)=d/2+1$ of (3.5) might be optimal for $d\ge2$ (pp. 1225–1226; quoted in §1).**
   - Read as a statement about $B_d$, it is false. The Cohn–Gonçalves 2019 table gives $B_2\le0.756207^2=0.5718<2/\pi=0.6366$ and $B_{12}=2<7/\pi$.
   - Read literally, it is about the test family $g_a$, which has no current interest.
4. **BCK's §4 question** (a restriction on discriminants): BCK answer it themselves on the same page. It is not open.
5. **Extremizers.** BCK do not ask about them.
   - Existence is known: Gonçalves–Oliveira e Silva–Steinerberger (GOeSS) 2017 for $+1$, and Cohn–Gonçalves (CG) 2019 for $-1$.
   - The fine structure of the $d=1$ extremizer is OPEN: whether it vanishes identically on intervals (GOeSR conjecture), and whether it can be eventually positive (CG believe not).
6. **The $-1$ analogue** (Cohn–Gonçalves 2019).
   - Exact for $d=1,8,24$, with values $1,\sqrt2,2$.
   - $d=2$ is conjectured to be $(4/3)^{1/4}$.
   - Open otherwise.
7. **Asymptotics.**
   - $\lim\mathbb A_\pm(d)/\sqrt d=1/\pi$ is claimed in a 2026 report, "Ten Advances in Mathematics and Theoretical Computer Science" (Ch. 1, Thm 1.2). It is not refereed.
   - Lee (arXiv:2608.15415) and Edwin (arXiv:2611.08224) cite it as proved.
8. **Recommendation.**
   - Do not join the $d=1$ decimal race. There have been five certified contributions in $d=1$ since Aug 2026 (§3.2):
     - Chung–Du–Wesley;
     - an online proof-repository entry;
     - Tomar (code repository created 21 Oct 2026);
     - a Lean project improving on Tomar;
     - a lower-bound certificate dated today, 5 Dec.
   - The best new-result target is certified lower bounds for $\mathbb A_+(2)$ and $\mathbb A_+(3)$, via a radial port of Tomar's 2026 certificate method (§6, Idea 1). Cohn's 2025 lecture lists exactly this as an open question: "Open question: matching lower bounds".

## 1. Source statements (verbatim, with translations)

The Fourier pair is fixed on p. 1216: $\hat f(y)=\int_{\mathbb R}f(x)e^{-2i\pi xy}\,dx$ for $f\in L^1(\mathbb R)$. This is the $e^{-2\pi i x\xi}$ normalization used by every later paper. Translations are mine.

- **Résumé (p. 1215):** « On décrit un problème naturel concernant la transformation de Fourier. Soient f , f̂ deux fonctions associées par celle-ci, positives pour |x| ⩾ a et nulles en zéro. Quelle est la borne inférieure pour a? En dimension supérieure, même question, l'intervalle étant remplacé par la boule de rayon a. On montre l'existence d'une borne inférieure strictement positive, qui est estimée en fonction de la dimension. La dernière section montre que cette question est naturellement liée à la théorie des fonctions zêta. »
- **Authors' English abstract (p. 1215), verbatim:** "We consider a natural problem concerning Fourier transforms. In one variable, one seeks functions f and f̂, both positive for |x| ⩾ a and vanishing at 0. What is the lowest bound for a ? In higher dimension, the same problem can be posed by replacing the interval by a ball of radius a. We show that there is indeed a strictly positive lower bound, which is estimated as a function of the dimension. In the last section the question, and its solution, are shown to be naturally related to the theory of zêta-functions."
  - The abstracts say "nulles en zéro" / "vanishing at 0". The body uses $f(0)\le0$, $\hat f(0)\le0$ and then reduces to $f(0)=0$.
- **Introduction (p. 1216):** « Nous introduisons dans cet article une autre donnée que la concentration, à savoir la positivité hors d'un voisinage de zéro. Cela ne donnerait rien de nouveau si nous n'ajoutions la condition, pour les deux fonctions, d'être négatives en zéro. Les voisinages de zéro hors desquels les fonctions sont positives peuvent-ils être arbitrairement petits ? Nous verrons que la réponse est négative. »
  - Translation: "In this paper we introduce a datum other than concentration, namely positivity outside a neighbourhood of zero. This would give nothing new unless we added the condition, for both functions, of being negative at zero. Can the neighbourhoods of zero outside which the functions are positive be arbitrarily small? We shall see that the answer is negative."
- **Introduction (p. 1216):** « Ces résultats sont des minorations et des majorations des constantes naturelles associées au problème, que nous notons selon la dimension $B_d$ et $\mathcal B_d$. Ils sont loin d'être optimaux. »
  - Translation: "These results are lower and upper bounds for the natural constants attached to the problem, which we denote, according to the dimension, $B_d$ and $\mathcal B_d$. They are far from optimal."
- **The problem (§1, p. 1217).** The Fourier pairs considered satisfy « 1) f et f̂ sont réelles et paires, non identiquement nulles ; 2) f (0) ⩽ 0 et f̂(0) ⩽ 0 ; 3) f (x) ⩾ 0 pour x ⩾ a_f et f̂(y) ⩾ 0 pour y ⩾ a_f̂. »
  - « Problème : Quelle est la borne inférieure du produit a_f a_f̂ pour les couples de Fourier (f, f̂) vérifiant (1-3) ? »
  - « On désignera cette borne inférieure par B1 ⩾ 0 (noter que de tels couples existent à l'évidence). Nous allons montrer, ce qui n'est pas évident a priori, que B1 est strictement positif. »
  - Translation: "1) f and f̂ are real and even, not identically zero; 2) f(0) ≤ 0 and f̂(0) ≤ 0; 3) f(x) ≥ 0 for x ≥ a_f and f̂(y) ≥ 0 for y ≥ a_f̂. Problem: what is the infimum of the product a_f a_f̂ over Fourier pairs (f, f̂) satisfying (1–3)? We denote this infimum by B1 ≥ 0 (note that such pairs obviously exist). We shall show, which is not obvious a priori, that B1 is strictly positive."
- **Reduction (pp. 1217–1218).** BCK set $A(f)=\inf\{x>0: f(]x,\infty[)\subset\mathbb R^+\}$. Then: « On voit donc que B1 = A², A = inf A(f) la borne inférieure étant prise sur l'ensemble des fonctions f ∈ L¹(R), réelles et paires, non identiquement nulles, égales à leur transformée de Fourier, et telles que f (0) ⩽ 0. »
  - After subtracting $f(0)\gamma$ with $\gamma(x)=e^{-\pi x^2}$: « (1.1) A = inf A(f), la borne inférieure portant sur les fonctions f ∈ L¹(R) réelles, paires, non identiquement nulles, et telles que f = f̂ et f (0) = 0. »
  - Translation: "the infimum being over f ∈ L¹(R), real, even, not identically zero, with f = f̂ and f(0) = 0."
- **Schwartz versus $L^1$ (pp. 1218–1219).**
  - p. 1218: « Il n'est point évident que la borne A définie par (1.1), quand on impose de surcroît à f d'appartenir à 𝒮, coïncide avec celle définie pour f parcourant L¹. » ("It is by no means obvious that the bound A defined by (1.1), when one additionally requires f to lie in 𝒮, coincides with the one obtained when f ranges over L¹.")
  - p. 1219: « Notons 𝓑1 la constante A², où A est définie par (1.1) pour f ∈ 𝒮. On va voir que B1 et 𝓑1 diffèrent assez peu. » Result: (1.7) $B_1\le\mathcal B_1\le 2B_1$.
  - p. 1219, right after (1.5) (a smoothing argument that needs $f(0)<0$): « Noter que l'argument ne s'applique pas si f (0) = 0. »
- **$d=1$ results.**
  - Théorème 1.1 (p. 1218): $\lambda=-\inf\frac{\sin x}{x}=0{,}2172\cdots$, $A\ge\frac1{2(1+\lambda)}=0{,}4107\cdots$, $B_1\ge0{,}1687\cdots$.
  - §2 (p. 1220), on Hermite expansions: « Une combinaison linéaire convenable de h0 et h4 (telle que f (0) = 0) donne π A² ⩽ 3. Plus loin, les calculs semblent difficiles et nous n'avons pas poursuivi cette voie. » ("A suitable linear combination of h0 and h4 with f(0) = 0 gives πA² ≤ 3. Beyond that the computations seem difficult and we did not pursue this route.")
  - p. 1220, on mixtures $\int g_a\,d\tau(a)$ with $g_a(x)=a\gamma(ax)+\gamma(x/a)-(1+a)\gamma(x)$: « (Il paraît difficile de déterminer une propriété simple et caractéristique de τ assurant que (2.2) est convergente et positive à l'infini). »
  - p. 1221: (2.5) $A\le\sqrt{3/(2\pi)}$, followed by « Mais cette borne simple ne peut être la vraie valeur de A. »
  - p. 1222: « Il est vraisemblable que c'est à peu près la valeur optimale accessible par cette méthode. » « Dans tous les cas, la valeur minimale A(g_a) ainsi obtenue n'est pas la valeur (1.1) cherchée. » (2.6) $A\le0{,}63\ldots$
  - p. 1223: « Nous n'avons fait qu'un calcul très approché. Énonçons néanmoins le résultat, à comparer au théorème 1.1. » « Théorème 2.1. — On a A ⩽ 0,64 et B1 ⩽ 0,41. »
- **$d\ge2$ (§3).**
  - (3.4), p. 1224: « Bd = A², A = inf A(f), la borne inférieure étant prise sur l'ensemble des fonctions f ∈ L¹(R^d), radiales, non identiquement nulles, et telles que f = f̂ et f (0) = 0. »
  - Théorème 3.1, p. 1224: $B_d\ge\frac1\pi\big(\frac12\Gamma(\frac d2+1)\big)^{2/d}>\frac d{2\pi e}$.
  - p. 1225, with (3.5) $X(d):=\frac d2+1$ (the limit $a\to1$ of the zero $X_a$ of the $g_a$ construction, in the variable $X=\pi\|x\|^2$): « Il est donc possible que la valeur (3.5) soit optimale. Pour d = 1, ce n'est pas le cas, comme on l'a vu au §2. »
  - p. 1226, for $d=2$: « Là encore, il est possible que la borne donnée par (3.5) soit optimale. »
  - (3.11) and Théorème 3.2, p. 1226: $B_d\le\mathcal B_d\le\frac{d+2}{2\pi}$ and $B_d\ge\frac12\mathcal B_d$.
- **§4 (p. 1231):** « On peut se demander si la Proposition 4.3 implique une restriction sur les discriminants des corps tels que ζF ait un zéro réel. »
  - Same page: « Par conséquent (4.7) est automatiquement vérifié, au moins pour d assez grand. La Proposition 4.4 ne conduit donc pas à une minoration intéressante de Bd. »
  - Prop. 4.3 states $B_d\ge d|D|^{-1/d}$ when $\zeta_F$ has a zero in $]0,1[$.
- **What BCK do not say.**
  - No question about attainment, uniqueness or structure of extremizers.
  - The words « atteint », « optimal(e) » and « minimale » occur only for the classical Heisenberg inequalities (p. 1216), the auxiliary families $g_a$, or the value (3.5). None of them refers to attainment of $B_d$.
  - No numerical conjecture for $B_1$. In $d=1$ there are only the remarks above.
- **BCK's numbers in modern normalization:**
  - $0.4107\le\mathbb A_+(1)\le0.64$ ($0.1687\le B_1\le0.41$).
  - For $d\ge2$: $\pi^{-1/2}(\frac12\Gamma(\frac d2+1))^{1/d}\le\mathbb A_+(d)\le\sqrt{(d+2)/(2\pi)}$.

## 2. Normalization dictionary

| object | BCK 2010 | later literature |
|---|---|---|
| last sign change | $A(f)=a_f$ | $r(f)$ (CG, GOeSR, Lee, Edwin); $A(f)$ (GOeSS, Tomar) |
| main constant | $B_d=\inf A(f)A(\hat f)=A^2$ | $\mathbb A_+(d)=\inf\sqrt{r(f)r(\hat f)}=A=\sqrt{B_d}$ |
| $d=1$ computational constant | $B_1$ | $C=\mathbb A_+(1)^2$: "$C_{6.11}$" (Problem 6.11 of Georgiev–Gómez-Serrano–Tao–Wagner), "$C_{\rm SU}$", and constant 93 ($C_{93}$) of Tao's online table of optimization constants |
| Schwartz version | $\mathcal B_d$ | $\mathbb A_+^{\mathcal S}(d)^2$ (GOeSR) |

- The problem reduces to radial $g=\hat g$ with $g(0)=0$ that are eventually $\ge0$ (BCK (1.1)/(3.4); CG Problem 1.1). Extremizers exist (GOeSS Thm 3).
- Tomar 2026, Lemma 2.4: the variant in Problem 6.11 (strict inequalities at $0$, complex values allowed, $\hat f\in L^1$ not assumed) has the same value $C=\mathbb A_+(1)^2$.
- **The $-1$ problem** (CG 2019). $f,\hat f\in L^1$, $f$ even and real, $f$ eventually $\ge0$ while $\hat f(0)\le0$, and $\hat f$ eventually $\le0$ while $f(0)\ge0$. Set $\mathbb A_-(d)=\inf\sqrt{r(f)r(\hat f)}$. Equivalently, $\mathbb A_-(d)=\inf r(g)$ over $g\ne0$ with $\hat g=-g$, $g(0)=0$, $g$ eventually $\ge0$ (CG Problem 1.3).
- **Correction to the task prompt:** CG 2019 proved $d=12$ for the $+1$ (BCK) problem. The $-1$ problem is known exactly for $d=1,8,24$.

## 3. The $+1$ problem (BCK): state of the art

### 3.1 Structure theorems and conjectures

- **Existence** (GOeSS 2017, J. Math. Anal. Appl. 451, 678–711, arXiv:1602.03366, Thm 3; CG Thm 1.4 for both signs). In every $d$ there is a radial $f=\hat f$ with $f(0)=0$ and $r(f)=\mathbb A_+(d)$. Any such $f$ vanishes at infinitely many radii $>\mathbb A_+(d)$.
  - GOeSS Thm 4: extremizers have infinitely many double roots in $(A(f),\infty)$.
  - GOeSS also remark: "in principle, it is possible for an extremizer $f$ to vanish identically in an interval $[a,b]\subset [A(f),\infty)$ and to be strictly positive for large values of its argument, although we believe that not to be the case."
- **CG 2019** (Invent. Math. 217, 799–831; arXiv:1712.04438v3), after Thm 1.4: "Except for extremal functions for $\mathbb A_+(1)$, our proof in Section 3.3 and the proof in [GOS] actually show that any extremal function cannot be eventually positive; that is, it must vanish on spheres with arbitrarily large radii, not just at infinitely many radii greater than $\mathbb A_s(d)$. We strongly believe that this is the case for $\mathbb A_+(1)$ as well."
  - In CG quotes, TeX cross-references are rendered as numbers in the arXiv v3 numbering; [GOS] is their key for GOeSS.
- **CG 2019, $d=1$:** "relatively simple explicit formulas show that $\mathbb A_-(1)=1$, while $\mathbb A_+(1)$ remains a mystery."
- **CG 2019, $d\le2$:** "Another mystery is the behavior of $\mathbb A_+(d)$ for $d \le 2$." Also: "For $d \le 2$ our numerical methods perform poorly, for the reasons described below."
- **CG 2019, Proposition 2.4** (numbering of arXiv v3). Let $s=\pm1$, $0<\rho_0<\rho_1<\cdots$ with $\rho_{j+1}/\rho_j\to1$, and $c_j>0$. Suppose every radial Schwartz $f$ satisfies $f(0)+s\hat f(0)=s\sum_j c_jf(\rho_j)+\sum_jc_j\hat f(\rho_j)$. Then $\mathbb A_s(d)\ge\rho_0$.
  - Conjecture 2.5: "For each $s = \pm 1$ and $d \ge 1$ except perhaps $(s,d)=(1,1)$, there is a summation formula that proves a sharp lower bound for $\mathbb A_s(d)$ via Proposition 2.4." Known only in the exact cases.
  - CG's example right after Prop. 2.4: "for $k\ge 2$, the summation formula coming from the Eisenstein series $E_{2k}$ proves that $\mathbb A_{(-1)^{k-1}}(4k) \ge \sqrt{2}$". This gives $\mathbb A_+(20),\mathbb A_+(28)\ge\sqrt2$ and $\mathbb A_-(16)\ge\sqrt2$, all now superseded (§3.3, §4.2).
- **CG 2019, numerics conjecture (Conjecture 4.1):** "For $3 \le d \le 32$, the upper bounds for $\mathbb A_+(d)$ and $\mathbb A_{-}(d-4)$ in Table 4.1 are sharp, except for an error of at most $1$ in the last decimal digit shown."
  - For $d\le2$ (CG §4): "In Table 4.1 we have reported the bound using $k=5$ for $d\le 2$." Here $k$ is the number of prescribed double roots. For $d=3$ they use $k=27$, and for $d\ge4$ they use $k=32$.
  - On rigor: "we have used exact rational arithmetic to prove all the numerical upper bounds for $\mathbb A_s(d)$ we report in this paper."
- **GOeSR 2021** ("On regularity and mass concentration phenomena for the sign uncertainty principle", J. Geom. Anal. 31, 6080–6101; arXiv:2003.10765).
  - Theorem 1: $\mathbb A_+(1)=\mathbb A_+^{\mathcal B}(1)=\mathbb A_+^{\mathcal S}(1)$. The proof shows that $d=1$ minimizers are strictly negative on a punctured neighbourhood of $0$.
  - For $d>1$: $\mathbb A_+^{\mathcal S}(d)\le(2-\delta_d)\mathbb A_+(d)$.
  - Conjecture 1: "For any $s\in\{+,-\}$ and $d\geq 1$, it holds that $\mathbb{A}_s(d) =\mathbb{A}_s^{\mathcal B}(d) =\mathbb{A}_s^{\mathcal{S}}(d)$."
  - Status in their words: "For other combinations of signs and dimensions, barely anything is known about regularity properties of near-minimizers for $\mathbb{A}_s(d)$, and the following conjecture remains open in its full generality."
- **GOeSR 2023** ("New sign uncertainty principles", Discrete Anal. 2023, Paper No. 9; arXiv:2003.10771).
  - Conjecture: "$\mathbb A_+(1)<0.555$. Moreover, any minimizer for $\mathbb A_+(1)$ vanishes identically in a sequence of nonempty intervals after the last sign change".
  - Also: "To the best of our knowledge, these are the only dimensions for which even a guess of the actual solution exists, all other dimensions remaining for the most part entirely mysterious."
  - The first sentence of the conjecture was proved in 2026 (§3.2). The second is open. Tomar 2026: "the second, about the zeros of minimizers, remains open."
- **Cohn–Dong–Gonçalves** (arXiv:2210.01684, 2022): "polynomials whose degree is sublinear in the dimension cannot improve asymptotically on those of degree at most three."
- **Asymptotics.**
  - BCK plus BCK-type upper bounds give $\frac1{\sqrt{2\pi e}}\le\liminf\frac{\mathbb A_+(d)}{\sqrt d}\le\limsup\frac{\mathbb A_+(d)}{\sqrt d}\le\frac1{\sqrt{2\pi}}$.
  - Edwin, Proc. AMS 154 (2026) 3329–3338 (arXiv:2505.15994): $\liminf\mathbb A_\pm(d)/\sqrt d\ge\frac1{2\sqrt\pi}$, with an explicit bound $\sqrt d/(2\sqrt\pi)$ for $d\ge5$.
  - The 2026 report "Ten Advances in Mathematics and Theoretical Computer Science" (Ch. 1, Thm 1.2) claims $\lim\mathbb A_\pm(d)/\sqrt d=1/\pi$. This was CG Conjecture 1.5 for equality of the two limits, plus the value $1/\pi$ conjectured by Afkhami-Jeddi–Cohn–Hartman–de Laat–Tajdini. Its lower-bound step (Prop. 3.7) holds only for $d\ge d_0(c)$ with $d_0(c)$ unspecified, so it gives no bound in any fixed dimension. Its Appendix A (Prop. A.1) claims $\mathbb A_+(d)<\mathbb A_-(d)$ for all $d$.
  - Edwin II (arXiv:2611.08224, Nov 2026) refines the $L^2$–$L^1$ method. His Table 1 gives certified lower bounds, valid for both signs, at selected $4\le d\le100$: every $d$ up to 20, then even or every fourth $d$.
- **Explicit constructions in special dimensions.**
  - Feigenbaum–Grabner–Hardin (arXiv:1907.08558) construct Fourier eigenfunctions with prescribed double zeros "for all dimensions divisible by $4$", via modular and quasimodular forms. Lee's 2026 bound uses them.
  - Lee (arXiv:2608.15415, Aug 2026): $\mathbb A_+(d)\le\sqrt{2\lfloor d/16\rfloor+2}$ for $4\mid d$, strict unless $d=12$. His abstract: it "improves the previously best known bound $\sqrt{(d+2)/(2\pi)}$ for all $d \ge 52$ divisible by $4$".
- **Variants, not the BCK constant:**
  - Gorbachev–Ivanov–Tikhonov ("Generalized Logan's problems", bandlimited functions; arXiv:1904.11328).
  - Carneiro–Quesada-Herrera ("Generalized sign Fourier uncertainty"; arXiv:2006.00959).
  - Carneiro–Ismoilov–Ramos (de Branges spaces; arXiv:2408.01186).
  - Ismoilov (trigonometric polynomials; arXiv:2606.02299).
  - GOeSR 2023 (discrete and periodic versions).
  - Ghobber–Jaming (arXiv:1206.1195) is about integral-operator uncertainty principles. It does not treat the sign problem (checked).

### 3.2 $d=1$: timeline of rigorous bounds ($C=\mathbb A_+(1)^2=B_1$)

| date | source | lower $\mathbb A_+(1)$ | upper $\mathbb A_+(1)$ | method, rigor |
|---|---|---|---|---|
| 2010 | BCK Thm 1.1, Thm 2.1 | 0.4107 | 0.64 | analytic; the upper bound is a "calcul très approché" |
| 2017 | GOeSS Thm 2 | 0.45 (0.453 remarked) | $\sqrt{0.353}\approx0.5941$ | rearrangement; explicit function |
| 2019 | CG Table (k = 5 double roots) | — | 0.572990 | exact rational arithmetic |
| 2025 | Novikov et al. arXiv:2506.13131; Georgiev–Gómez-Serrano–Tao–Wagner arXiv:2511.02864 (published in PNAS 123 (2026) no. 40, e2536158123), Problem 6.11 | — | $\sqrt{0.321591}\approx0.5671$ | computer search over prescribed double roots in the Laguerre basis |
| Aug 2026 | Chung–Du–Wesley arXiv:2608.23691 §6.5 | — | $\sqrt{0.3089}\approx0.5558$ | degree-226 polynomial with exact rational coefficients; the authors state that their findings were checked in Lean |
| late 2026, date not recorded | online proof-repository entry "New certified upper bounds for the sign-uncertainty constant and the first autocorrelation constant" | — | 0.552791 ($C\le0.305578$) | $L_{2j}^{(-1/2)}$, $j\le300$; per the entry, "Lean verifies only the sign pattern of $P$" |
| Oct–Nov 2026 | T. S. Tomar, "Bounds for the sign uncertainty constant in dimension one" (details below the table) | **0.5502** (0.5485 without cosines) | **0.5509** | weight built from 530 Gaussian pairs, 5 cosines and a Fredholm correction on $[-r,r]$; ball arithmetic (Arb); Lean 4 proofs |
| 2026 | "BCK Sign Uncertainty Lean 4 Project", "A Lean 4 upper bound for the one-dimensional sign uncertainty constant", Zenodo v1.0.0, doi:10.5281/zenodo.24581721 | — | **0.5508993** ($C\le 151745029530798611/5\cdot10^{17}=0.3034900590\ldots$) | degree-16384 rational Laguerre polynomial; Lean |
| 5 Dec 2026 | B. Abi-Farah, "Certificate: lower bound $A_+(1)>0.5503$ for the one-dimensional sign uncertainty constant", Zenodo, doi:10.5281/zenodo.24854388 | **0.5503** ($C>0.30283009$) | — | Tomar's format; passes Tomar's first checker. Per Tao's table, the second checker's "main $W$ stage has not yet been run to completion" |

- **Tomar's paper: where to find it.**
  - Tao's table cites "Zenodo preprint, version 6 (2026)" and links doi:10.5281/zenodo.23716092.
  - The paper's data-availability statement gives the archive doi:10.5281/zenodo.23716093.
  - An online preprint-platform listing dated 15 Nov 2026 points to a Zenodo version 7, doi:10.5281/zenodo.24644932.
  - His code repository was created on 21 Oct 2026.
  - I read the v6 text.

- **Current enclosure:** $0.5503<\mathbb A_+(1)\le0.5508994$. The upper bound is Lean-checked. The lower bound is 0.5502 with Lean and 0.5503 by the newest certificate.
- **Numerical expectations.**
  - GOeSR 2023 §6.1, conditional on their conjecture on the discrete problem (Conjecture 3.4 in Tomar's citation): "A least squares fit for the data shows that actually $q_+(k)\approx 0.882-3.348k+1.65 k^2$, which under Conjecture [3.4] suggests that $\mathbb A_+(1)\approx 0.550$."
  - In the same section they consider a golden-ratio guess $\mathbb A_+(1)=(2\varphi)^{-1/2}=0.5558\ldots$. They argue against it conditionally, assuming a monotonicity property and their conjecture. The 2026 upper bound $0.5509$ now rules it out rigorously.
- **Tomar's floating-point remarks.**
  - His cutting-plane LPs: "these runs only indicate that the families leave little room beyond r = 0.5502".
  - His weight satisfies $W<0.0015$ at most points of [1.07, 2.14], [3.12, 3.84], [5.01, 5.66] and [6.87, 7.43]. He says: "This is consistent with the prediction of [8, Conjecture 1.7] that extremizers vanish identically on a sequence of intervals beyond the last sign change." His [8] is GOeSR 2023.
- **Restricted families.** Several 2025–26 agent-optimization preprints report $C\approx0.343$–$0.352$ in restricted Hermite-type families: arXiv:2510.26144 (0.3521), 2602.16805 (0.3482), 2608.14354 (0.3433), 2611.08483 (0.3521). All are superseded.

### 3.3 Table: $+1$ problem, small $d$ (values of $\mathbb A_+(d)$)

| d | best rigorous lower | source | best rigorous upper | source | numerics / conjecture |
|---|---|---|---|---|---|
| 1 | 0.5503 (0.5502 Lean) | Abi-Farah 2026 / Tomar 2026 | 0.5508994 (0.5509 Tomar) | Lean project 2026 | truth in (0.5503, 0.5509]; GOeSR fit ≈ 0.550 |
| 2 | 0.5302 | GOeSS 2017 (λ-theorem) | 0.756207 | CG 2019 (k = 5) | **≈ 0.75521** (NUMERICAL, this worker, §6/§9); CG: d ≤ 2 numerics "perform poorly" |
| 3 | 0.6034 | GOeSS 2017 | 0.887864 | CG 2019 | CG: sharp up to ±1 in the last digit; our LP gives 0.887864 |
| 4 | 0.6614 | GOeSS 2017 | 0.965953 | CG 2019 | same; our LP gives 0.965953 |
| 5 | 0.7116 | GOeSS 2017 (Edwin II: 0.7085) | 1.036454 | CG 2019 | CG conjecture: sharp |
| 6 | 0.7860 | Edwin II 2026 | 1.101116 | CG 2019 | " |
| 7 | 0.8547 | Edwin II | 1.161109 | CG 2019 | " |
| 8 | 0.9165 | Edwin II | 1.217275 | CG 2019 | " |
| 9 | 0.9736 | Edwin II | 1.270241 | CG 2019 | " |
| 10 | 1.0278 | Edwin II | 1.320483 | CG 2019 | " |
| 11 | 1.0779 | Edwin II | 1.368375 | CG 2019 | " |
| 12 | $\sqrt2$ | CG 2019 ($E_6$ summation formula) | $\sqrt2$ | CG 2019 (modular form) | exact |
| 16 | 1.2973 | Edwin II | 1.581246 | CG 2019 | " |
| 24 | 1.5783 | Edwin II | 1.862417 | CG 2019 | " |
| 28 | 1.6998 | Edwin II | < 1.98540693489105 | CG 2019 | CG conjecture: $1.985406934891049\ldots$ (not 2) |

- **GOeSS lower bounds (computed by me).** They come from GOeSS's theorem $A(f)A(\hat f)\ge\frac1\pi\big(\frac{\Gamma(d/2+1)}{1+\lambda_d}\big)^{2/d}$ with $\lambda_d=-\inf_u\Gamma(\frac d2+1)J_{d/2}(u)/(u/2)^{d/2}$. I evaluated it in mpmath at 30 digits, with the infimum at the first zero of $J_{d/2+1}$.
  - $\lambda_2,\dots,\lambda_5=0.132279, 0.086171, 0.058619, 0.041105$.
  - The resulting bounds for $d=2,\dots,5$ are 0.530210, 0.603491, 0.661451, 0.711609, rounded down in the table.
  - GOeSS state only $\lambda_d<\frac12$ and $\lambda_d\to0$; they give no table.
  - For $d\ge6$ the GOeSS bound (0.7568 at $d=6$) is below Edwin II's.
- **Edwin II values** are the "rounded down to 4 decimal places" entries of his Table 1.
- **BCK's own bounds for $d=2,3,4$:** lower 0.3989, 0.4924, 0.5642; upper $\sqrt{(d+2)/(2\pi)}$ = 0.7979, 0.8921, 0.9772.
- **Cohn's 2025 slides** add upper bounds for $d=33$–$36$: 2.127476, 2.154577, 2.181286, 2.207618. They also say: "Aside from rounding the last digit up, all digits are probably optimal for d ≥ 3."

### 3.4 Methods that have worked

- **Upper bounds.**
  - Explicit eigenfunctions $p(2\pi|x|^2)e^{-\pi|x|^2}$ with $p\in\mathrm{span}\{L^{(d/2-1)}_{2j}\}$, using prescribed double roots plus Newton's method (CG), or LP over Laguerre or Gaussian-mixture bases (Tomar; the Lean project).
  - These are certified by exact rational root isolation or ball arithmetic, with Lean formalization in 2026.
  - Modular and quasimodular forms: CG ($d=12$), FGH, Lee.
- **Lower bounds.**
  - Mass concentration and rearrangement (BCK, GOeSS).
  - $L^2$–$L^1$ inequalities for eigenfunctions (Edwin).
  - Exact summation formulas: CG $d=12$ ($E_6$); Poisson summation for $-1$.
  - In $d=1$ only, Tomar's 2026 certified weight. He writes $g(0)=\int_O gW+\sum_kd_kg(\beta_k)+\int_I g\rho$ for self-dual $g$. Here $W=1-v+\hat\varphi$, $v$ combines Gaussian pairs $b-\hat b$ and cosines at frequencies $\beta_k\ge r$, and $\varphi$ is supported on $I=[-r,r]$ and solves $(\mathrm{Id}-K)\varphi\approx1-v$, where $K$ has kernel $\cos(2\pi xt)$ on $I$. An a-priori bound needs the Hilbert–Schmidt norm $\kappa(r)<1$; it is 0.9438 at $r=0.5502$.

## 4. The $-1$ problem (Cohn–Gonçalves): state of the art

### 4.1 Results

- **Exact values** (CG 2019, from the sphere-packing LP literature): $\mathbb A_-(1)=1$, with the minimizer $\frac{\sin^2\pi x}{(\pi x)^2}-(1-|x|)_+$ (GOeSR 2021: in $d=1$ minimizers are not unique); $\mathbb A_-(8)=\sqrt2$ (Viazovska); $\mathbb A_-(24)=2$ (Cohn–Kumar–Miller–Radchenko–Viazovska).
- **$d=2$.** CG write: "When $d=2$, it is conjectured that the optimal value of $r(g)$ is $(4/3)^{1/4}$, but no proof is known." GOeSR 2023 Conjecture: "$\mathbb A_{LP}(2)=\mathbb A_-(2)=(\frac43)^{\frac14}$". The lower bound $(4/3)^{1/4}$ does hold: it is Poisson summation over the isodual $A_2$ via CG Prop. 2.4, and CG say "The conjectured value of $\mathbb A_-(2)$ corresponds to Poisson summation over the isodual scaling of the $A_2$ lattice." What is missing is the matching function.
- **Relation to the sphere-packing LP bound.** $\mathbb A_-(d)\le$ the Cohn–Elkies LP radius: take $g=\hat f-f$. The Cohn–Elkies conjecture says they are equal. Cohn's 2025 slides: "This is true numerically for every function anyone has ever constructed."
- **Structure.** Radial extremizers exist, vanish at infinitely many radii, and are not eventually positive (CG Thm 1.4 and the remark quoted in §3.1). GOeSR 2021 add a mass-concentration theorem for near-minimizers.
- **Asymptotics.** The lower bounds of §3.1 apply to both signs, giving $\frac1{2\sqrt\pi}\le\liminf$. The Kabatiansky–Levenshtein bound via Cohn–Zhao gives $\limsup\le0.3194\ldots$. The claimed 2026 limit is $1/\pi=0.3183\ldots$.

### 4.2 Table: $-1$ problem, small $d$ (values of $\mathbb A_-(d)$)

- **Upper bounds** come from CG 2019 Table 4.1, column $\mathbb A_-(d-4)$, which CG say was "taken from" their reference [C2]: H. Cohn, "A conceptual breakthrough in sphere packing", Notices AMS 64 (2017).
  - CG write: "However, we have used exact rational arithmetic to prove all the numerical upper bounds for $\mathbb A_s(d)$ we report in this paper." Their footnote adds: "The non-sharp cases from Table 4.1 are straightforward to check rigorously". I read this as covering the $\mathbb A_-$ column too.
  - CG Conjecture 4.1 says these values are sharp to ±1 in the last digit.
- **Lattice lower bounds** are ELEMENTARY (§4.3).
- **Other $-1$ lower bounds**, all weaker here: the BCK-type volume bound $\Gamma(d/2+1)^{1/d}/(2^{1/d}\sqrt\pi)$ (CG §3.1), Edwin II's Table 1, and $\mathbb A_-(d)>\mathbb A_+(d)$ (2026 report, Prop. A.1).

| d | best rigorous lower | source | best rigorous upper | conjecture |
|---|---|---|---|---|
| 1 | 1 | Cohn–Elkies / CG | 1 | exact |
| 2 | $(4/3)^{1/4}=1.0745699$ | Poisson over $A_2$ (CG Prop. 2.4) | 1.074570 | $=(4/3)^{1/4}$ |
| 3 | 1.106682 = $(3/2)^{1/4}$ | ELEMENTARY: fcc/bcc pair $D_3,D_3^*$ | 1.141962 | sharp ±1e-6 (CG) |
| 4 | 1.189207 = $2^{1/4}$ | ELEMENTARY: $D_4$ (Edwin II: 0.6176) | 1.203808 | " |
| 5 | 1.189207 = $2^{1/4}$ | ELEMENTARY: $D_5$ (better pairs may exist) | 1.261244 | " |
| 6 | 1.277886 = $(8/3)^{1/4}$ | ELEMENTARY: $E_6$ | 1.315083 | " |
| 7 | 1.316074 = $3^{1/4}$ | ELEMENTARY: $E_7$ | 1.365923 | " |
| 8 | $\sqrt2$ | Viazovska ($E_8$ Poisson) | $\sqrt2$ | exact |
| 9 / 10 / 11 | 1.189207 = $2^{1/4}$ | ELEMENTARY: $D_9$, $D_{10}$, $D_{11}$ (better pairs likely exist; Edwin II: 0.9736 / 1.0278 / 1.0779) | 1.460307 / 1.504478 / 1.546952 | " |
| 12 | 1.519671 = $(16/3)^{1/4}$ | ELEMENTARY: Coxeter–Todd $K_{12}$ (Edwin II: 1.1266) | 1.587911 | " |
| 16 | 1.681793 = $8^{1/4}$ | ELEMENTARY: Barnes–Wall $BW_{16}$ (Edwin II: 1.2973) | 1.739328 | " |
| 24 | 2 | CKMRV (Leech Poisson) | 2 | exact |
| 28 | — | — | 2.115691 | " |

### 4.3 Lattice lower bounds for $\mathbb A_-(d)$ (ELEMENTARY; mine; needs audit)

- **Claim.** For every lattice $\Lambda\subset\mathbb R^d$ with minimal squared norms $N(\Lambda)$ and $N(\Lambda^*)$: $\mathbb A_-(d)\ge(N(\Lambda)N(\Lambda^*))^{1/4}$. Hence $\mathbb A_-(d)\ge\sqrt{\gamma'_d}$, where $\gamma'_d$ is the Bergé–Martinet constant (1989; citation details not re-verified).
- **Proof sketch.** Take $\Lambda$ of covolume 1, $\lambda>0$, $L_1=\lambda\Lambda$, $L_2=\lambda^{-1}\Lambda^*$ (so $L_1^*=L_2$). Poisson summation gives $\sum_{L_1}f=\lambda^{-d}\sum_{L_2}\hat f$ and $\sum_{L_2}f=\lambda^{d}\sum_{L_1}\hat f$. Multiply the first by $\lambda^d$ and add:
  $(1+\lambda^d)(f(0)-\hat f(0))=-\big[\lambda^d\sum'_{L_1}f+\sum'_{L_2}f\big]+\big[\lambda^d\sum'_{L_1}\hat f+\sum'_{L_2}\hat f\big].$
  - This has exactly the form required by CG Prop. 2.4 with $s=-1$: equal positive weights on $f$ and $\hat f$, and radii ratios tending to 1.
  - Hence $\mathbb A_-(d)\ge\rho_0=\min(\lambda\sqrt{N},\sqrt{N^*}/\lambda)$. Choosing $\lambda=(N^*/N)^{1/4}$ gives $\rho_0=(NN^*)^{1/4}$.
  - For $s=+1$ the same combination has the wrong signs. Lattice Poisson summation alone gives nothing for $+1$; the $d=12$ formula needs the modular form $E_6$, or a signed combination of four theta series.
- **Sanity checks.** It reproduces all known sharp values ($\mathbb Z$: 1; $E_8$: $\sqrt2$; Leech: 2) and the conjectured $(4/3)^{1/4}$. Every value lies below the CG upper bounds.
- **Lattice data used.**
  - $D_3$: $N=2$, $N^*=3/4$. $D_n$ for $n\ge4$: $2$ and $1$, since $D_n^*=\mathbb Z^n\cup(\mathbb Z^n+\frac12\mathbf 1)$ has minimal norm $\min(1,n/4)$.
  - $E_6$: $2$ and $4/3$. $E_7$: $2$ and $3/2$.
  - $K_{12}$: $4$ and $4/3$ (3-modular). $BW_{16}$: $4$ and $2$ (2-modular).
- **Possible optimality for $d\le4$** (from memory, not re-verified). For $d=2,3,4$ the pairs $A_2$, $D_3$, $D_4$ should be optimal among lattices, if Bergé–Martinet's values $\gamma'_2=2/\sqrt3$, $\gamma'_3=\sqrt{3/2}$, $\gamma'_4=\sqrt2$ are as I recall.
- **Literature status.**
  - For the $-1$ problem, CG mention Poisson summation only over $\mathbb Z$, $E_8$, Leech and the isodual $A_2$.
  - For $+1$ they record Elkies's remark that the $E_6$ formula is a linear combination of Poisson summation over $D_{12}$, $D_{12}^*$, $D_{12}/\sqrt2$ and its dual. So combining a lattice with its dual is standard.
  - Edwin II's 2026 table, the only published small-$d$ lower bounds for $\mathbb A_-$ that I found, is much weaker.
  - These bounds are probably folklore, but I found no statement for $d\notin\{1,2,8,24\}$. Search the Cohn–Elkies and Cohn–Triantafillou literature before claiming them.

## 5. What is open, precisely

1. **Exact value of $\mathbb A_+(d)=\sqrt{B_d}$** for every $d\ne12$.
   - $d=1$: interval $(0.5503,0.5508994]$. No closed form is conjectured; CG exclude $(1,1)$ from their summation-formula conjecture.
   - $d=2$: $[0.5302,0.756207]$.
   - $3\le d\le11$: the rigorous lower bounds are 21–32% below the upper bounds, while the upper bounds are conjectured sharp to 6 digits.
2. **Matching lower bounds** in any $d\ne1,12$. Cohn 2025: "How can we obtain (nearly) matching lower bounds numerically? ... It ought to be possible via a suitable summation formula, but we don't know how to carry this out explicitly." This has been done only in $d=1$ (Tomar 2026).
3. **Structure of the $d=1$ minimizer.**
   - Does it vanish identically on intervals (GOeSR, second half)?
   - Is it not eventually positive (CG "strongly believe")?
   - Uniqueness and regularity.
4. **CG Conjecture 2.5** (sharp summation formulas): open except for the exact cases.
5. **CG table conjecture** ($3\le d\le32$, both signs): open.
6. **GOeSR Conjecture 1** ($L^1$ = bandlimited = Schwartz; BCK's p. 1218 remark).
   - Fully proved only for $(+,1)$.
   - The Schwartz equality is known for $(+,12)$, $(-,1)$, $(-,8)$, $(-,24)$, from explicit minimizers.
   - Otherwise open. GOeSR identify the obstacle in $d>1$: one can find "small, but not arbitrarily small" radii where a minimizer is negative.
7. **The $-1$ problem.** Exact values for $d\notin\{1,8,24\}$. $d=2$ (conjectured $(4/3)^{1/4}$) needs a matching extremal function adapted to the $A_2$ lattice. This is the same kind of object as the missing $d=2$ Cohn–Elkies auxiliary function. The Cohn–Elkies equality $\mathbb A_-(d)=$ LP radius is also open.
8. **Effective asymptotics.** The lower-bound step of the claimed 2026 limit holds for $d\ge d_0(c)$ with $d_0(c)$ unspecified. Explicit rates are open; Edwin II's Table 1 is the best explicit data.

## 6. What a new result would look like, and the top 3 ideas (~40 h budget)

**Calibration (NUMERICAL, this worker, §9).** I ran an LP over radial eigenfunctions $p(X)e^{-X/2}$ with $X=2\pi|x|^2$.
- For $+1$: $p=\sum_{j\le N}c_jL^{(d/2-1)}_{2j}(X)$ with $p(0)\le0$. For $-1$: odd indices $2j+1$ with $p(0)\ge0$.
- In both cases $p\ge0$ is imposed on a grid of $[X_0,X_{\max}]$, followed by bisection on $X_0$.

- It reproduces $\sqrt2$ in $d=12$ to within $3\times10^{-6}$ (1.414217), and CG's 0.887864 ($d=3$) and 0.965953 ($d=4$) to all six digits.
- It reproduces the $-1$ values 1.074570 ($d=2$) and 1.141962 ($d=3$).
- In the $-1$ case with $d=1$ it gives 0.999997, undershooting the true value 1 by $3\times10^{-6}$. This is the expected grid artifact; these values are indicators, not bounds.
- The runs below use even Laguerre indices up to $2N$. Below, degree means the degree of $p$ in $X$, which is $2N$.
- **$d=1$ (+1)** converges slowly. Degree 40 gives 0.572588, at least 3.9% above the truth ($\le0.5509$); in $d=2$ the same degree is within 0.05% of the apparent limit. For comparison, the Lean project's certificate for 0.5508993 is a degree-16384 rational Laguerre polynomial (§3.2). Higher-degree $d=1$ runs did not finish under the machine load of 5 Dec.
- **$d=2$ (+1)** converges fast, roughly geometrically: degrees 20, 40, 80, 160, 320 give 0.756353, 0.755551, 0.755288, 0.755219, 0.755210 (re-run 5 Dec 2026; logs in /agent/work/bck/logs/).

**Idea 1 (main recommendation): certified lower bounds for $\mathbb A_+(2)$ and $\mathbb A_+(3)$ via a radial port of Tomar's certificate.**

- **Target.** For example $\mathbb A_+(2)>0.74$ (now 0.5302) and $\mathbb A_+(3)>0.85$ (now 0.6034), or whatever the families reach. Either would be the first near-sharp lower bound for the $+1$ problem outside $d=1,12$, and it answers Cohn's 2025 "Open question: matching lower bounds" in a new dimension.
- **Ingredients, all dimension-agnostic:**
  - the radial reduction and existence of extremizers (GOeSS Thm 3), or Tomar's Remark 2.3, which his Lean proofs use in place of existence;
  - the identity $g(0)=\int_{|y|>r}gW+\sum_kd_k\,g(\beta_k)+\int_{B_r}g\rho$, where cosines become $j_\nu(2\pi\beta_k|x|)$ with $\nu=d/2-1$ and $j_\nu(u)=\Gamma(\nu+1)(u/2)^{-\nu}J_\nu(u)$, pairing with spherical means $g(\beta_k)\ge0$;
  - Tomar's shifted Gaussian pairs become radialized shifted Gaussians $b(x)=e^{-\pi a(|x|^2+s^2)}\Gamma(\nu+1)(\pi as|x|)^{-\nu}I_\nu(2\pi as|x|)$, with closed-form transform $\hat b(\xi)=a^{-d/2}e^{-\pi|\xi|^2/a}j_\nu(2\pi s|\xi|)$, plus centred Gaussian pairs;
  - the inner Fredholm correction on $B_r$ uses the kernel $j_\nu(2\pi|x||t|)$.
- **The one new analytic point (NUMERICAL, kop.py).** Tomar's Hilbert–Schmidt criterion $\kappa(r)<1$ fails for $d\ge2$ at the relevant radii. For $d=2$, $r=0.7552$: HS = 1.056. For $d=3$, $r=0.8879$: HS = 1.145. But only $(\mathrm{Id}-K)^{-1}$ is needed, and the top eigenvalue is 0.9756 and 0.9891 respectively.
  - Certify $\lambda_{\max}(K)<\bar\lambda<1$, for instance via $\|K^2\|_{HS}^{1/2}$ or a Galerkin-plus-residual (Lehmann/Temple-type) bound.
  - Then the closing condition becomes $m>|B_r|\,\delta/(1-\bar\lambda)$.
  - In $d=1$ my code gives HS norm 0.94380 at $r=0.5502$, matching Tomar's certified $\kappa(0.5502)<0.943802$. The top eigenvalue there is 0.9286.
- **Tools.** python-flint/Arb (rigorous $J_\nu$, $I_\nu$, quadrature with Bernstein-ellipse bounds as in Tomar), HiGHS for cutting-plane LPs, and Tomar's archived $d=1$ checker as template.
- **Risks.**
  - Conditioning: $1/(1-\lambda_{\max})\approx41$ in $d=2$ and $\approx92$ in $d=3$, against 14 in $d=1$.
  - Cost of rigorous Bessel evaluation on long $y$-ranges.
  - Competition: the $d\ge2$ extension is the obvious next step after the $d=1$ burst. Re-check Tao's table and Tomar's archive before starting.
- **Fallback.** Even $\mathbb A_+(2)>0.70$ is a large improvement over a 2017 bound.

**Idea 2 (low risk, quick companion): certified upper bound $\mathbb A_+(2)\le0.7553$, improving CG 2019's 0.756207.**

- **Method.** Take the degree-160/320 LP polynomial above, round to rationals, force $p(0)<0$, and prove $p>0$ on $[X_0,\infty)$ by exact real-root isolation (Sturm or Descartes on $p(X_0+Y)$), as CG and the Lean project do.
- **Value.** This would be the first change to the $d=2$ bound since 2019; CG themselves flag $d\le2$ as unreliable. Together with Idea 1 it gives a two-sided $d=2$ enclosure analogous to Tomar's $d=1$ theorem.
- **Qualitative point.** The fast convergence in $d=2$, against the slow convergence in $d=1$, suggests that $d=2$ extremizers do not vanish on intervals. That is worth one paragraph, flagged NUMERICAL; a slow tail cannot be excluded.
- **Size of the gain.** About 0.13% only, so this is a companion result, not a standalone paper.

**Idea 3: the $-1$ problem in $d=3,4$, lattice bounds plus certified weights.**

- **(a)** Write up and audit §4.3. The resulting bounds are $\mathbb A_-(3)\ge(3/2)^{1/4}$, $\mathbb A_-(d)\ge2^{1/4}$ for $d=4,5$ and $9\le d\le11$ (from $D_d$), $\mathbb A_-(6)\ge(8/3)^{1/4}$, $\mathbb A_-(7)\ge3^{1/4}$, $\mathbb A_-(12)\ge(16/3)^{1/4}$, $\mathbb A_-(16)\ge8^{1/4}$. All are far above the published small-$d$ lower bounds. A short literature check is needed first in case it is folklore.
- **(b)** Port the certificate to $s=-1$, aiming at $\mathbb A_-(4)>1.19$ and $\mathbb A_-(3)>1.11$ (numerical truth about 1.2038 and 1.1420).
  - For $s=-1$ the pairing is $0=\int g\,(c+u)$ with $u$ a $+1$ eigen-combination, and the correction solves $(\mathrm{Id}+K)\varphi=\cdots$.
  - Conditioning (NUMERICAL): the bottom eigenvalue of $K$ is $\approx-0.985$ ($d=3$, $r=1.142$) and $-0.987$ ($d=4$, $r=1.204$), so $\|(\mathrm{Id}+K)^{-1}\|\approx65$–$77$.
  - Since $\mathbb A_-(d)\le$ the Cohn–Elkies LP radius, (b) also bounds the LP method from below. Compare with the existing dual-LP lower bounds of Cohn–Triantafillou before claiming novelty on that side.
- **Risk:** moderate.

**High-risk alternatives (not recommended for 40 h):**
- prove that $\mathbb A_+(1)$ extremizers are not eventually positive (CG's belief), or that they vanish on intervals (GOeSR);
- GOeSR Conjecture 1 for $d\ge2$;
- exact $\mathbb A_-(2)$.

**Avoid:**
- the $d=1$ decimal race (crowded and marginal);
- upper bounds for $d\ge3$ (already conjecturally 6-digit sharp; my LP reproduces them exactly);
- asymptotic questions (resolved in 2026, modulo refereeing);
- low-degree polynomial families (Cohn–Dong–Gonçalves 2022);
- Poisson summation for $+1$.

## 7. Searches done

- **arXiv API** (export.arxiv.org/api/query, sorted by date, read 5 Dec 2026). The queries recorded verbatim and re-run are:
  - `abs:"Bourgain, Clozel"`
  - `abs:"sign uncertainty"` (13 hits)
  - `ti:"sign uncertainty"` (9)
  - `abs:Bourgain AND abs:Clozel AND abs:Kahane` (10)
  - `abs:"last sign change"` (1)
  - `abs:"uncertainty principle for roots"` (0)
  - `abs:"eventually nonnegative" AND abs:Fourier` (0)
  - `abs:"Fourier eigenfunction" AND abs:uncertainty` (3)
  - `abs:Cohn AND abs:Goncalves AND abs:uncertainty` (0)
  - `abs:"eigenfunction uncertainty"` (0)
  - `abs:"sign uncertainty constant"` (1)
  - Earlier keyword queries in this session were not logged verbatim. The re-run covers them.
- **Citation graph (a public scholarly citation-graph API).**
  - BCK via DOI 10.5802/aif.2552: 38 citing papers.
  - CG via DOI 10.1007/s00222-019-00875-4: 53.
  - GOeSS via arXiv:1602.03366: 40 (list saved in /agent/work/bck/ss.json).
  - Queries by arXiv id for 0811.4360 and 1712.04438 returned HTTP 429.
  - Every citing paper with a plausible connection was opened (abstract plus main theorem): see the arXiv ids in §3.1–§3.2 and /agent/work/bck/src/.
- **Web searches** (exact strings):
  - "Bourgain Clozel Kahane sign uncertainty principle new bound 2026"
  - "\"sign uncertainty\" Fourier eigenfunction lower bound one dimension improved 0.45 Goncalves Oliveira e Silva Steinerberger"
  - "sign uncertainty constant dimension two A_+(2) certified lower bound radial Bessel 2026"
  - "\"-1 eigenfunction\" OR \"negative sign uncertainty\" Cohn Goncalves A_-(d) new bound 2026"
  - "sign uncertainty Bourgain Clozel Kahane higher dimensions Tomar", run with the name of an online preprint platform prepended. I read Tomar's listing on that platform, which shows a version dated 15 Nov 2026.
  - "Bourgain Clozel Kahane uncertainty principle last sign change Fourier eigenfunction", run with the name of the main research-level Q&A site prepended. No relevant thread was found.
- **Tao's online table of optimization constants.** Entry 93, "Positive sign uncertainty constant in dimension one", was read on 5 Dec 2026. The index was scanned on the same day: entry 93 is the only sign-uncertainty entry, with no entry for $d\ge2$ or for the $-1$ problem.
- **Surveys and talks.** H. Cohn, "Uncertainty principles and the modular bootstrap", lecture slides, Thurston Lectures, UC Davis, 16 May 2025.
- **Read in full or in their main statements:**
  - BCK (whole paper).
  - CG arXiv:1712.04438v3: §§1–2, the numerics section and the summation-formula section.
  - GOeSS 1602.03366.
  - GOeSR 2003.10765 and 2003.10771.
  - FGH 1907.08558; Lee 2608.15415; Edwin 2505.15994 and 2611.08224 (v4).
  - Cohn–Dong–Gonçalves 2210.01684; Carneiro et al. 2006.00959 and 2408.01186; Gorbachev–Ivanov–Tikhonov 1904.11328; Ismoilov 2606.02299.
  - Georgiev–Gómez-Serrano–Tao–Wagner 2511.02864 (Problem 6.11 appendix); Chung–Du–Wesley 2608.23691 (§6.5).
  - The 2026 report (Ch. 1, App. A).
  - Tomar (Zenodo v6 text).
  - Ghobber–Jaming 1206.1195 (abstract; not about signs).
  - Lautzenheiser 2208.14534: a weakly holomorphic modular form for a Fourier eigenfunction in four dimensions. It gives no new sign-uncertainty bound.

## 8. Most recent sources confirming openness

- **Tao's online table, entry 93 (read 5 Dec 2026).** Upper $C\le0.303490059061597222$; lower $C>0.30283009$ (certificate dated 5 Dec 2026). The $d=1$ value is open.
- **Tomar 2026 (Zenodo version 6, the version cited in Tao's table):** "In particular, the upper bound proves the first assertion of [8, Conjecture 1.7], namely A+(1) < 0.555; the second, about the zeros of minimizers, remains open."
- **Edwin II, arXiv:2611.08224v4 (Nov 2026), on $-1$:** "This problem has been solved for $d=1,8,24$, as a consequence of the linear programming bounds (Theorem 3.2 in [4]) for sphere packing (see [5] for further discussion)."
- **Lee, arXiv:2608.15415 (Aug 2026):** "Its exact value is known only in dimension $d=12$, where Cohn and Gonçalves proved that $\mathrm{A}_{+}(12)=\sqrt{2}$ [5]."
- **Cohn, 2025 slides:** "But what is A+ (d) exactly? Can we obtain a sharp inequality? So far, only when d = 12." And: "Open question: matching lower bounds … How can we obtain (nearly) matching lower bounds numerically? This is a more subtle question than upper bounds, which just require producing a single function. It ought to be possible via a suitable summation formula, but we don't know how to carry this out explicitly."

## 9. Computations in this report (NUMERICAL; scripts in /agent/work/bck/, not committed)

- **lp_laguerre.py.** Floating-point LP (SciPy/HiGHS) over $L^{(d/2-1)}_{2j}$ ($+1$) or $L^{(d/2-1)}_{2j+1}$ ($-1$), with row-normalized Laguerre functions, a grid of step 0.01 on $[X_0,X_0+40]$ and 0.1 beyond, and bisection on $X_0$. Results are as in §6. Positivity is enforced only on the grid, so values can undershoot slightly (in $d=1$, $s=-1$ it gives 0.999997 against the true value 1).
- **kop.py.** Nyström discretization (400-point Gauss–Legendre) of the radial ball operator $K$ on $L^2_{\rm rad}(B_r)$ with kernel $j_\nu(2\pi|x||t|)$. It gives the Hilbert–Schmidt norm and the extreme eigenvalues; the values are quoted in §6. It reproduces Tomar's $\kappa(0.5502)<0.943802$.
- The lower-bound columns of §3.3 and §4.2 come from closed formulas, evaluated with mpmath at 30 digits (GOeSS $\lambda_d$ via the first zero of $J_{d/2+1}$).
- Logs of the 5 Dec re-runs of lp_laguerre.py: /agent/work/bck/logs/lp_d*_s*_N*.log. The kop.py output quoted in §6 was re-run the same day.
