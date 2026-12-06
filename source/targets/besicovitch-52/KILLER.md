# besicovitch-52: KILLER report (pass 1)

Role: KILLER (prompts/ROLES.md), written 2026-12-05.

Scope: attack claim C1 of the locked NOTE through its load-bearing checks L1-L4. C1 is the plug-in of a post-Wolff R^4 Kakeya maximal estimate into the Bourgain/Oberlin lift, giving positive measure for (5,2)-Besicovitch sets.

Reading on this pass: STATUS.md and NOTE.md were read. CONSTRUCTOR* and LIT* were not read. Primary sources were downloaded read-only to /agent/work/bes52k/ (list in Section 7).

Quotation conventions:
- Text inside quotation marks or quote blocks is verbatim from the arXiv LaTeX sources, with macro values stated where a macro occurs.
- Where only an extracted text (OCR or preview) was available, I paraphrase without quotation marks.
- Everything else is my own computation.

## 0. Verdict

| Check | Verdict | Reason in one line |
|---|---|---|
| L1 (hypothesis of the lift) | SURVIVES | The lift needs exactly one bound: Kakeya maximal on L^p(R^4) -> L^p(G(4,1)) with constant delta^{-alpha/p}, alpha < 1, p >= 2. Nothing hidden. |
| L2 (R^4 input) | SURVIVES, with status caveats | Two inputs are genuine maximal estimates (lambda-exponent a <= d) for all direction-separated families. The standard conversion then gives the operator bound for all f. (a) Guth-Zahl + Zahl + Katz-Rogers at d = 3+1/40. (b) Katz-Zahl at d = 3.0305, an intermediate assertion present already in the published version; the v3 headline is 3.0496. |
| L3 (exponents, summation) | SURVIVES | alpha(p) = 4-p for 3 < p <= d and 4-d for p >= d. The margin 1 - alpha = d - 3 > 0. The same p is used in R^4 and R^5. |
| L4 (novelty) | SURVIVES (cannot be certified) | I found no statement either way: neither that R^4 beyond Wolff gives (5,2), nor that the R^4 bounds have the wrong form. All openness statements predate 2017 or do not consider R^4 inputs. |

**Overall: no obstruction found.** The chain closes using only refereed statements, with caveats on how the corrections were refereed (Section 2.5):
1. Oberlin's Proposition "bourgainrecursive" (Math. Res. Lett. 14 (2007); arXiv math/0512377, with full proof in math/0511646).
2. An R^4 Kakeya maximal estimate at some d > 3.
3. Conclusion: N^2 is bounded from L^p(B(0,1)) to L^p(G(5,2)) for every p > 3, so (5,2)-sets have positive measure.

Li's Theorem 1.4 (arXiv 2610.33734, unrefereed) is an independent cross-check of step 1 and is not needed.

Suggested ledger entry (the coordinator decides): C1 survived KILLER pass 1. The write-up should do three things.
- (i) Cite the R^4 input as Katz-Zahl's intermediate assertion (d about 3.0305), which appears with the two-ends reduction already in the refereed version, or as Guth-Zahl + Zahl + Katz-Rogers (d = 3+1/40).
- (ii) State that the corrected Guth-Zahl exponent 3+1/40 and the Katz-Zahl headline 3.0496 are proved only in arXiv versions (Guth-Zahl v3 of 2019, Katz-Zahl v3 of 2025). The value 3+1/40 is asserted in refereed print (Katz-Zahl, Rev. Mat. Iberoam. 2021, introduction; Hickman-Rogers-Zhang, Amer. J. Math. 2022, footnote).
- (iii) Spell out the conversion from tube form to operator form (Section 2.4), and use Oberlin's refereed Proposition, not Li's theorem, for the lift.

## 1. L1: exact hypothesis of the lift. SURVIVES

### 1.1 Statement used (Oberlin, arXiv math/0512377 = Math. Res. Lett. 14 (2007))

Definitions (math/0512377, Introduction):

> "\na^k [f](L) = \sup_{x \in \rea^d} \int_{x + L} f(y) dy" ... "where we will only consider functions $f$ supported on the unit ball $B(0,1) \subset \rea^d$."

> "For $ L $ in $ G(d,k) $ and $ a \in \rea^d $ define the $ \delta $ plate centered at $a$, $ L_\delta(a) $, to be the $\delta$ neighborhood in $ \rea^d $ of the intersection of $ B(a,\frac{1}{2}) $ with $ L + a $."

> "\ma^k_{\delta}[f](L) = \sup_{a \in \rea^d} \frac{1}{\leb^d(L_\delta(a))} \int_{L_\delta(a)} f(y) dy"

The proposition (math/0512377 Section 4; the same statement with full proof is in math/0511646 Section 4):

