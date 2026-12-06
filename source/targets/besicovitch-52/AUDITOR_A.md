# besicovitch-52 — AUDITOR_A: hostile audit of the $\mathbb R^4$ Kakeya input in `CONSTRUCTOR.md`

Role: HOSTILE AUDITOR A, project BOURGAIN72 (owner Paata Ivanisvili). Written Sat 2026-12-05.

**Object.** `targets/besicovitch-52/CONSTRUCTOR.md` (the 915-line version present during the audit), audit points 1 and 2
of its §6. The claim is that [KZ] eq. (111) and [KZ] Proposition 11 give, from refereed sources:
- Assertion TE$(4-\alpha_*-\varepsilon,\frac{75}{28},1-\frac{\alpha_*}3)$ for every $\varepsilon>0$, where $\alpha_*=\frac{257-\sqrt{17665}}{128}$;
- the two-ends reduction at $(d,b)=(4-\alpha_*-\varepsilon_0,\,1-\alpha_*/3)$.

The conversion to $\|M_\delta g\|_{L^p(S^3)}\lesssim\delta^{-\alpha/p}\|g\|_p$ ($p>3$, $\alpha<1$) and the lift (CONSTRUCTOR §§2, 4,
5; points 3–5 of its §6) are **not** audited here.

**Read.** `PROTOCOL.md`; `CONSTRUCTOR.md` (all); `NOTE.md`, `KILLER.md`, `LIT.md`, `STATUS.md` for context.
`BLIND1.md` appeared during the audit. Only its opening section was read, after the analysis below was complete, to
record which [KZ] steps it depends on (§10).

**Sources.** All are read-only downloads, with local copies in `/agent/work/bes52a/`.
- [KZ] N. Katz, J. Zahl, Rev. Mat. Iberoam. 37 (2021) 317–359, arXiv:1902.00989.
  - Versions: v1, v2 (`kz_v2/190915c_planebrush.tex`, arXiv 15 Oct 2019) and v3 (`kz_v3/250904_planebrush.tex`,
    arXiv 7 Oct 2025). Diff: `kz_v2_v3.diff`.
  - The journal PDF was not accessible. The journal page gives the abstract (dimension 3.059), submission 13 Feb
    2019 and online publication 21 Aug 2020, consistent with v2 being the accepted text.
  - Line numbers below are v2 unless marked v3.
- [GZ] L. Guth, J. Zahl, arXiv:1701.07045 v1–v3 (`gz_v3/190414a_R4_Kakeya.tex`). Diff: `gz_v2_v3.diff`.
- [KR] Katz–Rogers, GAFA 28 (2018) (`kr.tex`). [Z] Zahl, GAFA 28 (2018) (`zahl/`). [LT] Łaba–Tao, RMI 17 (2001) (`lt.tex`).
- Context only:
  - Zahl's ICM survey (arXiv source in `zsurvey/`). It states the planebrush theorem in a simplified pointwise
    form and does not discuss the omitted step.
  - N. Kulkarni, arXiv:2611.41538 (30 Nov 2026, unrefereed).

**Scripts.** Both are outside the repo, because this brief allowed writing only this file; the coordinator may copy them
into `code/`. Outputs are in §9.
- `/agent/work/bes52a/check_lemma38.py`: sympy exact identities, plus mpmath sampling.
- `/agent/work/bes52a/certify_signs.py`: exact sign certificates, by factorization and real-root isolation of every
  numerator and denominator.

**Tags.** PROVED / CITED / NUMERICAL / FAILED as in CONSTRUCTOR. **SKETCH** means an argument given here in outline only.

---------------------------------------------------------------------------------------------------------------------

## 0. Verdict

**Overall: UNVERIFIABLE (as cited).**
- **The gap.** Every iteration step of (111) goes through [KZ] Proposition 34. Its proof needs Proposition 37, and [KZ]
  omit the step Proposition 32 ⟹ Proposition 37, calling it "nearly identical" to Proposition 14. That step cannot
  be checked from the available texts. The "nearly identical" argument also does not work as described: the
  anisotropic rescaling destroys the per-cube planiness that Proposition 32 needs (§4.3).
- **No fatal issue found.** §4.4 sketches a repair: pick one random cell per stack, and use a trivial bound in a
  degenerate regime. With that repair, the fix to Corollary 36 (§5), and the minor fixes below, I expect the chain
  to be **VALID WITH FIXES**.
- **What the upgrade needs.** The §4.4 sketch must be written out as a proof and checked by a second reader.

| Item (CONSTRUCTOR §6) | Verdict | Issues |
|---|---|---|
| 1a. Lemma 38 (first conclusion) and Lemma 40 give (111), **assuming** Prop 34 | VALID WITH FIXES | B1–B4 confirmed; M2, M3, M5, M6 |
| 1b. Nothing uses the false $\alpha''$ part, (112), or the [GZ] error | VALID | — |
| 1c. Thm 19 = [GZ] Prop `techVersion3lin` + [KR], unaffected by the [GZ] addendum | VALID | M10 (labels only) |
| 1d. Prop 34 (via Props 37 and 32) | **UNVERIFIABLE as cited** | **S1**, **S2**, M7 |
| 1e. Prop 14 (used at every step) | VALID WITH FIXES | M1, M4, M8 |
| 2. Prop 11 at $(4-\alpha_*-\varepsilon_0,\,1-\alpha_*/3)$, arbitrary shadings, cardinality factor kept | VALID WITH FIXES | M1; B6 confirmed |
| $\alpha_*$, $\alpha_*<1$, room for the $\varepsilon$-losses | VALID (exact) | — |

**Fatal: none. Serious: 2 (S1, S2). Minor: 11 (M1–M11).** The full list is in §8.

---------------------------------------------------------------------------------------------------------------------

## 1. The chain as audited

**Lemma 40, eq. (111)** is proved in three stages.
1. **Base case.**
   - [KZ] Thm 15 (Wolff) gives RT(3,2,1/2), hence RT(3,2,2/3) by monotonicity in $b$.
   - Prop 14 with $b=\frac{d-1}3=\frac23$ then gives TE(3,2,2/3), hence TE$(3,\frac{75}{28},\frac23)$ by monotonicity in $a$.
