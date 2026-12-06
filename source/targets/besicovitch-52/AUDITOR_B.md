# besicovitch-52 — AUDITOR_B: hostile audit of CONSTRUCTOR §2, §4 and the measure theory

Role: AUDITOR_B (hostile auditor, subagent; writes this file only, no commits). Date: 2026-12-05 (PT, UTC−8);
this report was written starting 14:35 PT.

Object: `targets/besicovitch-52/CONSTRUCTOR.md` as committed in da9b743 (unchanged at HEAD, checked 14:28 PT):
§2 (the lift), §4 (the conversion), the measure theory (§1, §2.5), and §5 (Theorem 5.1, C2).
Context read: NOTE.md, KILLER.md, LIT.md, STATUS.md. BLIND1.md was not read, to keep this audit independent.

Sources (all read-only; saved under `/agent/work/bes52b/`):

| Source | File | Used for |
|---|---|---|
| Oberlin, arXiv:math/0512377 **v1** (15 Dec 2005; the only arXiv version) | `src_math_0512377v1.tex` | Prop. 3.1 statement; the sharp-cutoff step |
| Oberlin, Math. Res. Lett. **14** (2007), no. 1, 87–97, DOI 10.4310/MRL.2007.v14.n1.a7, the journal's own PDF (11 pages) | `mrl_2007_v14_n1_a7_oberlin.pdf`, text layer `mrl_oberlin.txt` | the published proof |
| Oberlin, arXiv:math/0511646 v1; arXiv:math/0610942 v1 | `src_math_0511646v1.tex`, `src_math_0610942v1.tex` | smooth-cutoff proof; Cor. `dksetcorollary` |
| Katz–Zahl, arXiv:1902.00989 **v2** (= published content) | `kz_v2/190915c_planebrush.tex` | Defs. (lines 89–120), TE (200–210), Prop. 11 (211–271), proof of Thm 2 (1752–1790) |
| Li, arXiv:2610.33734 **v2** | `li_v2/main.tex` | Thm 1.4 (lines 235–244), §5 (946–1125) |
| Bourgain, GAFA 1 (1991) 147–187, scan | `bourgain_gafa1991.pdf` (copy of `/agent/work/bes52/gafa1_LOG_0010.pdf`); pp. 161–162 rendered as `bg-16.png`, `bg-17.png` | Prop. 3.3 and its proof |
| Exact and NUMERICAL checks | `checks_auditor_b.py` → `checks_auditor_b.out` (outside the repo) | §8 |

Tags as in PROTOCOL.md (PROVED / CONDITIONAL / NUMERICAL / FAILED / CONJECTURE, plus CITED as used in CONSTRUCTOR).

---------------------------------------------------------------------------------------------------------------------

## 0. Verdicts

| # | Item | Verdict | Issues |
|---|---|---|---|
| (a) | Conversion: Prop. 4.1, Cor. 4.2, Lemmas A, B, B′, C, Theorem K, Prop. 4.7, the ε-budget | **VALID**, conditional only on the CITED [KZ] (111) and Proposition 11, whose internal proofs are outside this audit (§7) | M4 |
| (b) | Lift: Lemmas 2.1–2.7, Theorem 2.8 | **VALID** | M2, M8 |
| (b′) | What CONSTRUCTOR says about the published lifts (§0 item 6, §2.1–2.2, §5.2 table, §6 item 4) | **VALID WITH FIXES** | **S1**, M1, M5, M6 |
| (c) | Measure theory: measurability (§1, Thm 2.8 step 1), Props. 2.9–2.10, Theorem 2.11, Theorem 5.1(3) | **VALID** | M3, M9 |
| (d) | Theorem 5.1; C2 (Lemma F, Theorem 5.2(1)–(2)) | **VALID**; Theorem 5.1 holds given the CITED [KZ] inputs | M6, M7 |
| (d′) | Theorem 5.2(3) (non-Borel direction sets); Remark 5.3 ((6,3,t)) | CITED and CONDITIONAL respectively, as labeled; plausible, not re-derived in full | – |
| (O1) | Oberlin's Proposition 3.1 as quoted in §2.1 | **VERIFIED verbatim** against arXiv v1 lines 414–431; the journal statement (p. 93) is identical | – |
| (O2) | "Oberlin's proof fails at an $L^\infty$ step because of sharp cutoffs" | **arXiv v1: CONFIRMED.** The claimed bound is actually false, not just unproved (§2.2). **Journal version: NOT FAILED.** It uses smooth Schwartz cutoffs and the step is correct (§2.3) | S1 |

**Counts: fatal 0, serious 1, minor 9.**

1. I found no gap in the mathematics of §2, §4 or §5. I re-derived every step named in the audit duties (§3–§6 below).
   C1 stands or falls with the CITED [KZ] inputs ((111) and Proposition 11), which are audited elsewhere.
2. The serious issue is a factual error about the literature. The **published** proof of Oberlin's Proposition 3.1
   (Math. Res. Lett. 14 (2007), pp. 94–96) uses smooth Littlewood–Paley pieces, and its uniform $L^\infty$ step is
   correct. Sharp cutoffs occur only in the 2005 arXiv preprint.
   - CONSTRUCTOR's table row "Oberlin MRL proof as written | FAILED at the $L^\infty$ step" (line 751) and its audit
     point "Lemma 2.5 is exactly where the published MRL proof fails." (line 834) are wrong.
   - This must be corrected before any write-up. It does not weaken C1; it strengthens it. Step 6 of the chain can
     cite a refereed lift with a correct published proof, and §2.4 becomes an independent check of that lift
     rather than its only proof.

---------------------------------------------------------------------------------------------------------------------

## 1. Issue list

### Fatal

None.

### Serious