> "Suppose $k,p \geq 2$ and that a bound for $\ma^{k-1}_\delta$ on $L^p(\rea^{d-1})$ of the form
> \|\ma^{k-1}_\delta f\|_{L^p(G(d-1,k-1))} \lesssim \delta^{-\frac{\alpha}{p}} \|f\|_{{L^p}(\rea^{d-1})}
> is known. [...] If $\alpha < 1$ we have the bound
> \|\na^k f\|_{L^{p}(G(d,k))} \lesssim \|f\|_{L^{p}(\rea^d)}
> for $f \in L^{p}(\rea^d)$ supported on $B(0,1)$."

Passage from the bound to positive measure (math/0512377, Introduction):

> "A limiting and rescaling argument shows that if $\na^k$ is bounded for some $p < \infty$ from $L^p(\rea^d)$ to $L^1(G(d,k))$, then $(d,k)$ sets must have positive measure."

### 1.2 Point-by-point check for (d,k) = (5,2)

- **Operator.** The hypothesis concerns M^1_delta on R^4.
  - It uses plates that are the delta-neighbourhood of a unit segment (unit length, radius delta).
  - It takes averages, and the sup is over all translates a, so it is the Kakeya maximal function, not the Nikodym one.
  - G(4,1) = S^3/{+-1}, so L^p(G(4,1)) and L^p(S^3) norms agree up to a constant.
- **Measure.** Oberlin's measure is the normalized invariant measure, factorized as in math/0511646, equation (graproduct):

  > "Under this identification, by uniqueness of rotation invariant measure, we have \gra(F) = \sigma^{d-1} \times \gra^{(d-1,k-1)}(T^{-1}(F)). where $\sigma^{d-1}$ denotes normalized surface measure on the unit sphere."

  So Haar measure on G(5,2) is (S^4 measure) x (Haar on G(4,1)). There is no normalization trap.
- **Form and range of p.**
  - The bound is L^p -> L^p with the same p in R^4 and R^5.
  - The only constraint is "Suppose $k,p \geq 2$". There is no upper bound on p.
  - p >= 2 is used once, in the step "where, for the last inequality, we use the assumption that $p \geq 2$" (math/0511646, proof of the Proposition).
- **Global vs local.**
  - The hypothesis is global ("on $L^p(\rea^{d-1})$"). It is genuinely used globally: at scale 2^{-j} the proof applies it to frequency-localized pieces on R^{d-1}, which are not compactly supported ("allows us to apply our assumed bound with $\delta \approx 2^{-j}$").
  - The R^4 inputs are local (tubes in a fixed ball). Local implies global by Oberlin's Lemma "local" (math/0511646):

    > "For $q \geq p $ and $ r > 0 $ the bound $ \| \ma_\delta^k f \|_{L^q(G(d,k))} \leq C \|f\|_{L^p(\rea^d)} $ for all f supported in $ B(0,r) $ implies the bound $ \| \ma_\delta^k f\|_{L^q(G(d,k))} \leq \widetilde{C} C \|f\|_{L^p(\rea^d)} $ for all $ f \in L^p(\rea^d) $ where $ \widetilde{C} $ is independent of $\delta$."

  - Use it with q = p.
- **Convergence.**
  - The proof bounds the j-th Littlewood-Paley piece by 2^{j(alpha-1)/p}, coming from the L^2 X-ray cancellation lemma and p >= 2.
  - For the alpha < 1 case it states "This will converge in the end, by our assumption $\alpha < 1$."
  - With the R^4 input at dimension d, alpha = 4 - d + eps*d. This is < 1 as soon as eps < (d-3)/d (Section 3).
- **Translates vs tubes through a point.** Both the lift and the R^4 inputs use arbitrary positions, that is, direction-separated tube families: the Kakeya setting. Nikodym-type bounds are not needed.
- **Unit discs vs full planes.** For f supported in B(0,1), sup over x + L equals sup over unit-radius discs (radius 2 at most). The NOTE's version of N^2 and Oberlin's agree.

### 1.3 Cross-checks

- **Li, arXiv 2610.33734v2, Theorem 1.4** (unrefereed; only a cross-check):

  > "Suppose $m,n,k$ are positive integers with $n-k=m$ and $k\geq 2$. Let $t>k(n-k-1)+1$. Suppose that for some $0<\epsilon<t-k(n-k-1)-1$ and some $2\leq p<\infty$, we have \|\mathcal{M}^{m+1,1}_{\delta}(g)\|_{L^p(G(m+1,1))}\lesssim\delta^{-\epsilon/p}\|g\|_{L^p(\R^{m+1})},\;\supp g\subset B(0,1). Then we have \|\mathcal{M}^{n,k}(f)\|_{L^p(\mu)}\lesssim\|f\|_{L^p(\R^n)},\;\supp f\subset B(0,1). where $\mu$ is a $t$-dimensional Frostman measure on $G(n,k)$."

  For (n,k) = (5,2): m = 3, and Haar measure is 6-dimensional Frostman. The condition becomes eps < 6 - 5 = 1 with a LOCAL R^4 hypothesis. This is the same requirement as Oberlin's alpha < 1.