2. **Step.**
   - Start from TE$(4-\alpha_k,\frac{75}{28},1-\frac{\alpha_k}3)$. The first conclusion of Lemma 38 gives
     RT$(4-\alpha_{k+1},\frac{75}{28},1-\frac{\alpha_k}3)$.
   - Monotonicity in $b$, using $\alpha_{k+1}\le\alpha_k$, gives RT$(\ldots,1-\frac{\alpha_{k+1}}3)$.
   - Prop 14 with $b=\frac{d-1}3$ exactly gives TE$(4-\alpha_{k+1},\frac{75}{28},1-\frac{\alpha_{k+1}}3)$.
3. **Limit.** $\alpha_k\downarrow\alpha_*$; then use monotonicity in $d$ and $b$.

**Inputs to the first conclusion of Lemma 38:**
- Lemma 33 (plany or trilinear);
- Prop 34 (weakly plany planebrush), which comes from Prop 37, which comes [omitted] from Prop 32, which uses Lemma 30;
- Cor 18, from Thm 17 = [LT] Thm 1.2;
- Cor 20, from Thm 19 = [GZ] `techVersion3lin` + [KR];
- Thm 15;
- the inductive hypothesis, applied inside $\theta$-tubes after an anisotropic rescaling.

**Two-ends reduction:** Prop 11 uses Lemma 7 and TE$(d,d,b)$.

## 2. Point 1a — Lemma 38 and Lemma 40, assuming Prop 34

**2.1 Arithmetic (PROVED by exact computation, §9).** Use $\alpha'=\frac{-118\alpha^2+121\alpha+189}{378-182\alpha}$ (v3 sign; B2) and
$\alpha''=\frac{159}{100}-\frac{63}{100\alpha}$.
- **Trilinear interpolation.** Interpolate (boundInvolvingTheta) with Cor 20 at weight $\frac{21}{25\alpha}$:
  - the $\theta$-exponent is exactly $0$;
  - the exponents of $\lambda$, $\delta$ and $(\delta^3|\mathbb T|)$ are exactly $\frac{12}{25\alpha}-\frac{273}{100}$, $-\alpha''$ and
    $\frac{241}{300}-\frac{63}{100\alpha}$, as in (multiplicityBoundWrongPowerOfTubes).
- **Wolff interpolation.** Interpolate with Thm 15 at weight $w=\frac{50\alpha(3-2\alpha)}{189-91\alpha}$:
  - the $(\delta^3|\mathbb T|)$-exponent is exactly $\alpha/3$;
  - the $\delta$-exponent is exactly $-\alpha'$;
  - the $\lambda$-exponent is exactly $\frac{346\alpha^2-433\alpha-234}{14(27-13\alpha)}$.
- **The $\lambda$ inequality.** $\lambda\text{-exponent}+\frac{321}{196}=-\frac{(\alpha-1)(4844\alpha-5391)}{196(13\alpha-27)}$ has no root in
  $(\alpha_*,1)$ and is $\ge0$ on $[\alpha_*,1]$. So the exponent is $\ge-\frac{321}{196}>-\frac{47}{28}$, as [KZ] claim. Also
  $0<w<1$ there ($w\in[0.5102,0.5106]$).