**S1. The claim that the published Oberlin proof fails is false.**
- **Where.**
  - Line 751 (§5.2 table): "Oberlin MRL proof as written | FAILED at the $L^\infty$ step; repaired by Lemma 2.5
    (statement true)".
  - Line 834 (§6): "Smooth Littlewood–Paley pieces: Lemma 2.5 is exactly where the published MRL proof fails."
  - The same picture drives line 73 ("the Bourgain–Oberlin lift, re-proved in full here") and line 229 ("Only its
    idea is attributed to Bourgain and Oberlin.").
  - §2.2 itself (lines 215–222) is accurate: it is about arXiv v1 and says "I did not see the journal text".
- **Fact.** The journal text (p. 94; quoted in full in §2.3 below) defines $\phi_0$ as "a Schwartz function with
  $\hat\phi_0\equiv1$ on $B(0,1)$ and with $\hat\phi_0$ supported on $B(0,2)$". With these pieces,
  $\|\phi_j\|_1\le2\|\phi_0\|_1$, so the step "uniformly in $j$" (pp. 95–96) holds by the chord-length argument of
  CONSTRUCTOR's Lemma 2.5.
  - The journal also replaces the full-plane operators of arXiv v1 by local ones ($\mathcal N_{loc}$, its Lemma 3.3),
    and adds a Schwartz-tail lemma (its Lemma 3.2).
  - I re-derived the journal proof of (14) in §2.3. It is correct, modulo routine details (convergence of
    $\sum_jf_j$ on planes, and measurability), which CONSTRUCTOR §2.4 and Prop. 2.9 supply.
- **Fix.**
  1. Line 751: "Oberlin arXiv v1 proof: FAILED at the $L^\infty$ step (sharp cutoffs). Journal version (MRL 14
     (2007), pp. 94–96): smooth cutoffs; proof correct modulo routine details."
  2. Line 834: say that Lemma 2.5 is where the arXiv v1 proof fails, and that the journal version already has the
     smooth pieces.
  3. Line 73, line 229, the exact chain (lines 59–74) and Q1: list Oberlin, Math. Res. Lett. 14 (2007), Proposition
     3.1 (case $(d,k)=(5,2)$, $p\ge2$, $\alpha<1$) as a **refereed** source for step 6. Keep §2.4 as a self-contained
     re-proof. Q1's "The only non-elementary input is [KZ]" must then mention this source too, or say explicitly
     that the lift is re-proved.
  4. When quoting the MRL paper, quote the journal text. The sentence quoted at line 183 ("We state a generalization
     of this result below, omitting a few details from the proof") is from arXiv v1. The journal (p. 92) reads "We
     state a generalization of these results below."
- **Severity.** Serious, because a false statement about a refereed proof would be an error in any write-up. Not
  fatal, because no mathematical step of C1 depends on it.

### Minor

**M1. Imprecise analysis of the arXiv v1 failure (§2.2, lines 219–221).**
- CONSTRUCTOR: "kernel in $\mathbb R^{d-1}$ with $L^1$ norm growing in $j$. So the uniform bound does not follow."
- More precisely, the sharp-annulus kernel in $\mathbb R^{d-1}$ is not in $L^1$ at all; its $L^1$ norm on a unit ball
  grows like $2^{j(d-2)/2}$.
- And more is true: the claimed bound is **false**, already for characteristic functions. For $d=5$ there are
  $f=1_E$ with $|(f_j)_\xi(0)|\ge c\,2^{3j/2}$ (§2.2). Suggested wording: "the claimed uniform bound is false".

**M2. Local versus global for $r<q$ (Theorem 2.8 step 5).**
- Lemma 2.1 is stated for equal exponents, but step 5 says "if only the local form is assumed, use Lemma 2.1 first"
  also when $r<q$. For $r<q$ the local-to-global passage can fail, since Minkowski's inequality goes the wrong way.
- It is not needed here, because ${\rm supp}\,G_{j,\xi}\subset B(0,4)$ meets at most $K\le17^4$ grid cubes of side
  $1/2$. Then $M_\delta G\le8^4\sum_QM_\delta(G1_Q)$, the triangle inequality in $L^r$, and $\|G1_Q\|_q\le\|G\|_q$ give
  the bound with constant $8^4K$.
- Not load-bearing: Theorem K and Prop. 4.7 are global.

**M3. Prop. 2.9(b): the extended-valued Vitali–Carathéodory.**
- Rudin RCA Thm 2.25 is stated for real-valued $f\in L^1$. But $f^q$ may be $+\infty$ on a null set, and this cannot
  be discarded: planes are null sets, and $\mathcal Nf$ sees them.
- The $[0,\infty]$-valued version holds by the same proof: write $f^q=\sum_ic_i1_{E_i}$ with $c_i>0$, take open
  $V_i\supset E_i$ with $c_i|V_i\setminus E_i|<\eta2^{-i}$, and set $v=\sum_ic_i1_{V_i}$. State it.

**M4. Remark 4.8(a) (not used) uses a false input.**
- It applies the remark to "the unrefereed v3 (112), TE$(d_0-\varepsilon,13/4,0)$". With $b=0$ this assertion is
  false as printed for small families: one fully shaded tube has $|\bigcup Y|\sim\delta^3\ll\delta^{4-d}$ (KILLER).
- The input must be the $b=1$ form, which is what the [KZ] lemma actually yields.
- The remark's own bookkeeping checks: rescaling factor $r^{d-a}\ge1$ for $a\ge d$, and final factor
  $(|\mathbb T|/|\mathbb T_3|)^{a-b}\ge1$.

**M5. §2.2 lines 223–224 on math/0511646.**
- CONSTRUCTOR: "the conclusion is at exponents in an open range". This is imprecise.
- The hypothesis at $p$ implies the hypothesis at nearby exponents $p_1<p<p_2$, with exponents $\alpha_i\to\alpha$:
  interpolate with the trivial $L^\infty$ bound (same $\alpha$) and with the trivial $L^1$ bound
  $\|M_\delta g\|_{L^1(S^3)}\le C\delta^{-3}\|g\|_1$.
- Restricted type at $p_1$ and $p_2$ then gives strong type at $p$ itself. This needs $p_1\ge2$, so it works for
  every $p>2$. Rephrase.

**M6. Attribution (the mathematics is unaffected).**
- Lemma F follows Li's Frostman-to-Haar lemma step by step (Li v2, lines 977–1052): the same charts $V_A$, the same
  cutoff $\chi\in C^\infty_0(B(0,3))$ with $\chi=1$ on $B(0,2)$, band-limiting of $P_{j,b}$, Frostman shells, and the
  same factor $2^{j(k(n-k)-t)}$. CONSTRUCTOR uses it without credit.
- Lemma 2.7 is Bourgain's (3.10)–(3.11) together with Oberlin's journal Lemmas 3.2–3.3.
- Theorem 2.11 makes precise Oberlin's remark "A limiting and rescaling argument shows that if $\mathcal N^k$ is
  bounded for some $p<\infty$ from $L^p(\mathbb R^d)$ to $L^1(G(d,k))$, then $(d,k)$ sets must have positive measure."
  (v1 lines 99–101; the same sentence is in the journal).

**M7. Loose constants (cosmetic).**
- Lemma F step 2, "$1\le J\le5$": in fact $J(A)=\sqrt{\det(I+A^TA)}\le1+\|A\|^2<2$.
- Prop. 4.7 step 2: the inclusion $T^\omega_\delta(a)\subset T^{\omega_i}_{3\delta}(a)$ already holds with $2\delta$.

**M8. Theorem 2.8 step 4 (cosmetic).**
- The lower semicontinuity of $(\xi,\omega)\mapsto M^{\xi^\perp}_{2^{-j}}G_{j,\xi}(\omega)$ on $V_2$ is asserted in one
  line. It is true.
- Transport by a continuous local frame $R_\xi:\xi_0^\perp\to\xi^\perp$. Then $G_{j,\xi}\circ R_\xi$ is a product of
  the continuous function $|Xf_j(\xi,R_\xi\cdot)|$ and the indicator of an open set, and the tube indicators are
  lower semicontinuous in $(\omega,b,y)$. Fatou then gives lower semicontinuity of each average, and the sup over $b$
  keeps it.
- Write this out.

**M9. Terminology (§1 line 105).** "(5,2)-Besicovitch set" is defined without a measure-zero condition.
- This is nonstandard but harmless: Theorem 5.1(3) proves positive outer measure for every set with the containment
  property, that is, that no measure-zero ones exist.
- Suggested wording: call these "(5,2)-sets", and state that "no (5,2)-Besicovitch sets exist".

Other notes (not issues with CONSTRUCTOR):
- KILLER places Oberlin's proposition in "Section 4" of math/0512377. It is Section 3 ("The $L^2$ method") in both
  versions; the v1 source label is `fourthsection`.
- Li v2 line 1055 ("By the locally constant property of $f_j$, we have
  $\tilde{\mathcal{M}}^{n,k}(f_j)\lesssim\tilde{\mathcal{M}}^{n,k}_{c2^{-j}}(f_j)$") is true for these **signed**
  operators only via Bernstein's inequality applied to $w\mapsto\int_{x+w+V}f_j$; Li does not say so. Li is not
  used by C1.

---------------------------------------------------------------------------------------------------------------------

## 2. The literature on the lift, checked against the sources

### 2.1 Oberlin's Proposition 3.1: statement verified

- **arXiv v1, lines 414–431** (macros expanded: `\ma`$=\mathcal M$, `\na`$=\mathcal N$, `\rea`$=\mathbb R$): "Suppose
  $k,p \geq 2$ and that a bound for $\mathcal M^{k-1}_\delta$ on $L^p(\mathbb R^{d-1})$ of the form
  $\|\mathcal M^{k-1}_\delta f\|_{L^p(G(d-1,k-1))} \lesssim \delta^{-\frac{\alpha}{p}} \|f\|_{{L^p}(\mathbb R^{d-1})}$ is known.
  Then if $\alpha \geq 1$ we have the bound $\|\mathcal M^k_\delta f\|_{L^{p}(G(d,k))} \lesssim \delta^{-\frac{\alpha - 1}{p}}\|f\|_{L^{p}(\mathbb R^d)}$
  for $f \in L^p(\mathbb R^d)$. If $\alpha < 1$ we have the bound $\|\mathcal N^k f\|_{L^{p}(G(d,k))} \lesssim \|f\|_{L^{p}(\mathbb R^d)}$
  for $f \in L^{p}(\mathbb R^d)$ supported on $B(0,1)$."
- **Journal, p. 93, Proposition 3.1** (equations (12)–(14)): the same statement, word for word.
- CONSTRUCTOR's quotation (lines 176–182) matches. Its quotations of the definitions and the limiting-and-rescaling
  remark (lines 170–173) also match v1. Its quotation of Conjecture 1.1 (line 174) matches up to the typesetting of
  the formulas (v1 lines 111–116 read "For $2 \leq k < d, p > \frac{d}{k}, 1 \leq q \leq k p$" followed by the
  displayed bound).
- **Matching the hypothesis to (★).** In (12), $d-1=4$ and $k-1=1$. Oberlin's 1-plates, "the $\delta$ neighborhood in
  $\mathbb R^d$ of the intersection of $B(a,\frac12)$ with $L+a$", are exactly the tubes $T^\omega_\delta(a-\omega/2)$.
  The invariant probability on $G(4,1)$ corresponds to $\sigma$ on $S^3$, because $M_\delta g$ is even. So Theorem K
  gives (12) for every $p>3$ with some $\alpha<1$.

### 2.2 arXiv v1: the $L^\infty$ step fails, and the claimed bound is false

Lines 521–531, verbatim: "Let $f$ be a nonnegative function supported on the unit ball in $\mathbb R^{d}$. To apply
Lemma \ref{cancellation}, we use a Littlewood-Paley decomposition, writing $f = \sum_{j = 0}^{\infty} f_j$ where
$f_j = f * \phi_j$, $\hat{\phi}_0 = \chi_{B(0,1)}$, and $\hat{\phi}_{j} = \chi_{B(0,2^j)} - \chi_{B(0,2^{j-1})}$ for
$j > 0$. Since $f$ is supported on the unit ball, we may switch the order of integration between convolution and the
$x$-ray transform to obtain $\|(f_j)_{\xi}(y)\|_{L^\infty_{\xi,y}} \lesssim \|f\|_{L^{\infty}(\mathbb R^d)}$ uniformly
in $j$."

**Claim (PROVED, with NUMERICAL confirmation of the constant).** For $d=5$ the displayed bound is false.

*Proof.*
1. Fix $\xi$ and identify $\xi^\perp=\mathbb R^4$. For bounded $f$ supported in $B(0,1)$, the switch of integration
   that Oberlin uses, together with the Fourier slice theorem, gives $(f_j)_\xi=(f)_\xi*k_j$ on $\xi^\perp$.
   - Here $k_j=(1_{\{2^{j-1}\le|\eta|<2^j\}})^\vee$ is the 4-dimensional sharp-annulus kernel.
   - $k_j=K_{2^j}-K_{2^{j-1}}$ with $K_R(w)=R^2|w|^{-2}J_2(2\pi R|w|)$.
   - The line integrals converge absolutely, because the 5-dimensional kernel decays like $|x|^{-3}$.
2. Let $S_\pm=\{w\in B(0,1)\cap\xi^\perp:\pm k_j(w)>0\}$, $E_\pm=\{z\in B(0,1):\pi_\xi z\in S_\pm\}$ and $f_\pm=1_{E_\pm}$.
   Then $(f_\pm)_\xi(w)=2\sqrt{1-|w|^2}\,1_{S_\pm}(w)$, because the whole chord over $w$ lies in $E_\pm$.
3. Hence $(f_{\pm,j})_\xi(0)=\pm\int_{B(0,1)}2\sqrt{1-|w|^2}\,(k_j)_\pm(w)\,dw$. So
   $\max_\pm|(f_{\pm,j})_\xi(0)|\ge I_j/2$, where $I_j=\int_{B(0,1)}2\sqrt{1-|w|^2}\,|k_j(w)|\,dw$.
4. Bessel asymptotics, $|K_R(w)|\approx\pi^{-1}R^{3/2}|w|^{-5/2}|\cos(2\pi R|w|-5\pi/4)|$, give $I_j\ge c\,2^{3j/2}$.
   Since $\|f_\pm\|_\infty=1$, no bound uniform in $j$ holds. ∎

NUMERICAL (`checks_auditor_b.py`, Simpson's rule with 400 points per oscillation):

| $j$ | 1 | 2 | 4 | 8 | 12 | 14 |
|---|---|---|---|---|---|---|
| $I_j/2^{3j/2}$ | 4.2122 | 4.0607 | 3.9705 | 3.9551 | 3.9548 | 3.9548 |

The v1 proof of (14) has a second defect. Lines 569–575 apply the full-plane operator $\mathcal N^{k-1}$ to the
non-compactly-supported $|(f_j)_\xi|$, and bound it by a single $2^{-j}$-plate maximal function with no tail term.
The journal replaces this with local operators.

### 2.3 The journal version (Math. Res. Lett. 14 (2007), no. 1, 87–97)

Provenance:
- The first page reads "Received by the editors December 15, 2005."
- The acknowledgements thank "the anonymous referee for suggesting a reference."
- The reference list adds Smith–Solmon (J. Math. Anal. Appl. 51 (1975)) and updates the Rogers and Mitsis entries
  relative to v1.

Quotations below are from the PDF's text layer; I retyped the mathematics in LaTeX. A second, independent extraction
obtained through the DOI landing page agrees.

- p. 94: "To effectively apply (18), we use a Littlewood-Paley decomposition. Let $\phi_0$ be a Schwartz function with
  $\hat\phi_0\equiv1$ on $B(0,1)$ and with $\hat\phi_0$ supported on $B(0,2)$. For $j>0$, define
  $\phi_j=2^{jd}\phi_0(2^j\cdot)-2^{(j-1)d}\phi_0(2^{j-1}\cdot)$ so that $\hat\phi_j$ is supported on
  $B(0,2^{j+1})\setminus B(0,2^{j-1})$. Functions are decomposed $f=\sum_{j=0}^\infty f_j$ where $f_j=f*\phi_j$."
- pp. 95–96: "Since $f$ is supported on the unit ball, we may switch the order of integration between convolution and
  the x-ray transform to obtain $\|(f_j)_\xi(y)\|_{L^\infty_{\xi,y}}\lesssim\|f\|_{L^\infty(\mathbb R^d)}$ uniformly in
  $j$. Hence, interpolation with (18) gives (21) $\|(f_j)_\xi(y)\|_{L^p_{\xi,y}}\lesssim(2^{-j})^{\frac1p}\|f\|_{L^p(\mathbb R^d)}$
  for any $p\ge2$."
- p. 95, Lemma 3.3: "Define $\mathcal N^{k-1}_{loc}[g](L)=\sup_{a\in\mathbb R^d}\int_{a+(L\cap B(0,\frac12))}g(x)dx$.
  Suppose $\hat g$ is supported on $B(0,\frac1\delta)$. Then $\mathcal N^{k-1}_{loc}[|g|]\lesssim\mathcal M^{k-1}_\delta[|g|]$."
- p. 96: "Proceeding to the proof of (14), we have $f$ supported on the unit ball and we assume that $f$ is
  nonnegative, giving $\mathcal N^k[f]\lesssim\mathcal N^k_{loc}[f]$. As before,
  $\mathcal N^k_{loc}[f](L)\lesssim\mathcal N^{k-1}_{loc}[f_\xi\circ T_\xi^{-1}](M)$ and
  $\mathcal N^{k-1}_{loc}[|(f_j)_\xi\circ T_\xi^{-1}|](M)\lesssim\mathcal M^{k-1}_{2^{-j}}[|(f_j)_\xi\circ T_\xi^{-1}|](M)$,
  giving $\|\mathcal N^kf\|_{L^p(G(d,k))}\lesssim\sum_{j=0}^\infty(2^j)^{\frac{\alpha-1}p}\|f\|_{L^p(\mathbb R^d)}\lesssim\|f\|_{L^p(\mathbb R^d)}$
  when $\alpha<1$."

Re-derivation of the journal proof of (14):
1. $\|\phi_j\|_1\le2\|\phi_0\|_1$. Every line meets $B(0,1)$ in a chord of length $\le2$, so
   $|(f_j)_\xi(y)|\le2\|\phi_j\|_1\|f\|_\infty$. This is CONSTRUCTOR's Lemma 2.5. ✓
2. (18) holds with $R=2^{j-1}$, and the map $f\mapsto(f_j)_\xi$ is linear. Riesz–Thorin with the $L^\infty$ bound
   gives (21). ✓
3. $\mathcal N^k\lesssim\mathcal N^k_{loc}$ for $f$ supported in $B(0,1)$, since a $k$-disc of radius $\le1$ is covered
   by boundedly many discs of radius $1/2$. And $\mathcal N^k_{loc}[f](L)\le\mathcal N^{k-1}_{loc}[f_\xi\circ T_\xi^{-1}](M)$
   by Fubini, since $f\ge0$. ✓
4. Lemma 3.3. Its proof checks: $g=g*\delta^{-d}\phi_0(\cdot/\delta)$, and $|\phi_0|\le\sum_jc_j\chi_{B(y_j,1/2)}$
   with $c\in\ell^1$. Each ball average of a disc integral is bounded by a plate average. ✓
5. Apply (12) in each $\xi^\perp$; its global form is assumed there. With (21) this gives $\sum_j2^{j(\alpha-1)/p}<\infty$. ✓

The omitted routine details are $f_\xi=\sum_j(f_j)_\xi$ on discs (which needs approximation by continuous $f$), and
measurability. Harmless misprints: Lemma 3.2 is stated for $\mathcal M^{k-1}_\delta$ but proved with $k$, and
"$c_j,d_l$" appears for "$c_jd_l$".

**Verdict on the journal proof: VALID, modulo routine details.** CONSTRUCTOR's §2.4 is a more careful version of the
same argument. It uses Riesz–Thorin on $f\mapsto Xf_j$ (also as in the journal), the explicit tail split of Lemma 2.7,
and a measure-theoretic extension.

### 2.4 math/0511646 v1 (unpublished)

- Smooth cutoffs at lines 812–814 ("$\widehat{\varphi} \equiv 1$ on $B(0,1)$ and $\widehat{\varphi}$ is supported in
  $B(0,2)$") and at lines 911–912.
- The key step at lines 936–946 bounds the lifted average by
  $2^{j \alpha} \|g_j\|_{L^{\infty}}^{p-2}\int_{\xi^\perp} |\overline{g_j}_\xi|^2 dx$ "where, for the last inequality,
  we use the assumption that $p \geq 2$." ✓
- The ending at lines 977–985 matches CONSTRUCTOR's quotation (lines 186–190). The final restricted-type and
  interpolation step is legitimate for $p>2$ (M5).
- Misprints ("radii $2^{k-1}$ and $2^{k+1}$", "$\sum_{j=1}^\infty$", "$\log(\frac{c}{d})$") are harmless.

### 2.5 Bourgain GAFA 1 (1991), pp. 161–162

- I compared CONSTRUCTOR's lines 135–161 with the page images: Proposition 3.3, (3.5), (3.6), and (3.7)–(3.19).
  The quoted passages match, and the elisions are marked "[...]". One exception: in (3.6) the scan shows an unclear
  accent mark on the $K$ (300 dpi crop `bg16crop36-16.png`), which CONSTRUCTOR renders as $K_3(p,\delta)$. This is
  immaterial.
- The cutoffs are smooth: (3.8) "$\hat\varphi=1$ on $B(0,1)$, ${\rm supp}\,\hat\varphi\subset B(0,2)$".
- Misprint B7 is confirmed: the scan reads "$\varphi_j(x)=2^j\varphi(2^jx)$ and $\varphi\in\mathcal S(\mathbb R)$".
- (3.10)–(3.11) are the model for Lemma 2.7, and (3.13) for applying (★) in $\xi^\perp$.
- I did not re-check the quotations from pp. 149, 150 and 160.

### 2.6 Li v2

- Theorem 1.4 (lines 235–244), the sentence introducing it (line 234) and line 76 ("which is the best result so
  far") are quoted correctly.
- Lines 1089–1090 are verbatim: "Recall that $g=f_j$, by the rapid decay of $g$ outside $B(0,2)$, we may apply
  (\ref{maximal_hypothesis}) up to an error term."
- CONSTRUCTOR's description, "a gap that can be repaired", is fair. The hypothesis is assumed for
  ${\rm supp}\,g\subset B(0,1)$, while $\mathcal X_{k-1}(f_j)(U,\cdot)$ is not compactly supported. Localization to
  finitely many cubes plus a tail bound repairs it.
- Li is not used by C1.

### 2.7 math/0610942 v1

Corollary `dksetcorollary` (lines 199–208) is quoted correctly. For $(5,2)$: $(1+\sqrt2)+2=3+\sqrt2<5$, so it does
not apply. ✓

---------------------------------------------------------------------------------------------------------------------

## 3. The conversion (§4), re-derived: VALID

Notation: $D=D_*-\varepsilon_0\in(3,4)$, $b_*=1-\alpha_*/3=(D_*-1)/3\in[0,1]$, $D'=D/(D-1)$.

**Definitions in [KZ] v2.**
- A tube is "the $\delta$-neighborhood of a unit line segment in $\RR^4$" (line 91), with no restriction on its
  position.
- A shading "is a set $Y(T)$ that is a union of $\delta$-cubes, each of which intersect $T$" (line 99).
- $\lambda_Y=\frac1{|\mathbb T|}\sum_T\frac{|Y(T)|}{|T|}$ (line 116).

**Prop. 4.1.**
1. (111) is TE$(4-\alpha_*-\varepsilon,\frac{75}{28},1-\alpha_*/3)$ (v2 line 1734). With $\varepsilon=\varepsilon_0$
   this is TE$(D,\frac{75}{28},b_*)$.
2. $Y(T)\subset T'$ (the union of the $\delta$-cubes meeting $T$) and $|T'|\le C_1|T|$, so $\lambda_Y\le C_1$.
3. $D>75/28$ (NUMERICAL: $D_*=3.0305>2.6786$). So $\lambda^D\le C_1^{D-75/28}\lambda^{75/28}$, which gives TE$(D,D,b_*)$.
4. Proposition 11 (v2 lines 211–216, matching CONSTRUCTOR's quotation) needs only $1\le d\le4$ and $0\le b\le1$. Its
   statement has no uniformity or two-ends hypothesis on the conclusion side. ✓
- Residual: TE must hold for every two-ends parameter $\varepsilon_1$, because the proof of Prop. 11 takes
  $\varepsilon_1=\varepsilon/(4d)$. (111) is asserted "for each $\varepsilon>0$" in the TE sense (lines 200–208,
  with $c=c(d,a,b,\varepsilon,\varepsilon_1)$). This is for the Section-3 auditor (§7).

**Lemma A** (compare the proof of [KZ] Thm 2, v2 lines 1752–1790).
- [KZ] pads the family to $|\mathbb T|\sim\delta^{-3}$ (line 1753) and pigeonholes one dyadic level. Lemma A keeps
  $N$ and sums over all levels. Every step checks:
1. $F=\sum\chi_{T'}$ is integer valued in $[0,N]$ and constant on $\delta$-cubes, and $F\ge\sum\chi_T$.
2. $X_k=\{2^k\le F<2^{k+1}\}$ is a union of $\delta$-cubes. $Y_k(T)=T'\cap X_k$ is a union of $\delta$-cubes meeting
   $T$, hence a [KZ] shading, and $\bigcup_TY_k(T)=X_k$ because $F\ge1$ on $X_k$.
3. $\sum_T|Y_k(T)|=\int_{X_k}F\ge2^k|X_k|$. With $|T|\le(v_3+v_4)\delta^3$ this gives
   $\lambda_{Y_k}\ge2^k|X_k|/((v_3+v_4)\delta^3N)$.
4. Prop. 4.1 then gives $2^{kD}|X_k|^{D-1}\le C\delta^{D-4-\varepsilon'}(\delta^3N)^{D-b_*}$. Taking $D$-th roots with
   $(D-1)/D=1/D'$: $2^k|X_k|^{1/D'}\le C\delta^{1-4/D-\varepsilon'/D}(\delta^3N)^{1-b_*/D}$.
5. There are $\le1+\log_2N\le C\log(2/\delta)$ levels, since $N\le C\delta^{-3}$ for $\delta$-separated directions.
   The logarithm is absorbed by $\varepsilon'=D\varepsilon/2$.
6. The last inequality uses $1-b_*/D\ge1-1/D$ (because $b_*\le1$) and $\delta^3N\le C$. ✓

**Lemma B.**
1. $\Omega_s$ is open, since $M_\delta1_E$ is lower semicontinuous (§5). It is symmetric, and empty for $s\ge1$.
2. A maximal projectively $\delta$-separated subset is finite, by packing. Projective separation
   ($|\omega_i\mp\omega_k|\ge\delta$) implies $\delta$-separation for either orientation convention.
3. Maximality gives $\Omega_s\subset\bigcup_i(B(\omega_i,\delta)\cup B(-\omega_i,\delta))$, so
   $\sigma(\Omega_s)\le2c_3\delta^3N$.
4. Choose $T_i$ with $|T_i\cap E|>s|T_i|\ge sv_3\delta^3$. Hölder with exponents $(D,D')$ and the first form of Lemma
   A give $sv_3\delta^3N<|E|^{1/D}C\delta^{1-4/D-\varepsilon}(\delta^3N)^{1-b_*/D}$, that is,
   $(\delta^3N)^{b_*}<Z:=Cs^{-D}|E|\delta^{D-4-D\varepsilon}$.
5. $\min(C,Z^{1/b})\le C^{1-b}Z$ for $0<b\le1$, checked in both cases: if $Z^{1/b}\le C$, then
   $Z^{1/b}=Z\cdot Z^{1/b-1}\le ZC^{1-b}$; otherwise $C=C^{1-b}C^b<C^{1-b}Z$.
6. Hence $\sigma(\Omega_s)\le C\delta^{-(4-D)-D\varepsilon}s^{-D}|E|$. ✓

**Lemma B′.**
- $M_\delta1_E\le K=|E|/(v_3\delta^3)$, and $s^{-D}1_{s<K}\le K^{q-D}s^{-q}$ for $q\ge D$.
- With $q=p_0(D-1)/(p_0-1)$ (exact checks):
  - $q-D=(D-p_0)/(p_0-1)\ge0$ if and only if $p_0\le D$;
  - $1+q-D=q/p_0$;
  - $(4+3q-4D)/(1+q-D)=4-p_0$ identically.
- $\min(1,x^q)\le x^{p_0}$ for $q\ge p_0$.
- The $\delta$-exponent of $B^{p_0}$ is $-\frac{p_0}{q}[(4-D)+3(q-D)+\varepsilon]=-(4-p_0)-\frac{p_0}q\varepsilon$. ✓

**Lemma C.**
1. $Mg\le t/2+M(g1_{g>t/2})$, and $g1_{g>t/2}\le\sum_{k\ge k_t}2^{k+1}1_{E_k}$.
2. The weights $\eta_k=(1-2^{-\gamma})2^{-\gamma(k-k_t)}$ sum to 1. Countable sublinearity forces
   $M1_{E_k}>\eta_kt2^{-k-2}$ for some $k$.
3. The $t$-integral over $\{k_t\le k\}$ is $\le C\sum_{i\le k}2^{(i+2)(p-p_0)}2^{\gamma p_0(k-i)}\le C2^{k(p-p_0)}$,
   because $\gamma p_0<p-p_0$.
4. Then $\sum_k2^{kp}|E_k|\le\|g\|_p^p$.
5. $M_\delta$ has every hypothesis needed: it is positive, monotone, homogeneous, countably sublinear (monotone
   convergence in each tube, and a sup of sums is at most the sum of sups), $M_\delta g=M_\delta|g|$, and
   $\|M_\delta g\|_\infty\le\|g\|_\infty$. ✓

**Theorem K and the ε-budget.**
- $\alpha>\alpha_*$ gives $4-\alpha<D_*$, and $\alpha>4-p$ gives $4-\alpha<p$. So
  $p_0\in(\max(3,4-\alpha),\min(p,D_*))$ exists.
- Then pick $\varepsilon_0<D_*-p_0$ (so $D\ge p_0$ and $D>3$), and $\varepsilon\le\alpha-(4-p_0)$.
- Lemma C gives $\delta^{-(4-p_0+\varepsilon)/p}\le\delta^{-\alpha/p}$ for $\delta\le1$. The estimate is global because
  Lemma B′ is.
- Room: $1-\alpha_*=0.030545$ (exact value in §8). The necessary condition $\alpha\ge4-p$ follows from
  $g=1_{B(0,\delta)}$, since $T^\omega_\delta(0)\supset B(0,\delta)$, so $M_\delta g\ge v_4\delta^4/|T_\delta|\ge c\delta$. ✓

**Cor. 4.2.** For $d<D$, interpolate the $L^{D'}$ bound with $\|\sum\chi_T\|_\infty\le C\delta^{-3}$, using
$\theta=D'/d'$. The $\delta$-exponent is $\theta(1-\frac4D)-3(1-\theta)=1-\frac4d$ exactly. So [KZ]'s Theorem 2 holds
for every $d<D_*$, given (111) and Prop. 11. ✓

**Prop. 4.7.**
- The inclusion holds, even with $2\delta$. The constant is $|T_{3\delta}|/|T_\delta|\le27+27v_4/v_3$ for
  $\delta\le1/3$ (exact check).
- The cover of $S^3$ by $B(\pm\omega_i,\delta)$ gives $\|M_\delta g\|_1\le C\delta^3\sum_iM_{3\delta}g(\omega_i)$.
- Near-extremal tubes and Hölder are applied as stated. The graph of $3\delta$-close pairs has bounded degree, so
  $O(1)$ colour classes are $3\delta$-separated. Lemma A at scale $3\delta\le1$ applies.
- Consequence: $\beta=4/D-1+\varepsilon<1/D$ if and only if $D>3/(1-\varepsilon)$, which holds for small $\varepsilon$.
  Theorem 2.8 needs $q=D\ge2$ and $r=1\le q$. ✓

---------------------------------------------------------------------------------------------------------------------

## 4. The lift (§2.4), re-derived: VALID

**Lemma 2.1.**
- A grid cube of side $1/2$ in $\mathbb R^4$ has half-diagonal $1/2$, so it lies in a translate of $B(0,1)$.
- A tube has diameter $\le1+2\delta\le3$. A closed cube of side 3 meets at most $(3/\tfrac12+1)^4=7^4$ grid cubes.
- So $M_\delta g\le8^4\max_QM_\delta(g1_Q)\le8^4(\sum_QM_\delta(g1_Q)^p)^{1/p}$. ✓
- Equal exponents only (M2).

**Lemma 2.2.** Fix $z=a+s\omega+v$ with $s\in(-r,1+r)\subset[-1,2]$.
- A maximal $\delta/2$-net of $\omega^\perp\cap B(0,r)$ has at most $(4r/\delta+1)^3\le125(r/\delta)^3$ points (for
  $r\ge\delta$). There are three choices of $s_0$.
- So $C_0=375(v_3+v_4)/v_3$. ✓

**Lemma 2.3.** Checked:
- the iterated integral is a positive normalized functional;
- it is continuous for continuous integrands (local continuous frames);
- it is $O(5)$-invariant;
- the $O(5)$-invariant probability on $V_2=O(5)/O(3)$ is unique;
- both pushforwards are invariant, hence equal $\gamma$ and $\sigma$;
- it extends to Borel integrands by monotone class. ✓

**Littlewood–Paley pieces.** $0\le\psi_j\le1$, ${\rm supp}\,\psi_j\subset\{2^{j-1}\le|\zeta|\le2^{j+1}\}$, the sum
telescopes to $\phi(2^{-J}\cdot)$, $K_j=2^{5j}\Psi(2^j\cdot)$ and $\|K_j\|_1=\|\Psi\|_1$. Also $f_j\in\mathcal S$, since
$\hat f$ is smooth for compactly supported $f\in L^1$. ✓

**Lemma 2.4 (the constant 3/4).**
- (a) is Fubini.
- (b) follows from Plancherel on $\xi^\perp$, polar coordinates in $\xi^\perp$ with the normalized $\sigma_\xi$, and the
  second identity of Lemma 2.3. The ratio $|S^3|/|S^4|=2\pi^2/(8\pi^2/3)=3/4$.
- Independent test: for $h$ with $\hat h=e^{-\pi|\zeta|^2}$, the left side is
  $\int_{S^4}\int_{\xi^\perp}e^{-\pi|\eta|^2}d\eta\,d\sigma=1$. The right side is
  $\frac34|S^4|\int_0^\infty e^{-\pi r^2}r^3dr=\frac34\cdot\frac{8\pi^2}3\cdot\frac1{2\pi^2}=1$ (exact). ✓

**Lemma 2.5.** $|Xf_j(\xi,y)|\le\int|K_j(w)|\int|f(y-w+t\xi)|dt\,dw\le2\|K_j\|_1\|f\|_\infty$ (chord $\le2$). This
holds for bounded measurable $f$. ✓

**Lemma 2.6.**
- $L^2$ bound: $\frac34\cdot2^{1-j}\|\psi_j\hat f\|_2^2\le\frac32 2^{-j}\|f\|_2^2$.
- Riesz–Thorin applies to the linear map $f\mapsto Xf_j$ from $L^p(B(0,1))$ to $L^p(\mathcal E,\nu)$; $\nu$ is
  σ-finite. With $\theta=2/q$:
  $\|Xf_j\|_q^q\le(2\|\Psi\|_1)^{q(1-2/q)}\big((\tfrac32)^{1/2}2^{-j/2}\big)^{q\cdot2/q}\|f\|_q^q=\tfrac32(2\|\Psi\|_1)^{q-2}2^{-j}\|f\|_q^q$.
- Approximation: uniform convergence $Xf_{n,j}\to Xf_j$ by Lemma 2.5, then Fatou. ✓

**Lemma 2.7.**
1. A plane integral is a line integral of $H=Xf_j(\xi,\cdot)$ (Fubini). $\hat H=\hat f_j|_{\xi^\perp}$ is supported
   strictly inside $B(0,2^{j+1})$, so $H=H*\check\chi_j$ (both sides are Schwartz).
2. $k(v)=2^{3j}\int\check\chi(2^jv+s\omega)ds$, and $|k(v)|\le C_N2^{3j}(1+2^j{\rm dist}(v,\mathbb R\omega))^{-N}$. The
   bound is uniform in $\omega$, because $|\check\chi(x)|\le C_N(1+|x|)^{-N-1}$ is isotropic.
3. Tails: $|f_j(z)|\le C_N\|f\|_12^{(5-N)j}|z|^{-N}$ for $|z|\ge2$. Then
   $|H(y)|\le C_N\|f\|_12^{(5-N)j}\int(|y|^2+t^2)^{-N/2}dt\le C_N\|f\|_12^{(5-N)j}|y|^{1-N}$, and
   $\|R\|_1\le C_N\|f\|_12^{(5-N)j}$ for $N>5$. The tail contribution is $\le\|k\|_\infty\|R\|_1\le C_N\|f\|_12^{(8-N)j}$.
4. Main part:
   - $A_m$ lies within $r$ of $\ell\cap B(0,5)$, which has length $\le10$. So 10 tubes of radius $r$ suffice, and Lemma
     2.2 applies for $2^{-j}\le r\le1$.
   - For $m>j$, $O(1)$ unit tubes cover $B(0,4)$.
   - On $A_m\setminus A_{m-1}$, $2^j{\rm dist}\ge2^{m-1}$.
   - The shell sum $\sum_{m\le j}2^{N}2^{(3-N)m}+2^{3j}\sum_{m>j}2^{-N(m-1)}$ is bounded for $N\ge4$. ✓

**Theorem 2.8.**
1. Measurability: $(x,L)\mapsto\int_{x+L}h$ is continuous for continuous $h$ with rapid decay, so the sups are lower
   semicontinuous (and see M8).
2. $\sum_{j\le J}f_j=f*2^{5J}\check\phi(2^J\cdot)\to f$ uniformly, dominated by $\min(C,C_N\|f\|_1|y|^{-N})$, which is
   integrable on every plane. So $\mathcal Nf\le\sum_j\widetilde{\mathcal N}f_j$.
3. The $j=0$ term is $\le\|f\|_1\sup_P\int_P|K_0|$.
4. Steps 4–5:
   - Lemma 2.3, then Lemma 2.7 pointwise on $V_2$.
   - The hypothesis transported to $\xi^\perp$ by an isometry, with $\sigma_\xi\leftrightarrow\sigma$.
   - Hölder in $\xi$ ($r\le q$, probability measure), $\|G_{j,\xi}\|_q\le\|Xf_j(\xi,\cdot)\|_q$, and Lemma 2.6.
   - Together: $\le C2^{-j(1/q-\beta)}\|f\|_q+C_N2^{-jN}\|f\|_q$.
5. The geometric sum converges if and only if $\beta<1/q$. With $q=r=p$ and $\beta=\alpha/p$ this is $\alpha<1$
   strictly. At $\alpha=1$ the factors $2^{j\alpha/p}$ and $2^{-j/p}$ cancel exactly, and the series in this argument
   diverges. ✓

---------------------------------------------------------------------------------------------------------------------

## 5. Measure theory, re-derived: VALID

- **§1, lower semicontinuity of $M_\delta g$.** For $g\in L^1_{loc}$ and fixed $a$, $\omega\mapsto\int_{T^\omega_\delta(a)}|g|$
  is continuous by dominated convergence: the indicators converge off the null boundary, and $|g|1_{B(a,3)}$
  dominates. $|T^\omega_\delta(a)|$ does not depend on $\omega$. So $M_\delta g$ is a sup of continuous functions. ✓
- **Prop. 2.9(a).**
  - $h_n=\min\{n,\inf_y(f(y)+n|x-y|)\}$ is finite, since $f=0$ off $B(0,1)$. It is $n$-Lipschitz and increases to $f$
    for lower semicontinuous $f$, including $+\infty$ values.
  - With $c_n\uparrow1_{B(0,1)}$, $g_n=h_nc_n\uparrow f$.
  - On each plane, monotone convergence applies, and $\lim_n\sup_x=\sup_x\lim_n$ for increasing families. Then
    monotone convergence on $G(5,2)$. ✓
- **Prop. 2.9(b).** Valid with the extended-valued Vitali–Carathéodory (M3). Then $u=v^{1/q}1_{B(0,1)}$ is lower
  semicontinuous (product of nonnegative lower semicontinuous functions), $u\ge f$, and $\int u^q\le\int f^q+\eta$. ✓
- **Prop. 2.10.** The half-diagonal of a cube of side $1/3$ in $\mathbb R^5$ is $\sqrt5/6<1$. A cube of side 2 meets at
  most $7^5$ grid cubes. Only finitely many cubes meet ${\rm supp}\,f$, so the max is a finite max. Upper integrals
  are monotone and subadditive. ✓
- **Theorem 2.11.**
  - $\mathcal V=\bigcup_m\mathcal V_m$ by continuity from below of the outer measure $\mathcal H^{2*}$ on a plane
    (Borel regular).
  - Choose an open $U\supset E$ with $|U|<\eta$ (outer regularity, since $|E|^*=0$). Let
    $g=1_{\Phi(U\cap B(0,m))}$; it is lower semicontinuous and $\|g\|_q\le(m^{-5}\eta)^{1/q}$.
  - $\Phi$ is a similarity of ratio $1/m$ that maps translates of $L$ to translates of $L$. So for $L\in\mathcal V_m$,
    $\mathcal Ng(L)\ge m^{-2}\mathcal H^2(U\cap B(0,m)\cap(x_L+L))>m^{-3}$.
  - $\{\mathcal Ng>m^{-3}\}$ is open, so it is a valid Chebyshev set, and
    $\gamma^*(\mathcal V_m)\le m^{3r}C^r(m^{-5}\eta)^{r/q}\to0$. ✓
  - The deduction rightly uses the quantitative bound with $\|g\|_q\to0$, not mere almost-everywhere finiteness of
    $\mathcal Nf$, which alone would not suffice.
- **Theorem 5.1(3)** follows: $\gamma^*(\mathcal V)>0$ forces $|E|^*>0$. A unit disc has $\mathcal H^2=\pi>0$. ✓

---------------------------------------------------------------------------------------------------------------------

## 6. Theorem 5.1 and C2, re-derived

- **Theorem 5.1: VALID given the CITED inputs D1–D6** (§5.2 of CONSTRUCTOR). I re-derived D7–D10. The chain is Theorem K ⟹ Theorem 2.8 ($q=r=p$, $\beta=\alpha/p<1/p$) ⟹ Prop. 2.9
  (lower semicontinuous and Borel $f$) ⟹ Prop. 2.10 (global disc form) ⟹ Theorem 2.11 (positivity). Prop. 4.7 is an
  independent second route to (3). Per S1, Oberlin's journal Proposition 3.1 is a refereed alternative to Theorem
  2.8 for the case $q=r=p$.
- **Lemma F: VALID** (credit Li, M6).
  1. Charts: finitely many rotated copies of $\{V_A:\|A\|<1\}$ cover $G(5,2)$. $\widetilde{\mathcal N}$ commutes with
     rotations because $\psi_j$ is radial, and the Frostman condition is rotation invariant.
  2. The area factor $J(A)\in[1,2)$ (M7).
  3. Removing $\chi$ costs at most $C_N2^{(5-N)j}\|f\|_1$, since $|(y,Ay+b)|\ge|y|\ge2$ off $\{\chi=1\}$.
  4. Band-limiting: $(Ay)\cdot\zeta''=\langle A,\zeta''y^T\rangle$ and $|\zeta''y^T|\le2^{j+1}\cdot3$. So $P_b$ is the
     Fourier transform of a finite measure supported in $|\Theta|\le6\cdot2^j$, and $P_b=P_b*\check\Phi_j$.
  5. Hölder with $\|\check\Phi_j\|_1=O(1)$.
  6. Frostman shells: $2^{6j}\big(\mu(B(A,2^{-j}))+\sum_l2^{-lM}\mu(B(A,2^{l+1-j}))\big)\le C2^{j(6-t)}$ for $M>t$.
  7. The region $|B|\ge4$: $\|f_j\|_\infty\le\|K_j\|_{p'}\|f\|_p=2^{5j/p}\|\Psi\|_{p'}\|f\|_p$, which is integrable
     against $|B|^{-M}$ for $M>6$. ✓
- **Theorem 5.2(1)–(2): VALID.**
  - Choose $\alpha\in(\max(\alpha_*,4-p),\min(1,t-5))$. Then
    $\|\widetilde{\mathcal N}f_j\|_{L^p(\mu)}\le C2^{j(6-t)/p}2^{-j(1-\alpha)/p}\|f\|_p+C2^{-j}\|f\|_p$, which is
    summable because $6-t-1+\alpha<0$.
  - The $j=0$ term is bounded and $\mu$ is finite.
  - For (2): Frostman's lemma for Borel sets (Mattila 1995, Thm 8.8) in a bi-Lipschitz chart gives a compact
    $K\subset\mathcal V$ carrying a $t'$-Frostman $\mu$ with $5+\alpha_*<t'<\dim_H\mathcal V$. Then the proof of Theorem
    2.11 runs with $\mu$ in place of $\gamma$.
  - The threshold $5+\alpha_*=5.969455\ldots$ (exact value in §8) equals Li's condition $t>k(n-k-1)+1+\epsilon$ at
    $(5,2)$ with $\epsilon\downarrow\alpha_*$. ✓
- **Theorem 5.2(3)** (Davies, analytic sets) is CITED, as labeled. **Remark 5.3** is CONDITIONAL, as labeled.
  - Its exponent bookkeeping checks: the $|\zeta|^{-2}$ gain gives $2^{-2j}$, the summability condition is
    $9-t<2-\alpha$, and the $L^\infty$ bound is $\le\pi\|K_j\|_1\|f\|_\infty$ since a 2-disc through $B(0,1)$ has area
    $\le\pi$.
  - "(6,3) is already Bourgain's range" checks: $2^{3-1}+3=7\ge6$.

---------------------------------------------------------------------------------------------------------------------

## 7. Residual risks (outside this audit, or not fully checked)

1. **[KZ] (111) and Proposition 11 are CITED.** Their internal proofs belong to the Section-3 audit.
   - For Prop. 11 I checked the statement (v2 lines 211–216). I also checked the proof's exponent bookkeeping: the
     rescaling factor $r^{d-a}$, and the final factor $(|\mathbb T|/|\mathbb T_3|)^{d-b}\ge1$, which uses
     $\sum x_i^b\ge(\sum x_i)^b$ for $b\le1$.
   - I confirmed the misprints B6: line 220 ($r$ for $r_0$), line 227 ($\delta^{-\varepsilon_1}$ for
     $\delta^{+\varepsilon_1}$), line 240 ("$A:\RR^3\to\RR^3$"), line 247 ($\tilde\delta^{d}$ for $\tilde\delta^{4-d}$),
     line 266 ("$\leq1$" for "$\ge1$").
   - Two [KZ]-internal technicalities are not written out in [KZ]. Rescaled $\delta$-cubes are not on the rescaled
     grid, and rescaled tube pieces have length up to 2 rather than 1. Both look standard to repair: re-grid with a
     constant loss, and split each piece into two unit tubes. I did not write the repair out.
2. **The two-ends parameter.** TE is needed for every $\varepsilon_1$ (see Prop. 4.1 above). This must be confirmed
   in the proof of (111).
3. **The journal text was read through its PDF text layer.** The quoted passages agree with the page layout (page
   headers 92–96) and with a second extraction. Only arXiv v1 of math/0512377 exists.
4. **Not re-checked against the scan:** Bourgain pp. 149, 150 and 160. The v3 sources of [KZ] were downloaded but
   not audited.

---------------------------------------------------------------------------------------------------------------------

## 8. Machine checks (`/agent/work/bes52b/checks_auditor_b.py`, output `checks_auditor_b.out`)

Exact (sympy):
- $\alpha_*=0.969455126474$, $D_*=3.03054487353$, $b_*=0.676848291175$;
- $b_*=(D_*-1)/3$;
- $D_*>75/28$;
- $1-\alpha_*=0.030544874$ and $5+\alpha_*=5.969455126$;
- the three Lemma B′ identities;
- $|S^3|/|S^4|=3/4$, and the Gaussian test of Lemma 2.4 gives exactly 1;
- $|T_{3\delta}|/|T_\delta|\le27+27v_4/v_3$ at $\delta=1/3$.

NUMERICAL: the table in §2.2 ($I_j/2^{3j/2}\to3.9548$, $j=1,\dots,14$), showing that the sharp-cutoff bound of arXiv v1
is false.

**RETURN.**
- (a) VALID, conditional on the CITED [KZ] inputs.
- (b) VALID.
- (b′) VALID WITH FIXES: S1, because the published Oberlin proof does not fail.
- (c) VALID.
- (d) VALID.
- Oberlin's statement is verified verbatim. His proof fails in arXiv v1 (worse than CONSTRUCTOR says) but not in the
  journal.
- Fatal 0, serious 1 (S1), minor 9 (M1–M9).