- **Bourgain, GAFA 1991, proof of Prop. 3.3** (from the 1990 IHES preprint text; paraphrase, since only OCR text was available).
  - Bourgain takes 2 < p < 7/3 and uses his R^3 Kakeya maximal bound (1.9) for those p.
  - He sums a dyadic series that converges because p > 2.
  - The (5,2) case is the same proof one dimension up: an R^4 bound with alpha(p) = 4 - p < 1 needs p > 3.

### 1.4 Attacks tried on L1 (all failed)

- Hidden L^2-only hypothesis: none; any p >= 2 is allowed.
- Upper bound on p: none.
- p in R^4 differing from p in R^5: no; the same p is used.
- Requirement of the Nikodym operator: no.
- Need for an L^p -> L^q (q > p) mixed-norm input: no. That is the NOTE's forbidden route, and it is not used.
- Global hypothesis vs local inputs: settled by Lemma "local".
- Signed vs unsigned maximal operator: the hypothesis is applied to |g| (Oberlin) or to the signed operator dominated by the unsigned one (Li).
- Frequency-localization step replacing delta by 2^{-j}: this is Oberlin's Lemma "switchdelta", and it is standard.

## 2. L2: exact conclusion of the R^4 input. SURVIVES (status caveats in 2.5)

### 2.1 Katz-Zahl (arXiv 1902.00989)

**v3 (Sep/Oct 2025, unrefereed), main theorem:**

> "Let $\tubes$ be a set of $\delta$-tubes in $\RR^4$ that point in $\delta$-separated directions. Then for each $\eps>0$, there exists a constant $C_{\eps}$ so that \Big\Vert \sum_{T\in\tubes}\chi_T \Big\Vert_{d/(d-1)} \leq C_{\eps} \Big(\frac{1}{\delta}\Big)^{4/d-1+\eps}, where $d=\maxmlBoundSymbolic\geq \maxmlBoundDecimal$."

Here \maxmlBoundSymbolic = 3 + (2195737 - 13925 sqrt(17665))/6959096 = 3.049571 and \maxmlBoundDecimal = 3.049. I recomputed d_1 = 3.0495709 from the v3 recipe (Section 2.5(d)), which matches.

**v2 (Sep 2019; this is the version published in Rev. Mat. Iberoam. 37 (2021)), main theorem.** It claims the same inequality with "d=\dimBoundSymbolic", where \dimBoundSymbolic = 3 + (sqrt(17665)-97)/600 = 3.0598. That maximal claim is not established; see Section 2.3.

**Both v2 and v3 contain, verbatim:**

> "Theorem \ref{maximalFunctionEstimateBound} improves upon the earlier result of Guth-Zahl, Zahl, and Katz-Rogers \cite{GZ, Z, KR}, which established \eqref{maxmlFnBdConj} for $d=3+1/40=3.025$\footnote{Guth-Zahl \cite{GZ} originally claimed \eqref{maxmlFnBdConj} for $d=3+1/28$, but that proof contained an arithmetic error that has since been corrected; the correct bound established by that argument is $3+1/40.$}."

Here (maxmlFnBdConj) is the tube form \Vert\sum\chi_T\Vert_{d/(d-1)} <= C_eps delta^{-(n/d-1+eps)} for direction-separated families.

### 2.2 Guth-Zahl (arXiv 1701.07045, Proc. LMS 2018), polynomial Wolff axioms (PWA), and Zahl / Katz-Rogers

GZ v3 (Apr 2019), main theorem:

> "Let $\tubes$ be a set of $\delta$--tubes in $\RR^4$ that satisfy the polynomial Wolff axioms. Then \Big\Vert\sum_{T\in\tubes}\chi_T\Big\Vert_{d/(d-1)} \lessapprox \big(\frac{1}{\delta}\big)^{n/d - 1},\quad d = 3 + \gainmm."

Here \gainmm = 1/40 in v3 (\gain = 1/28 in v1/v2).

GZ v3, Proposition messyMainProp, which has the shading form:

> "Let $\tubes$ be a set of $\delta$--tubes in $\RR^4$ that satisfy the polynomial Wolff axioms. For each $T\in\tubes$, let $Y(T)\subset T$ with $\lambda\leq |Y(T)|/|T|\leq 2\lambda$. Then \Big| \bigcup_{T\in\tubes}Y(T)\Big| \geq c_{\epsilon} \lambda^{3+\gain}K^{-1} \delta^{1-\gain+\epsilon}\big(\delta^3|\tubes|\big),"

GZ's own abstract makes the maximal estimate for genuine Kakeya families conditional:

> "We conjecture that every Kakeya set satisfies the polynomial Wolff axioms, but we are unable to prove this. If our conjecture is correct, it implies a Kakeya maximal function estimate at dimension $3+\gain$"