- **The iteration.**
  - $\alpha'-\alpha=-\frac{64\alpha^2-257\alpha+189}{14(13\alpha-27)}<0$ on $(\alpha_*,1]$.
  - $\frac{d\alpha'}{d\alpha}=\frac{767\alpha^2-3186\alpha+2862}{7(13\alpha-27)^2}>0$ on $[\frac34,1]$.
  - Hence $\alpha_1=1$, $\alpha_{k+1}=\alpha'(\alpha_k)$ decreases strictly to $\alpha_*$: $\alpha_2=\frac{48}{49}$, $\alpha_6=0.969590$,
    and $\alpha_{21}-\alpha_*=1.3\cdot10^{-11}$.
  - CONSTRUCTOR §3.3 item 3 has the same facts; its derivative numerator is 28 times mine.

**2.2 What the first conclusion uses.** It rests on the min in (pointwiseMultBoundWrongTubeDependence) (v3 line 1607):
"$\mu_{Y'}\lessapprox\delta^{-\eps/2}C_1^{C/\eps_1}\min\big(\lambda_{Y'}^{-47/28}\delta^{-\alpha'}(\delta^3|\mathbb T|)^{\alpha/3},\ \lambda_{Y'}^{-9/4}\delta^{-\alpha''}\big)$".
- The first entry is (secondMuYpEstimate), obtained from (multiplicityBoundWrongPowerOfTubes) and Thm 15 only.
- The $\alpha''$ entry is (fistMuYpEstimate). It feeds only the second conclusion (and hence (112) and Theorem 2).
- A min is bounded by each of its entries. So the first conclusion is independent of whether the $\alpha''$ entry is
  correct. **Item 1b: VALID.**

**2.3 Range of $\alpha$ (M3).** The weight $\frac{21}{25\alpha}$ must be $\le1$, so $\alpha\ge\frac{21}{25}$, but Lemma 38 states
$\frac34\le\alpha\le1$. This is harmless: $\alpha_k\in[\alpha_*,1]\subset[0.84,1]$, where $\frac{21}{25\alpha}\in[0.840,0.867]$.

**2.4 The first step of Lemma 33 (M2).** [KZ] write (line 1351): "Since $(\tubes,Y)$ is $(\epsilon_2,C_2)$-robustly
transverse, there exists a number $\delta\leq\theta\leq 1$ […] and a refinement $(\tubes_1,Y_1)$ of $(\tubes,Y)$ so that
$|\tubes_{Y_1}(Q)|\sim\mu_{Y_1}$ for all $Q\in\mathcal{Q}(Y_1)$, and Items (a) and (b) hold for $(\tubes_1,Y_1)$." No proof
is given.

The standard construction (SKETCH):
- For each cube, take the smallest scale (in steps of $\delta^{-\varepsilon'}$) at which most of its tubes lie in a $\theta$-slab
  around a plane.
- Robust transversality gives in-plane spread $\sim1$. Minimality gives out-of-plane spread $\gtrsim\theta\delta^{\varepsilon'}$ for most
  triples. This is (b) with a $\delta^{O(\varepsilon')}$ loss, which the $\gtrapprox$ in (b) absorbs.
- Pigeonhole a common $\theta$.

The exception is the bottom scale $\theta\approx\delta$. There minimality says nothing, (b) can fail, and Cor 20 is
unavailable. That case closes without trilinear input:
- With $\theta=\delta$, $A=1$ and $\mu_{\rm fine}=1$, (pointwiseThetaBound) reads
  $\mu\lessapprox\lambda^{-4\alpha/7}\delta^{(4\alpha-21)/21}(\delta^3|\mathbb T|)^{4\alpha/63}$.
- Interpolate it with Thm 15 at weight $w_c=\frac{21(2\alpha-3)}{8\alpha-63}\in[0.38,0.41]$. The $(\delta^3|\mathbb T|)$-exponent is exactly
  $\alpha/3$.
- The $\lambda$-exponent satisfies $\text{exp}+\frac{47}{28}=-\frac{672\alpha^2-2336\alpha+2961}{28(8\alpha-63)}>0$. Its minimum on $[\alpha_*,1]$ is
  $-\frac{46}{55}=-0.8364$ (at $\alpha=1$), well above $-\frac{47}{28}$.
- The $\delta$-exponent equals $-\alpha'+\frac{3(2\alpha-3)(16\alpha-63)(25\alpha-21)}{14(8\alpha-63)(13\alpha-27)}\ge-\alpha'+0.0439$ on $[\alpha_*,1]$.

So the bottom case is harmless, but the paragraph has to be written.

**2.5 The inductive step inside $\theta$-tubes (M4).** (muFineEstimateInduction) applies TE$(4-\alpha,\frac{75}{28},1-\frac\alpha3)$
to the $\delta$-tubes inside each $\theta$-tube, after rescaling the $\theta$-tube to unit size.
- That map is anisotropic and turns $\delta$-cubes into slabs. This is the same "minor technicality" as in Prop 14.
- For TE/RT-type bounds it is disposed of by the fattening argument of §6.1, since $a=\frac{75}{28}\ge1$.
- The count "each of these $\theta$-tubes contain $\lesssim A^{-1}(\theta/\delta)^3$ tubes" is correct, by direction separation and
  Lemma 33(d).

**2.6 Two-ends constant (M5).** TE is stated for $(\varepsilon_1,100)$-two-ends families. Prop 14, Lemma 38 and
(muFineEstimateInduction) apply it to $(\varepsilon_1,C_1)$-two-ends families with $C_1=100\,\delta^{-O(\varepsilon_2)}(\log\frac1\delta)^{O(1)}$.
Every proof actually gives the bound with a factor $C_1^{-C/\varepsilon_1}$, as RT states. This is presentational; CONSTRUCTOR
already noted it.

**2.7 Bookkeeping (M6).**
- Lemma 33(g) states "$C_1^\prime\lessapprox 1$", but its proof gives "$C_1^\prime\lessapprox C_1$".
- Lemma 38 says "define $B = \mu_{Y^\prime}/\mu_{\operatorname{fine}}$". This conflicts with Lemma 33, where $B$ is the number in item (j) and
  only $B\le\mu_{Y'}/\mu_{\rm fine}$ is shown.
- The proof uses $B$ only through Prop 34 (a factor $B^{4/3}$, raised to the power $3/4$) and item (k) (a factor $1/B$).
  With Lemma 33's $B$ these cancel, so the slip is harmless.

## 3. Points 1b–1c — the false parts of [KZ] and [GZ], and Theorem 19

**3.1 [KZ].** $\alpha''(1)=\frac{24}{25}>\frac34$, so v2's "if $3/4\le\alpha\le1$, then $\alpha''\le3/4$" is FAILED.
- It affects (fistMuYpEstimate) in v2, and hence the second conclusion of Lemma 38, (112), and Theorem 2 ($d=3.0598$).
  None of these enter (111) (§2.2).
- The v2→v3 diff touches only:
  - the front matter (lines 37–82);
  - Prop 14's hypothesis and $r$-power (lines 302 and 366). v3 lines 306 and 370 now read "$\frac{d-1}{3}\leq b\leq 1$"
    and "$r^{d-1-3b}\geq 1$", so **the authors confirm B1**;
  - one heuristic remark (line 512);
  - Lemma 38, Lemma 40 and Theorem 2 (lines 1574–1790).
- Lemma 33, Props 32, 34 and 37, Lemma 35, Cor 36 and Prop 11 are word-for-word the same in v2 and v3.
- v3 still prints B4 ("$1-\alpha_k$") and the leftover exponent $\frac{4-d}3$ in Prop 14's display (CONSTRUCTOR B1).

**3.2 [GZ].** The addendum says "an exponent was not propagated properly from \eqref{WolffBoundOnTubes} to
\eqref{pointwiseMuBdInsideTube}".
- Both labels are in [GZ] §4, "Volume bounds for unions of plainy tubes" (v3 lines 759–1197; labels at 1039 and 1057).
- The v2→v3 diff touches only v3 lines 57–175 (introduction) and 780–1216 (§§4–5).
- [GZ] §2 (Preliminaries) and §3 (Trilinear Kakeya; `techVersion3lin` at v3 line 435, proof through line 758) are
  unchanged.
- CONSTRUCTOR §3.2 and §6 call these "§5" and "Section 4", which is off by one (M10).

**3.3 Theorem 19.** [KZ] Thm 19 (line 556) is (trilinearBoundFixedP) of [GZ], with the factor $K^{1/9}$ removed.
- The exponents are identical: $12/13$, $13/27$, $\delta^{-1/3-\epsilon}$ and $(\delta^3|\mathbb T|)^{4/3}$.
- [KR] Thm 1.1 gives the polynomial Wolff axioms for direction-separated tubes with constants $K_E\le C(E,\varepsilon)\delta^{-\varepsilon}$.
  So $K^{1/9}\lesssim_\varepsilon\delta^{-\varepsilon/9}$, which is absorbed into $C_\varepsilon\delta^{-\varepsilon}$.
- CONSTRUCTOR's "with $K$ bounded by [KR]/[Z]" should read "$K\lesssim_\varepsilon\delta^{-\varepsilon}$" (M10).
- The proof of `techVersion3lin` (v3 lines 613–752, with the grains decomposition at 579–600) uses Bourgain–Guth
  multilinear Kakeya, polynomial partitioning, grains, Wongkew's bound and the polynomial Wolff axioms. It uses nothing
  from [GZ] §4.
- [KZ] cite nothing else from [GZ] in this chain. **VALID.**

**3.4 Theorem 17 and Cor 18.** [KZ] Thm 17 is [LT] Thm 1.2 with $n=4$; the exponents match. Cor 18 is written with
$\chi_T$, while shading cubes may stick out of $T$. Replace $T$ by its $3\delta$-dilate (M9; harmless).

**3.5 What remains unproved in the published text.** After 3.1–3.4, the only unproved parts of the chain are:
- the step Prop 32 ⟹ Prop 37 (S1);
- the low-density case of Prop 34 (S2);
- the first step of Lemma 33 (M2).

## 4. Point 1d — the omitted step Proposition 32 ⟹ Proposition 37 (S1, SERIOUS)

**4.1 What [KZ] state.** Write $\Phi:=\lambda_Y^{4/3}\theta^{2/3}(\theta^3|\Omega|)^{1/3}(\theta^3|\mathbb T|)^{2/3}$.
- **Prop 32** (line 1241). Hypotheses: essentially distinct plany $\theta$-tubes; $\sim|\mathbb T|/|\Omega|$ tubes per direction;
  $(\varepsilon_1,C_1)$-two-ends; $(\varepsilon_2,C_2)$-robustly transverse. Conclusion:
  $|\bigcup Y|\ge cC_1^{-1/\varepsilon_1}C_2^{-2/\varepsilon_2}\theta^\varepsilon\Phi$.
- **Prop 37** (line 1506). The same without robust transversality, with constant $C_1^{-C/\varepsilon_1}$. Its planiness hypothesis is
  per cube: "For each $Q\in\mathcal{Q}(Y)$, there exist a $2$-plane $\Pi(Q)$ so that for each $T\in\tubes_Y(Q)$ we have
  $\angle(v(T),\Pi(Q))\leq\theta$." Def 21 (line 614) is likewise per $\delta$-cube.
- **The omission** (line 1564): "Proposition \ref{volumeBdPlainyTubesB1} is essentially identical to Proposition
  \ref{volumeBdPlainyTubesSpecialCase} except that the requirement that $(\tubes,Y)$ be $(\eps_2,C_2)$-robustly transverse
  has been removed. This is accomplished through a ``robust transversality reduction'' argument nearly identical to that
  in Proposition \ref{robustTransReduction}. Since the details are nearly identical, we omit them here."

**4.2 The Prop 14 template, and what is right about it.**
- **The template.**
  - Apply Lemma 8 to the direction sets $X_Q$. This gives a scale $r$ and vectors $v_Q$.
  - Keep only cubes with $\angle(v(T),v_Q)\le2r$.
  - Group the tubes into essentially distinct $10r$-tubes $S$.
  - Rescale each $S$ to the unit ball with a linear map $F_S$ that stretches by $\sim1/r$ across the axis, so
    $\theta\mapsto\tilde\theta=\theta/r$.
- **What is right.** The exponent bookkeeping in CONSTRUCTOR §3.3 item 7 is correct; I re-derived both parts.
  - Undoing the rescaling gives $r^3(\theta/r)^{11/3}=r^{-2/3}\theta^{11/3}$, a gain.
  - The sum over $S$ gives $\sum_S|\Omega_S|^{1/3}|\mathbb T_S|^{2/3}\gtrapprox|\Omega|^{1/3}|\mathbb T|^{2/3}$, using $|\mathbb T_S|/|\Omega_S|\lesssim|\mathbb T|/|\Omega|$.

**4.3 Where the template breaks.**
- **Anisotropic cells.** $F_S^{-1}$ maps a $\tilde\theta$-cube to a column of $\approx1/r$ $\theta$-cubes ("cells") stacked along the axis
  of $S$. The rescaled shading is a union of slab cells of size $\theta\times(\theta/r)^3$, not of $\tilde\theta$-cubes. Prop 14's proof
  says (v2 line 345 = v3 line 349): "Similarly, $\tilde{Y}_S(T)$ is not a union of $\tilde\delta$ cubes. However, this minor technicality
  will not affect our estimates below." For TE/RT volume bounds this is indeed minor (§6.1). Proposition 32, however,
  needs a plany input.
- **Planiness in stacks.**
  - Planiness is inherited cell by cell: the angle $\theta$ becomes $\lesssim\theta/r$ (CONSTRUCTOR is right about this).
  - But any honest $\tilde\theta$-cube shading receives the tubes of every cell in its column. Nothing in Prop 37's
    hypotheses links the planes $\Pi(q)$ of different cells $q$ in one column.
  - Example: tubes near a plane $\Pi_1$ are shaded on alternate cells of a column, and tubes near $\Pi_2$ on the other
    cells. This is compatible with two-ends, with the per-direction count, and with the normalization at scale $r$.
  - If $\angle(\Pi_1,\Pi_2)\gg\theta$ inside the $r$-cap, the rescaled tubes through that $\tilde\theta$-cube lie near two planes at
    angle $\gg\tilde\theta$. The rescaled family is then not plany in the sense of Def 21, and Prop 32 cannot be applied.
  - So the step is not "nearly identical" to Prop 14.
- **Obvious workarounds fail.**
  - (a) Use the weakly plany Prop 34 for the rescaled family. This is circular, since Prop 34 is derived from
    Prop 37. Moreover its loss $B^{-4/3}$, with $B$ up to $1/r$, exceeds the gain $r^{-2/3}$.
  - (b) Keep only the most popular plane in each column. This can keep only a fraction $\sim r$ of the incidences,
    costing $\gtrsim r^{4/3}$ through $\lambda^{4/3}$, again more than $r^{-2/3}$. It need not preserve two-ends either, which is the very
    problem [KZ] solve by random sampling in Prop 34.
  - (c) Induct on scales with a bounded rescaling factor, as in [GZ]'s reduction (v3 lines 330–427). The same stacks
    appear at every step.
- **Other texts.**
  - The same unexamined step appears in Kulkarni, arXiv:2611.41538 (unrefereed), whose planiness is also per cube:
    "The family $\tilde{\mathbb{T}}$ is $(k-1)$-plany because the family $\mathbb{T}$ is assumed to be $(k-1)$-plany."
  - [GZ]'s analogous reduction for plany tubes is explicitly a "Proof sketch" (v3 line 872). Its planiness-type
    hypotheses are per tube (v3 lines 843–851: hairbrushes contained in unions of planes through the tube's line), so
    the stack obstruction does not arise there. The comparison does not transfer to [KZ].

**4.4 A repair (SKETCH).** The input is $(\mathbb T,Y)$ as in Prop 37, with $m:=|\mathbb T|/|\Omega|$ tubes per direction.

*Parameters.* Fix $\varepsilon$ and set $\eta:=\min(\varepsilon_1,\varepsilon/10)$. Since $\rho^{\varepsilon_1}\le\rho^\eta$ for $\rho\le1$, the family is
$(\eta,C_1)$-two-ends. Choose $\varepsilon_2\ll\eta\varepsilon$.

1. **Robust transversality scale.** Apply Lemma 8 (with the range fix M1) to the sets $X_q$ of directions at each
   cube $q$. This gives:
   - $r\in[\theta,1]$, cubes $\mathcal Q'$, vectors $v_q$, and $Y_2(T)=\{q\subset Y(T): q\in\mathcal Q',\ \angle(v(T),v_q)\le2r\}$, with mass loss
     $\gtrapprox\theta^{\varepsilon_2}$;
   - $|X_q\cap B(v_q,r)|\sim\mu_2$ uniformly (after pigeonholing);
   - non-concentration $|X_q\cap B(v_q,r)\cap B(v,\rho)|\le8(\rho/r)^{\varepsilon_2}\mu_2$ for $\theta\le\rho\le r$.
2. **Grouping.** Group the tubes into essentially distinct $10r$-tubes $S$ with disjoint subfamilies $\mathbb T_S$, as in
   Prop 14. Then:
   - the unions $\bigcup_{\mathbb T_S}Y_2$ have bounded overlap, since only $O(1)$ essentially distinct $10r$-tubes pass through a
     point with axis within $O(r)$ of $v_q$;
   - after pigeonholing, $\lambda_S\gtrapprox\theta^{\varepsilon_2}\lambda$ and $|\mathbb T_S|/|\Omega_S|\lesssim m$.
3. **One random cell per column (non-degenerate $S$).** Call $S$ non-degenerate if
   $\tilde\theta^{\eta}C_1\lambda_S\tilde\theta^{-1}\ge(\log\frac1\theta)^{C}$.
   - **Sampling.** For every column $c$ (the preimage of a $\tilde\theta$-cube $\tilde Q_c$), choose one cell $q(c)$ uniformly and
     independently. Define $\hat Y(\tilde T):=\bigcup\{\tilde Q_c:\ q(c)\subset Y_2(T)\}$. This is an honest $\tilde\theta$-cube shading of the
     $\tilde\theta$-tube $\tilde T=F_S(T)$, up to $O(1)$ dilates.
   - **Planiness.** $\mathbb T_{\hat Y}(\tilde Q_c)$ is the set of tubes of $\mathbb T_S$ shaded at the single cell $q(c)$.
     - These tubes have directions within $\theta$ of $\Pi(q(c))$ and within $2r$ of $v_{q(c)}$.
     - $F_S$ magnifies deviations inside the $10r$-cap by at most $1/r$ and keeps the axis component. So the rescaled
       directions lie within $O(\tilde\theta)$ of the single plane $F_S(\Pi(q(c)))$.
     - So $(\tilde{\mathbb T}_S,\hat Y)$ is plany at scale $\tilde\theta$.
   - **Robust transversality** at scale $\tilde\theta$, with $(\varepsilon_2,O(1))$, follows from step 1 with $\rho=r\tilde\rho$. The multiplicity is
     $\hat\mu\approx\mu_2$. The tubes, and hence the per-direction counts, are unchanged.
   - **Density.** A column $c$ along $T$ contributes with probability $r\cdot\#\{\text{cells of }c\text{ in }Y_2(T)\}$. So
     $\mathbb E\,|\hat Y(\tilde T)|/|\tilde T|\approx\lambda_S$, with concentration by Chernoff's bound.
   - **Two-ends.** For a rescaled ball of radius $\tilde\rho\in[\tilde\theta,1]$, the cube count is a sum of independent Bernoulli
     variables with mean at most $\tilde\rho^{\eta}C_1\lambda_S\tilde\theta^{-1}$. That is the two-ends bound at the new scale.
     - In the non-degenerate case the mean bound is at least $(\log\frac1\theta)^C$ at every radius.
     - Chernoff's bound and a union bound over $\theta^{-O(1)}$ (tube, ball) pairs then show that, with probability
       $\ge\frac12$, the sampled family is $(\eta,C_1(\log\frac1\theta)^{O(1)})$-two-ends with $\lambda_{\hat Y}\gtrapprox\lambda_S$.
   - **Prop 32 applies** to a refinement with $\sim$ uniform tubes per direction. Let $\Phi_S$ denote $\Phi$ for
     $(\mathbb T_S,\lambda_S)$ at scale $\theta$.
   - **Undoing the rescaling.** A cell of $\bigcup_{\mathbb T_S}Y_2$ is selected with probability $r$, and each selected cell yields one
     cube of $\bigcup\hat Y$, of volume $\tilde\theta^4=r^{-4}\theta^4$. Hence $\mathbb E|\bigcup\hat Y|=r^{-3}|\bigcup_{\mathbb T_S}Y_2|$ exactly, and
     $$|\textstyle\bigcup_{\mathbb T_S}Y_2|\ \ge\ \tfrac12 r^3\cdot\big[\text{Prop 32 bound for }(\tilde{\mathbb T}_S,\hat Y)\big]\ \gtrapprox\ C_1^{-C/\eta}\theta^{O(\varepsilon_2)+\varepsilon/2}\,r^{-2/3}\,\Phi_S .$$
4. **Degenerate $S$.** Here $\lambda_S<\tilde\theta^{1-\eta}(\log\frac1\theta)^C/C_1$.
   - Through a cell $q$, the tubes of $\mathbb T_S$ have directions in the $\theta$-neighbourhood of an arc of $\Pi(q)$ of length $O(r)$.
     So there are $O(r/\theta)$ of them.
   - Hence $|\bigcup_{\mathbb T_S}Y_2|\gtrsim\lambda_S\theta^4|\mathbb T_S|/r\ge(\theta/(\lambda_Sr^3))^{1/3}\Phi_S$, using $|\Omega_S|\le|\mathbb T_S|$.
   - Since $\lambda_Sr^3<\theta^{1-\eta}r^{2+\eta}(\log\frac1\theta)^C\le\theta^{1-\eta}(\log\frac1\theta)^C$, this is $\ge\theta^{\eta/3}(\log\frac1\theta)^{-C}\Phi_S$.
5. **Sum over $S$.** Use bounded overlap and the inequality of 4.2. The result is
   $|\bigcup Y|\ge cC_1^{-C/\eta}\theta^{\varepsilon}\Phi$, which is Prop 37 with $C_1^{-C/\min(\varepsilon_1,\varepsilon/10)}$ in place of $C_1^{-C/\varepsilon_1}$.

*Effect of the changed constant.* In every use in the chain, $C_1$ is either $100(\log\frac1\delta)^{O(1)}$, or
$100\,\delta^{-O(\varepsilon_2)}$ with $\varepsilon_2$ chosen after $\varepsilon$ (Prop 14). So the change is harmless. Formally, the constant in RT and TE
should be stated as $C_1^{-C/\min(\varepsilon_1,\varepsilon)}$.

*Alternative route.* Re-prove Lemma 30 and Prop 32 with shadings made of anisotropic cells, using per-cell planes.
Lemma 30 was not audited here, so I cannot say whether that is routine.

**Grade: SERIOUS** (a missing argument that the chain needs at every iteration step; repairable).

## 5. Corollary 36 and the proof of Prop 34 from Prop 37 (S2, SERIOUS, short fix)

**Statement.** Cor 36 (line 1488): "Let $A\subset[N]$ with $|A|>N^{\eps}$. Suppose that for each interval $I\subset N$ we have
$|A\cap I|\leq (|I|/N)^{\eps}M$. Let $M^{-1}\leq p\leq 1$. […] Then
$\operatorname{Pr}\big(|A^\prime\cap I|\geq 4 (\log N)^{10} p (|I|/N)^{\eps} M$ for some interval $I\subset[N]\big)\lesssim N^{-8}$."

**Its proof** uses Lemma 35, whose last step "$\exp\big(-(\log N)^{10}[pT]\big)\leq\exp\big(-(\log N)^{10}\big)$" needs $pT\ge1$.
For an interval of length 1, $T=N^{-\eps}M$, so the corollary needs $p\ge N^{\eps}/M$. The stated hypothesis $p\ge M^{-1}$ is
weaker.

**Counterexample (FAILED as stated).**
- Take $A=[N]$. The hypothesis holds with $M=N$. Take $p=1/N$.
- For singletons the threshold is $4(\log N)^{10}N^{-\eps}<1$, so the bad event is just $A'\neq\emptyset$.
- Its probability is $1-(1-\frac1N)^N\to1-e^{-1}$, not $O(N^{-8})$.

**Where it bites.** In the proof of Prop 34 from Prop 37 (lines 1523–1555):
- $p=B_2/B_1\ge B^{-1}$, and $M=C_1\lambda_Y\theta^{-1}$.
- When $p\lambda_Y<\theta^{1-\varepsilon_1}/C_1$, every non-empty sampled shading violates the two-ends inequality at radius $\theta$.
  So Prop 37 cannot be applied, and (twoEndsYPrime) is false.
- This regime is not excluded anywhere in Lemma 38: $\lambda_{Y_\theta}$ can be small and $B$ large.

**Fix (PROVED here, modulo the same $\eta$ device as in 4.4).** Pass first to the two-ends exponent $\eta=\min(\varepsilon_1,\varepsilon/10)$.
- *Non-degenerate case,* $p\lambda_Y\ge\theta^{1-\eta}(\log\frac1\theta)^{C}/C_1$. [KZ]'s argument works verbatim, since now
  $pT\ge(\log\frac1\theta)^{C-O(1)}$ for every interval.
- *Degenerate case.*
  - By Prop 34's hypotheses, $|\mathbb T_Y(Q)|=B_1\mu_Y/(BB_2)\le\mu_Y$. Each $\mathbb T_i(Q)$ lies in the $\theta$-neighbourhood of one plane, so
    $\mu_Y/B=|\mathbb T_i(Q)|\lesssim\theta^{-1}$.
  - Hence $|\bigcup Y|\ge\sum_T|Y(T)|/\max_Q|\mathbb T_Y(Q)|\gtrsim\lambda_Y\theta^4|\mathbb T|/B$.
  - Compared with Prop 34's right side (bounded above using $|\Omega|\le|\mathbb T|$), the ratio is $\ge(B\theta/\lambda_Y)^{1/3}$.
  - Since $\lambda_Y/B\le p\lambda_Y<\theta^{1-\eta}(\log\frac1\theta)^C/C_1$, the ratio is $\ge\theta^{\eta/3}(\log\frac1\theta)^{-C}$.

The constant again becomes $C_1^{-C/\eta}$, which is harmless as in 4.4.

**Misprints in the same proof (M7).**
- The display "$\lambda_{Y^\prime}^{4/3} p^{-4/3}$" should be $\lambda_Y^{4/3}p^{4/3}$.
- The last line's $\lambda_{Y'}$ should be $\lambda_Y$.
- "$(\tubes^\prime,Y^\prime)$" should be $(\mathbb T,Y')$.
- Prop 34's hypothesis "plany $\theta$-tubes" should drop "plany", since the point of Prop 34 is weak planiness.

## 6. Prop 14 (used at every step): minor issues

**6.1 Anisotropic cells (M4).** Let $s$ be the rescaling factor ($s=r$ in Prop 14; $s=\theta$ inside a $\theta$-tube in Lemma 38),
and $\tilde\delta=\delta/s$. A rescaled cell has volume $s\tilde\delta^4$.
- **Fattening.** Replace each rescaled shading by the union $\hat Y(\tilde T)$ of $\tilde\delta$-cubes containing one of its cells.
  First pigeonhole (polylog loss) so that each such cube contains the same number $k\in[1,1/s]$ of cells of $\tilde Y(\tilde T)$, for
  all pairs.
- **What it preserves.**
  - $\lambda_{\hat Y}=\lambda/(ks)$.
  - Two-ends is preserved with the same constant, because counts divide by $k$ on both sides.
  - Robust transversality is preserved up to polylog factors. Each tube through a cube is counted $k$ times in the
    sum over the cube's cells.
- **Volume.** $|\bigcup\tilde Y|\ge ks\,|\bigcup\hat Y|$. Hence a bound $c\lambda_{\hat Y}^a\tilde\delta^{4-d}(\tilde\delta^3|\tilde{\mathbb T}|)^b$ gives
  $|\bigcup\tilde Y|\ge c(ks)^{1-a}\lambda^a\tilde\delta^{4-d}(\tilde\delta^3|\tilde{\mathbb T}|)^b$. That is no loss, because $a\ge1$ and $ks\le1$.
- **Scope.** All uses have $a\in\{2,\frac{75}{28}\}$. The device concerns volume bounds only, so it does not help with planiness
  (§4.3).

**6.2 Lemma 8's radius range (M1).** This also affects Prop 14. See §7.2.

**6.3 Misprints beyond B1 (M8).**
- "Define $\tilde\delta=\delta/s$" should read $\delta/r$.
- (tubes1Big) "$|\tubes_1|\gtrapprox C_1^{1/\eps_1}|\tubes|$" should read $\gtrapprox C_1^{-1}|\mathbb T|$, since each tube carries at most $C_1\lambda_Y|T|$.
- The mass loss after Lemma 8 is written "$\delta^{\eps_2}$", while the lemma as stated gives $|X|^{-\varepsilon_2}$. They agree once
  M1 is fixed.

## 7. Point 2 — Proposition 11 at $(d,b)=(4-\alpha_*-\varepsilon_0,\ 1-\alpha_*/3)$

**7.1 Hypotheses.**
- $1\le d\le4$ and $0\le b\le1$ hold: $d=3.0305-\varepsilon_0$ and $b=0.676848$.
- TE$(d,d,b)$ follows from (111) with $\varepsilon=\varepsilon_0$, by monotonicity in $a$ (from $\frac{75}{28}=2.6786\le d$, using $\lambda_Y\le C$).
- $b=1-\frac{\alpha_*}3=\frac{(4-\alpha_*)-1}3$ exactly.
- Using $a=d$ is necessary. The rescaling in the proof produces the factor $r_0^{\,d-a}$, which equals 1 at $a=d$; with $a<d$
  it would be a loss.

**7.2 Lemma 7's radius range (M1).**
- Lemma 7 (line 144) asserts non-concentration only "For every $x\in X$ and every $r\geq 1/|X|$". Lemma 8 likewise
  only for "$r>|X_i|^{-1}$".
- Def 9, and TE applied to the rescaled pieces in Prop 11, need all radii $\ge\delta$. (Robust transversality in Prop 14
  needs all angles $\ge\delta$.)
- Counterexample to sufficiency:
  - Let $X$ be $N$ consecutive $\delta$-cubes on a tube, with $N^2\delta\ll1$, so $\operatorname{diam}X=N\delta\ll1/|X|$.
  - The supremum in Lemma 7's proof is attained (within a factor 2) at $r_0\asymp1/N$, with $B(x_0,r_0)\supset X$.
  - At radius $N\delta\in[\delta,1/|X|)$ the selected piece has $N>2(N\delta/r_0)^{\eps}N\approx2(N^2\delta)^{\eps}N$ cubes, so it is not
    two-ends.
- **Fix.**
  - Take the supremum over $r\ge\delta$; the proof is otherwise unchanged.
  - The first bullet becomes $|X\cap B(x_0,r_0)|\ge\frac12\delta^{\varepsilon}|X|$. Prop 11 (loss $\delta^{\varepsilon_1}$) and Prop 14 (loss $\delta^{\varepsilon_2}$)
    already allow this.
  - Lemma 8's pigeonholing over $r_i\in[\delta,1]$ then costs $\log^2\frac1\delta$. Lemma 8 also needs a misprint fix:
    "$\log^2 N$" in the statement versus "$\log^2 n$" in the proof, and "$X$" for "$X_i$" (M8).

**7.3 Bookkeeping.**
- The B6 misprints listed by CONSTRUCTOR are confirmed, and none affects the argument.
- The rescaling factor is $r_0^4\cdot r_0^{-d}\cdot r_0^{-(4-d)}=1$.
- Choosing one tube per $\tilde\delta$-cap keeps a fraction $\gtrsim r_0^3$ of the tubes, and $(\tilde\delta^3r_0^3|\mathbb T_B|)^b=(\delta^3|\mathbb T_B|)^b$.
  The per-tube density, hence $\lambda$, is unchanged.
- Disjoint balls are summed with $\sum x_i^b\ge(\sum x_i)^b$ for $b\le1$.
- The final factor $(|\mathbb T|/|\mathbb T_3|)^{d-b}\ge1$ uses $d\ge b$.
- With $\varepsilon_1=\varepsilon/(4d)$ the total loss is $\delta^{3\varepsilon/4}$.

**7.4 Shadings.**
- Prop 11 holds for every shading in [KZ]'s sense (unions of $\delta$-cubes meeting $T$, Def 5). It needs no two-ends
  assumption and keeps the factor $(\delta^3|\mathbb T|)^b$.
- Passing from measurable subsets of tubes to cube shadings (a $3\delta$-neighbourhood) is part of CONSTRUCTOR §4, which
  is not audited here.

**Verdict for point 2: VALID WITH FIXES** (M1, B6).

## 8. Issue list

**Fatal.** None.

**Serious.**
- **S1.** The step Prop 32 ⟹ Prop 37 is omitted in [KZ] (line 1564).
  - The "nearly identical" argument fails: anisotropic rescaling merges a column of cells whose planes are
    unrelated, so the rescaled family is not plany (§4.3).
  - The chain needs this step at every iteration of (111), through Prop 34.
  - Repair sketched in §4.4: one random cell per column, plus a trivial bound in the degenerate regime. It must be
    written out and checked.
- **S2.** Cor 36 is false as stated (counterexample in §5).
  - The published proof of Prop 34 from Prop 37 is therefore incomplete when $p\lambda_Y<\theta^{1-\varepsilon_1}/C_1$.
  - Fix in §5: a trivial multiplicity bound in that regime, with the two-ends exponent decoupled from $\varepsilon$.

**Minor.**
- **M1.** Lemmas 7–8 control radii only from $1/|X|$, but Prop 11 and Prop 14 (and the repair in 4.4) need all radii
  $\ge\delta$. Fix: supremum over $r\ge\delta$ (§7.2).
- **M2.** The first step of Lemma 33 is asserted without proof. A construction is sketched in §2.4; the bottom-scale
  case $\theta\approx\delta$ closes without trilinear input (exact check).
- **M3.** Lemma 38 needs $\alpha\ge\frac{21}{25}$, not $\frac34$. Harmless on $[\alpha_*,1]$.
- **M4.** Anisotropic cells in Prop 14 and in (muFineEstimateInduction): fixed by fattening because $a\ge1$ (§6.1).
- **M5.** TE fixes the two-ends constant at 100, while its uses need general $C_1$ with a factor $C_1^{-C/\varepsilon_1}$
  (or $C_1^{-C/\min(\varepsilon_1,\varepsilon)}$ after S1/S2).
- **M6.** Lemma 33(g) "$C_1'\lessapprox1$" versus "$\lessapprox C_1$" in its proof. Lemma 38's definition of $B$ is inconsistent with
  Lemma 33; harmless, since $B$ cancels.
- **M7.** Misprints in Prop 34 and its proof (§5, last paragraph).
- **M8.** Misprints in Prop 14 and Lemma 8 (§6.3, §7.2).
- **M9.** Cor 18 and Cor 20 use $\chi_T$ where $3\delta$-dilates are needed. Cor 20's hypothesis "$Q\in\mathcal{Q}_Y(T)$" means
  $Q\in\mathcal Q(Y)$. In Lemma 30, (angleControl) bounds $\Pi(Q'')$, but its justification (lines 986–987) writes
  $Q'$ where $Q''$ is meant (noticed in passing). This also shows that [KZ]'s planebrush uses the planes of several
  cubes, not only the plane at one point.
- **M10.** Labels in CONSTRUCTOR (presentational):
  - the [GZ] error is in [GZ] §4, and `techVersion3lin` is in [GZ] §3 (CONSTRUCTOR says §5 and Section 4);
  - "$K$ bounded by [KR]/[Z]" should read $K\lesssim_\varepsilon\delta^{-\varepsilon}$;
  - [KZ] v3 is dated 7 Oct 2025 on arXiv (the TeX file name says 4 Sep 2025).
- **M11.** Two-ends in Prop 11 and Prop 14 is used relative to the average $\lambda_Y$ (Def 9), never per tube. I checked that
  every transfer in §§4–7 respects this. No change needed beyond M1, but any write-up should keep Def 9 verbatim.

## 9. Verification output

`check_lemma38.py`, excerpt:
```
alpha_* = 0.969455126473790 ; 64 a^2 - 257 a + 189 at alpha_*: 0
alpha'(1) = 48/49 ; alpha''(1) = 24/25 (KZ v2 claimed alpha''<=3/4 on [3/4,1])
theta exponent after trilinear interpolation: 0
lambda exp - (12/(25a) - 273/100): 0 ; delta exp + alpha'': 0 ; tubes exp - (241/300 - 63/(100a)): 0
tubes exponent - alpha/3: 0 ; delta exponent + alpha': 0 ; lambda exp - KZ formula: 0
alpha_2 = 0.97959...  alpha_6 = 0.969589843...  alpha_21 - alpha_* = 1.3e-11
corner: tubes exponent - alpha/3: 0
d = 3.03054487352621  b = 0.676848291175403  (d-1)/3 = 0.676848291175403  75/28 = 2.67857142857143
margin 1 - alpha_* = 0.0305448735262104
```
`certify_signs.py`. Each line gives a rational function in factored form, with no real root of its numerator or
denominator inside the stated interval and the stated sign at an interior point:
```
lam2 + 321/196        = -(a-1)(4844a-5391)/(196(13a-27))                       >= 0 on [alpha_*,1]
alpha' - alpha        = -(64a^2-257a+189)/(14(13a-27))                          <  0 on (alpha_*,1]
d alpha'/d alpha      = (767a^2-3186a+2862)/(7(13a-27)^2)                       >  0 on [3/4,1]
w, 1-w                = 50a(2a-3)/(7(13a-27)),  -(100a^2-241a+189)/(7(13a-27))  >  0 on [alpha_*,1]
1 - 21/(25a)          = (25a-21)/(25a)                                          >= 0 iff a >= 21/25
corner lambda + 47/28 = -(672a^2-2336a+2961)/(28(8a-63))                        >  0 on [alpha_*,1]
corner delta + alpha' = 3(2a-3)(16a-63)(25a-21)/(14(8a-63)(13a-27))             >= 0.0439 on [alpha_*,1]
corner weight, 1-it   = 21(2a-3)/(8a-63),  -34a/(8a-63)                         in (0,1) on [alpha_*,1]
```

## 10. Notes for other files (outside this audit's object)

- **`BLIND1.md` and S1/S2.** `BLIND1.md` uses [KZ] Theorem 2 in its v3 form ($d_1\approx3.0496$). Its proof goes through
  (111), and hence through Lemma 38, Prop 34 and Prop 37. **S1 and S2 apply to that route too.**
- **v3 typos in the $d_1$ derivation.** v3 (Lemma 40, display for (113)) writes $4-\frac1{128}(256-\sqrt{17665})$ where
  $4-\alpha_*$ with $257$ is meant, and "$4-d_1=(4-\alpha)\theta+d_0(1-\theta)$" where $d_1=(4-\alpha)\theta+d_0(1-\theta)$ is meant.
  With $257$ and the corrected line, the closed form $3+\frac{2195737-13925\sqrt{17665}}{6959096}=3.0495709$ is reproduced
  exactly (sympy). With $256$ one would get $3.05242$. So these are display typos only.
- **The [GZ] backup route** (dimension $3+\frac1{40}$) avoids S1 and S2. It rests on the unrefereed v3 correction of [GZ] §4,
  and on reductions that [GZ] give only as sketches (v3 line 872). Not audited.

## 11. What would change the verdict

- **To VALID WITH FIXES.**
  - Write the §4.4 reconstruction (or the alternative route of re-proving Prop 32 for anisotropic cells) as a full
    proof in the target files.
  - Add the §5 fix, the first step of Lemma 33 (§2.4), and the M1 range fix.
  - Have a second auditor check all of these. Alternatively, a refereed source that supplies Prop 32 ⟹ Prop 37 would
    also do.
- **To INVALID.** Either of:
  - a counterexample to Prop 37 or Prop 34 as stated (none found; §4.4 suggests both are true);
  - an error in the parts not audited here.

**Not audited (taken as refereed black boxes; statements and hypotheses checked only):**
- Lemma 30 and Cor 29 (planebrush geometry);
- the internal proofs of Prop 32, Thm 15, [LT] Thm 1.2, [GZ] `techVersion3lin` and [KR] Thm 1.1;
- CONSTRUCTOR §§2, 4, 5.