The condition has since been removed. Zahl's ICM survey (arXiv 2512.09397) says:

> "Every set of tubes pointing in $\delta$-separated directions satisfies the polynomial Wolff axioms. This was proved for $n=3$ by Guth \cite{Guth2016}; $n=4$ by the author \cite{Zahl2018}, and for all $n$ by Katz and Rogers \cite{KatzRogers2018}."

These are Zahl and Katz-Rogers, both GAFA 2018. Hickman-Rogers-Zhang (arXiv 1908.05589) record the loss:

> "any direction-separated family $\mathbb{T}$ satisfies the $(D,N)$-polynomial Wolff axiom with $N = C(D,\varepsilon,n)\delta^{-\varepsilon}$."

The resulting K <~ delta^{-eps} is absorbed into the delta^{eps} already present. The NOTE's question "only for tubes satisfying the Wolff axioms or PWA?" therefore resolves to: all direction-separated families.

### 2.3 The "a <= d" trap (the Katz-Zahl v3 correction)

Katz-Zahl v3 states the reduction:

> "The two-ends reduction says that Assertion $\mathbf{TE}(d,d,b)$ implies a Kakeya maximal function estimate at dimension $d$."

TE(d,a,b) asserts |\cup Y| >= c lambda^a delta^{4-d+eps}(delta^3|T|)^b for two-ends shadings. A maximal estimate needs a <= d, up to o(1). Each check below asks whether an input meets this.

- **Where v2 fails (BROKEN inside the source, but not fatal to C1).**
  - The published v2 contains the false step: "Observe that if $3/4\leq\alpha\leq 1$, then $\alpha^{\prime\prime}\leq 3/4$, and thus \frac{12}{25\alpha}-\frac{273}{100}\geq -\frac{9}{4}\geq \alpha^{\prime\prime}-3."
  - In fact alpha'' = 4 - d_0 = 0.940 > 3/4. The lambda-exponent therefore stays at a = 13/4 > d_0 = 3.0598.
  - So v2's maximal claim at 3.0598 is unsupported; only the Hausdorff bound 3.0598 survives. This is why the v3 headline drops to 3.0496.
  - This does not hurt C1, since any d > 3 suffices.
- **Katz-Zahl's intermediate assertion (Ass1), a = 75/28 < d.**
  - The assertion, verbatim in both v2 (published) and v3: "\operatorname{Assertion} \mathbf{TE}\big(4-\alpha-\eps,\ \frac{75}{28},\ 1- \alpha/3\big)\quad\textrm{is true}", with "$\alpha = \frac{1}{128}(257-\sqrt{17665})$". Numerically alpha = 0.969455, so d = 4 - alpha = 3.030545.
  - Here a = 75/28 = 2.679 < d. Since TE(d,a,b) implies TE(d,a',b) for a' >= a, the two-ends reduction ("Suppose that $\mathbf{TE}(d,d,b)$ is true for some $1\leq d\leq 4$ and $0\leq b\leq 1$") applies.
  - Robust-transversality condition: v2 requires "$\frac{4-d}{3}\leq b\leq 1$" and v3 requires "$\frac{d-1}{3}\leq b\leq 1$". Ass1 has b = 1 - alpha/3 = (d-1)/3 exactly, so it meets both.
  - Result: a genuine maximal estimate at d = 3.0305, already in substance in the refereed version.
- **Guth-Zahl's lambda-bookkeeping, checked line by line (GZ v3 Section 7).**
  - GZ set "\theta_0=(\delta/\lambda)^{9/40}".
  - Plany branch: the lower bound "\lambda^{3} K^{-1} \theta_0^{-1/9}\delta^{1+\epsilon}(\delta^3|\tubes|)" becomes, on the next display line, "\lambda^{3+\gain} K^{-1}\delta^{1-\gain+\epsilon}(\delta^3|\tubes|)". Both lines carry the constant factor c_{eps,eps_0} alpha^{-C'}.
  - Trilinear branch: "\lambda^{3+1/4}K^{-1} \theta_0 \delta^{3/4}(\delta^3|\tubes|)=\lambda^{3+\gain}K^{-1} \delta^{1-\gain}(\delta^3|\tubes|)".
  - Both branches give lambda^{121/40} delta^{39/40}, so a = d = 121/40 exactly.
  - The two-ends and robust-transversality reductions in GZ (Section 2) propagate lambda^{3+1/40} unchanged; I checked the rescaling algebra.
- **Robustness probe on Guth-Zahl's fine-scale Wolff input.**
  - GZ use "\sum_{T\in\tubes}\chi_{Y(T)} \lessapprox_{\eps_0,\alpha} \lambda^{-1/2} \rho^{-1} ( \rho^{3}|\tubes|)^{1/3}" inside fat tubes, without robust transversality.
  - That is a better lambda-power than what Katz-Zahl's RT(3,2,1/2) gives after their robust-transversality reduction to TE(3,2,2/3), namely lambda^{-1}.
  - I could not verify GZ's lambda^{-1/2} on this pass, so I re-ran GZ's plany computation with lambda^{-1} in its place.
  - Result: mu <~ lambda^{-13/9} theta^{1/9} delta^{-1}(delta^3|T|)^{1/9}, hence |W| >~ lambda^{22/9} theta^{-1/9} delta (delta^3|T|)^{8/9}.
  - That is still at least the stated lambda^3 theta^{-1/9} delta (delta^3|T|), since lambda, delta^3|T| <= 1. The stated plany theorem, and hence d = 3+1/40, is insensitive to this point.

### 2.4 From tube or shading form to the operator bound needed in L1, for all f

1. **Restricted weak type (d,d) from a shading bound with any 0 <= b <= 1.**
   - Setup: fix measurable E and lambda in (0,1], and let Omega = {omega : M_delta 1_E(omega) > lambda}.
   - Assume lambda >= delta^{100}. Otherwise the estimate below is trivial, since Omega is empty unless |E| > lambda delta^3.
   - Choose a maximal delta-separated subset of Omega: N >= c|Omega| delta^{-3} directions, each with a tube T and |T ∩ E| > lambda|T|.
   - Pigeonhole the densities: this costs log(1/delta).
   - Apply the shading bound to Y(T) = T ∩ E. This uses GZ messyMainProp (b = 1, with K <~ delta^{-eps}); for Katz-Zahl, TE plus their two-ends reduction gives the same form with their b.
   - Result: |E| >= c lambda^d delta^{4-d+eps}(delta^3 N)^b.
   - Set X = |E| lambda^{-d} delta^{d-4-eps}. Then |Omega| <~ min(1, X^{1/b}) <= min(1, X), because 1/b >= 1 and |Omega| <= |S^3|.
   - This is restricted weak type (d,d) with norm^d = delta^{d-4-O(eps)}.
   - (Katz-Zahl's v3 final proof instead assumes |T| ~ delta^{-3}, "since if this assumption fails then we can add additional tubes while maintaining the requirement that the tubes in $\tubes$ point in $\delta$-separated directions". The b-form above makes that unnecessary.)
2. **Strong type by Marcinkiewicz (restricted-weak-type version) for the sublinear M_delta.**
   - Interpolate with ||M_delta f||_{L^1(S^3)} <= C delta^{-3}||f||_1 and with L^infinity -> L^infinity of norm 1.
   - For 1 < p < d: at 1/p = (1-theta) + theta/d the norm is delta^{-3(1-theta) - theta(4-d)/d - O(eps)} = delta^{-(4-p)/p - O(eps)}.
   - For p > d: delta^{-(4-d)/p - O(eps)}.
   - So alpha(p) = 4 - p + O(eps) for p < d, and 4 - d + O(eps) for p > d.
   - If a shading statement only allows shadings that are unions of delta-cubes, first replace f by g = sum over delta-cubes Q of (the average of |f| over 3Q) times 1_Q.
     - Then M_delta f <~ M_{C delta} g pointwise, and ||g||_p <~ ||f||_p.
     - Every level set of g is a union of delta-cubes.
     - So items 1 and 2 only need restricted weak type for such sets, and the layer-cake proof of the interpolation stays inside this class.
3. **Locality.**
   - All inputs are for tubes in a fixed ball; Lemma "local" (Section 1.2) globalizes.
   - Zahl's survey also records that the tube, shading and operator forms of the maximal conjecture "are equivalent". The non-endpoint version used here is the derivation in items 1 and 2.
4. **For all f.** No Wolff-type hypothesis on f remains. The tubes selected in item 1 are direction-separated by construction.

### 2.5 Status caveats (not obstructions)

- **(a) Guth-Zahl's exponent.**
  - The GZ journal version (Proc. LMS 2018) states d = 3+1/28, which is wrong.
  - The correction d = 3+1/40 is only in arXiv v3: "\emph{Added April 9, 2019:} In a previous version of this manuscript, a variant of Theorem \ref{mainThm} was claimed with exponent $d=3+1/28$ instead of $d=3+\gain$. The previous version of the manuscript contained an error (an exponent was not propagated properly from \eqref{WolffBoundOnTubes} to \eqref{pointwiseMuBdInsideTube}). This has now been corrected."
  - GZ's text was not updated to say that PWA is now proved.
- **(b) Katz-Zahl's exponent.**
  - The KZ journal version (= v2) headline maximal claim of 3.059 is unsupported (Section 2.3).
  - The v3 correction to 3.0496 is unrefereed.
  - The v3 acknowledgments thank three named readers "and the anonymous referees for comments and corrections on an earlier version of this manuscript".
- **(c) Refereed print stating the corrected Guth-Zahl value.**
  - The KZ v2/journal introduction (quoted in 2.1).
  - Hickman-Rogers-Zhang (Amer. J. Math. 144 (2022); quoted from arXiv 1908.05589): "Guth and Zahl \cite{GZ2018} showed that in four dimensions, under the polynomial Wolff axioms, the $p \geq 3/2$ bound can be improved to $p\ge 121/81$.\footnote{The original paper \cite{GZ2018} claimed the range $p\ge 85/57$ but contained an arithmetic error, as highlighted in \cite{KZ2019}.}" Note that 121/81 = d' for d = 121/40.
  - Unrefereed 2025-26 papers say the same: BCCLXZ (arXiv 2511.22824): "Later, Guth and Zahl \cite{Guth-Zahl, ZahlJoshua} established the Kakeya maximal estimate at dimension $3+\frac{1}{40}=3.025$ using the polynomial Wolff axioms." Moreira (arXiv 2610.06181) is similar.
  - Those papers' own improvements (3.0543, 3.06056) are unrefereed and not needed.
- **(d) Typographical slips in Katz-Zahl v3, all harmless.** I checked each.
  1. The maximal proof says "Inequality \eqref{Ass2IsTrue} from Lemma \ref{TwoEndsBoundCorrectTubeDependence} and Proposition \ref{twoEndsConditionThm} imply that". The intended reference is (Ass3IsTrue).
  2. The Hausdorff paragraph cites (Ass3IsTrue) with lambda^{13/4}; (Ass2IsTrue) is meant. Likewise "This gives \eqref{Ass1IsTrue}." should refer to (maxmlFnBd).
  3. The theta-equation is written with "256-\sqrt{17665}". The fixed point of their recursion, 64a^2 - 257a + 189 = 0, needs 257. Using 257 reproduces the claimed d_1 = 3.0495709; with 256 one would get 3.0524.
  4. "4-d_1 = (4-\alpha)\theta + d_0(1-\theta)" should read d_1 = ...
  5. The iteration hypothesis "\mathbf{TE}(4-\alpha_{k},\frac{75}{28}, 1-\alpha_k)" should have 1-alpha_k/3.
  6. (Ass2IsTrue) and (Ass3IsTrue) are printed with b = 0: "\mathbf{TE}\big(d_0-\eps,\ 13/4,\ 0\big)" and "\mathbf{TE}\big(d_1-\eps,\ d_1+\eps,\ 0\big)". Read literally, these are FALSE. Counterexample: one tube with full shading has |\cup Y| ~ delta^3, far below c delta^{4-d+eps}. The lemma they rest on outputs b = 1 ("\mathbf{TE}(4-\alpha^{\prime\prime},13/4, 1)"). The geometric mean then gives b = theta(1-alpha/3) + (1-theta) = 0.887 for (Ass3). Since the two-ends reduction accepts any 0 <= b <= 1 and the final proof normalizes |T| ~ delta^{-3}, nothing changes.
  7. (Ass3) has a = d_1 + eps against d = d_1 - eps. The 2eps excess costs only delta^{-O(eps)}, because shadings made of delta-cubes have lambda >= c delta.
- **(e) STATUS.md labels.**
  - STATUS.md calls the Guth-Zahl/Zahl/Katz-Rogers bound at 3.025 "refereed" and "fully refereed". This should be qualified as in (a) and (c): the value 3+1/40 is asserted in refereed print, but its corrected proof is arXiv-only.
  - For Katz-Zahl, STATUS.md already says the numbers come from the corrected v3. One addition: the d = 3.0305 assertion (Ass1) and the two-ends reduction are already in the refereed v2. That makes the 3.0305 route the best refereed one. v3 tightened the robust-transversality hypothesis, and Ass1 satisfies the tightened version (Section 2.3).

## 3. L3: constants, exponents, summation. SURVIVES

| R^4 input | d | alpha = 4-d (+eps*d) | margin 1-alpha | eps needed |
|---|---|---|---|---|
| Guth-Zahl + Zahl + Katz-Rogers (corrected) | 3.025 | 0.975 | 0.025 | eps < 0.00826 |
| Katz-Zahl Ass1 (present in the published version) | 3.030545 | 0.969455 | 0.0305 | eps < 0.0100 |
| Katz-Zahl v3 headline | 3.049571 | 0.950429 | 0.0496 | eps < 0.0162 |

- **Dyadic sum.** Sum over j of 2^{-j(1-alpha)/p}, which is finite. The 2^{j*alpha} from the R^4 bound at delta = 2^{-j} is beaten by the 2^{-j} of the L^2 X-ray cancellation, interpolated to 2^{-j/p}.
- **Range of p.**
  - The ball example f = 1_{B(0,delta)} forces alpha(p) >= 4 - p for the R^4 operator, so the lift can only work for p > 3. This is the limit p > n - 2k + 2 of the lift recorded in STATUS.md, with n - 2k + 2 = 3 for (5,2).
  - Section 2.4 gives alpha(p) < 1 for every p > 3. Hence N^2 is bounded from L^p(B(0,1)) to L^p(G(5,2)) for all p in (3, infinity), and p = d ~ 3.03-3.05 is inside the range.
  - The necessary condition for N^2 itself is only p >= 5/2: Oberlin's ball test gives "such a bound may only hold for $p \geq \frac{d}{k}$". So the result is not sharp in p. That is irrelevant to positive measure.
- **Same p.** The R^4 exponent p and the R^5 exponent p coincide in both Oberlin's and Li's statements.
- **Side remark on C2** (not an L-check; it relies on Li's unrefereed Frostman version).
  - Li's Theorem 1.4 needs eps_Li < t - k(n-k-1) - 1 at a single p. The best choice is p >= d, giving eps_Li = 4 - d + O(eps).
  - (5,2,t): positive measure for t > 9 - d, that is 5.975 (GZ), 5.9695 (Katz-Zahl Ass1), 5.9504 (Katz-Zahl v3). dim G(5,2) = 6.
  - (6,3,t): t > 11 - d, that is 7.975 / 7.9695 / 7.9504. dim G(6,3) = 9.
  - Any C2 table should match these numbers.

## 4. L4: novelty. SURVIVES (no contrary statement found; novelty cannot be certified)

### 4.1 Who calls it open, and when

| Source | Year | What it says |
|---|---|---|
| Bourgain, GAFA 1991, Remark (3.5) | 1991 | "the case d >= 5 is open" (quoted in the NOTE from the page image). |
| Mitsis, Rev. Mat. Iberoam. 20 (2004) | 2004 | "In higher dimensions the question is open." Introduction, as displayed on the article page at doi.org/10.4171/rmi/393. |
| Oberlin | 2005-2010 | His lift needs alpha < 1 in R^4. At that time the best input was Wolff's, which is exactly alpha = 1. |
| Mattila, *Fourier Analysis and Hausdorff Dimension* | 2015 | Section 24.3 covers Bourgain's method for k > (n+1)/3 (paraphrase of the table of contents and introduction; only a preview was accessible). |
| Li, arXiv 2610.33734v2 | 2026 | "Later, Oberlin \cite{Obe10} improved it to $(1+\sqrt{2})^{k-1}+k>n$, which is the best result so far." |

On Mattila's threshold: with m = n-k+1 and Wolff's alpha_W = (m-2)/2, run k-2 lifts of the "alpha >= 1" kind and then one final "alpha < 1" lift. The condition is (m-2)/2 - (k-2) < 1, which is equivalent to k > (n+1)/3. For (5,2) this is the equality case 2 = 2: exactly Wolff's endpoint.

Every source except Li predates Guth-Zahl (arXiv, Jan 2017). Li applies his Theorem 1.4 only with the R^3 Wang-Zahl input: "Since the quantitative Kakeya estimate in $\R^{3}$ holds, we have the following sharp result when $n=4$, $k=2$." He never tries m = 3 with partial R^4 bounds. Yet he cites Hickman-Rogers-Zhang ("We refer the reader to \cite{JKR22} for an introduction to results on the Kakeya maximal function $\M^{n,1}_{\delta}$ when $n\geq 3$", where JKR22 = Hickman-Rogers-Zhang, Amer. J. Math. 2022), whose table lists an R^4 maximal bound beyond dimension 3.

The openness quotes STATUS.md attributes to Lai-Pang-Sethi-Wang 2026, Di Plinio-Parissis 2026, Pohoata-Zakharov 2024 and Dhar 2023 were not re-verified on this pass.

### 4.2 Statements of the "would imply" type

- Oberlin's Proposition and Li's Theorem 1.4 are such statements in general form; Section 1.
- Bourgain's Remark (3.24) (paraphrase of the OCR text) names the route of applying a Kakeya-maximal estimate to a (k-1)-Radon transform in dimension d-k+1. He prefers geometric estimates for larger k.
- I found no sentence that literally says "a Kakeya maximal estimate in R^4 beyond Wolff would give (5,2)".

### 4.3 Statements of the "wrong form" type

None found. The R^4 papers call their results Kakeya maximal estimates in the tube form (Section 2.1), as do Hickman-Rogers-Zhang (their (K_p) carries the factor (\sum|T|)^{1/p}) and BCCLXZ.

The only form defects in the literature are:
- Katz-Zahl v2's lambda-exponent;
- Guth-Zahl v1/v2's arithmetic;
- Guth-Zahl's PWA conditionality.

All were corrected or removed, and all leave d > 3 (Section 2).

### 4.4 Evidence for a gap between the two communities

- **R^4 Kakeya papers never mention k-planes.** I grepped GZ v1-v3, KZ v1-v3, Hickman-Rogers-Zhang, Zahl 1908.05314, BCCLXZ 2511.22824, Moreira 2610.06181, 2610.12480, Zahl's ICM survey 2512.09397 and Wang-Zahl 2502.17655. None mentions k-planes, (n,k)-sets or Oberlin.
- **The (n,k) papers I checked do not cite GZ or KZ.** These are Oberlin's three preprints and Li; Li cites only Hickman-Rogers-Zhang.
- **Closest near-miss: Hong-Liang-Shen, arXiv 2607.00366 (July 2026).** They use the same lift mechanism, with the current R^4 bounds tabulated, but for projections. Their text says "each projected frequency piece is controlled by a signed maximal \((n-k)\)-plane transform, which Bourgain's reduction bounds by a Kakeya maximal operator in dimension \(k+1\)". Their table gives the d = 4 row as "4 &    $(159+\sqrt{145})/56$ &     Borges--Chan--Chen--Liu--Xi--Zhan~\cite{BCCLXZ}". They cite Mattila's Lemma 24.5 and discuss (n,k)-Besicovitch sets, yet state no (n,k) consequence.

### 4.5 False lead rejected

A web-search summary asserted that (5,2)-sets have positive measure because of Mitsis's 2004 full-dimension theorem. This is wrong on three counts:
- full Hausdorff dimension does not imply positive measure;
- Rogers (arXiv math/0502360) writes "T. Mitsis [9] recently claimed that (n,2)-sets have full Hausdorff dimension when n≥5, although unfortunately the argument is incomplete." (text as displayed on the arXiv abstract page);
- the NOTE forbids dimension-only routes.

### 4.6 Not checked (residual risk for novelty only)

- Mattila Section 24.4 "Further comments" (no access);
- Oberlin's 2007 thesis;
- Rogers' Math. Res. Lett. 2006 paper;
- Di Plinio-Parissis;
- talks and slides.

Searches of a research-level mathematics question-and-answer site, and general web searches, returned nothing relevant.

## 5. What would change the verdict

- L2 would become BROKEN only if both of the following proofs were found to be flawed, leaving only d <= 3:
  - the corrected Guth-Zahl d = 3+1/40 proof;
  - Katz-Zahl's (Ass1) d = 3.0305.
- These two routes share Guth-Zahl's trilinear estimate and the PWA theorem (Zahl / Katz-Rogers), so a defect there would hit both. I did not re-derive the trilinear estimate. No source I read questions it.
- On novelty, finding an explicit earlier statement of the (5,2) consequence (for example in Mattila Section 24.4) would not break C1. It would only change C1 from "new" to "known".

## 6. Attack log (summary)

1. Operator and measure normalization (Kakeya vs Nikodym; S^3 vs G(4,1); Haar on G(5,2) vs the product of Haar on G(4,1) with surface measure on S^4): no mismatch.
2. Range of p, the R^4 p vs the R^5 p, and the p > 3 barrier: consistent.
3. Global vs local hypothesis: settled by Lemma "local".
4. Whether the R^4 results are maximal estimates or volume or Hausdorff bounds: the v2 Katz-Zahl headline is not a maximal estimate, but Katz-Zahl Ass1 and Guth-Zahl are.
5. The a <= d condition: checked for Ass1 (a = 75/28) and for Guth-Zahl (a = d).
6. Restricted vs strong type: settled by Section 2.4.
7. PWA-only vs all families: settled by Zahl and Katz-Rogers.
8. Numerical recomputation of alpha, d_0, d_1, theta and b(Ass3): matches the claims (the 256 vs 257 slip noted).
9. Literature search for explicit remarks either way: nothing found.

## 7. Sources (read-only downloads in /agent/work/bes52k/)

- **Katz-Zahl:** arXiv 1902.00989 v1/v2/v3 sources (190125a, 190915c, 250904 planebrush.tex).
- **Guth-Zahl:** arXiv 1701.07045 v1/v2/v3 sources (170123a, 171127b, 190414a R4_Kakeya.tex).
- **Li:** arXiv 2610.33734 v1/v2 (main.tex, bibtex.bib).
- **Oberlin:** math/0512377, math/0511646, math/0610942.
- **Hickman-Rogers-Zhang:** 1908.05589.
- **Zahl:** 1908.05314 and the ICM survey 2512.09397.
- **Other R^4 papers:** BCCLXZ 2511.22824, Moreira 2610.06181, 2610.12480.
- **Wang-Zahl:** 2502.17655.
- **Hong-Liang-Shen:** 2607.00366.
- **Mattila:** 2015 lecture slides (mattila_slides_2015.pdf).
- **Text extracts (not stored as files):** Bourgain's 1990 IHES preprint (OCR text), the Mattila book preview and table of contents, and the Mitsis and Rogers abstract pages.
- **arXiv API queries** (sorted by date): "k-planes" AND Besicovitch; "k-planes" AND Kakeya; "(n,k)" AND Kakeya; Grassmannian AND Besicovitch.
