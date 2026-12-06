# sidon-ave: AUDITOR1 report (hostile audit of CONSTRUCTOR.md, 2026-12-05)

Object: targets/sidon-ave/CONSTRUCTOR.md (first pass, 2026-12-05).
Source: /agent/work/arxiv/txt/1504.05290v3.txt (BL), in particular:
- the definitions of Sidon and Rademacher-Sidon (TeX lines 50-56) and of $\psi_2(C)$ (lines 73-74);
- thm:CE (lines 77-80) and its proof (lines 537-602);
- thm:RS (lines 91-96), prop:main (lines 97-102), thm:RadMajor / eq:radMaj (lines 127-130);
- Problem pro:Ave = 10.3 (line 614) and the Note added (line 626).

Code: targets/sidon-ave/code/auditor1/ (five scripts, each with its `.out`; see Sec. 5).

---------------------------------------------------------------------------------------------------------------------

## 0. Bottom line

- **No fatal and no serious issue was found.** Every proof I was asked to check is correct as written, up to the
  minor slips listed in Sec. 3. In particular:
  - Theorem A: class membership and both sides;
  - Corollary A' (choice of $L$, $m$, padding);
  - Lemma P, Prop A, Cor A1;
  - Prop D;
  - Lemma ST;
  - all C2 bounds: Prop S, Prop E, Cor U, Theorem B, Lemma C, Prop Ch, Lemma F;
  - all C3 implications (Prop V (a)-(e), given Pisier's F1-F3).
- **C1 (negative answer to the literal Problem 10.3): VALID.** It holds quantitatively ($K_n(2.93,\sqrt2)\ge0.1007\sqrt{\ln n}$)
  and qualitatively (Prop A + BL thm:CE).
- **C2: VALID as stated (partial).** The proved bounds hold, and the open parts are correctly labeled OPEN/CONJECTURE.
- **C3: VALID.** The implications are correct, and V1/V2 are correctly labeled OPEN.
- **11 minor issues (M1-M11).** Two of them are real (if small) mathematical slips:
  - M1: a displayed inequality in Cor A' is false as written because of rounding. The final bound is true.
  - M2: Prop D uses an unproved, true numerical assertion.
  The rest are wording, qualifier or quotation issues.
- **Independent numerics agree with every CONSTRUCTOR table entry.**
  - Exact rational/integer enumeration.
  - Interval arithmetic for the constants.
  - Certified two-sided LP enclosures of the toy reverse constants and Sidon constants.
- **Consistency with KILLER.md.** KILLER.md reached the same conclusions (all items SURVIVES). The typos in BL's
  thm:CE proof noted there are harmless (Sec. 4.3).

---------------------------------------------------------------------------------------------------------------------

## 1. Inputs read and what was run

Read:
- /agent/repos/bourgain72/PROTOCOL.md;
- targets/sidon-ave/NOTE.md, KILLER.md, CONSTRUCTOR.md (all of it);
- the BL TeX lines listed above (all of Sec. "A Counterexample: Theorem thm:CE");
- Pisier MRL 2017 (/agent/work/status_early/1602.02430.txt): Thm 1.7, Thm 1.10, Cor 1.12, Remark 1.18, Prop 2.3,
  Remarks 2.4-2.5, lines 517-520, Remark 2.8;
- Pisier JFAA 2019 (/agent/work/status_early/1704.02969.txt): Thm 1 proof, Remark 2, (10)-(11), Remark 8, Lemma 10;
- Talagrand 2021, Prop 19.4.5 (/agent/work/sidon_union/talagrand_ulb2.txt);
- Astashkin 2017, the remark after Thm 6 (/agent/work/sidon_union/astashkin2017_rus.txt);
- Pisier's slides ("Open question: What about k = 2 or k = 3 ?").

Ran:
- **Constructor scripts.** All four in code/constructor/ were re-run this session, with outputs written to /tmp. All
  four outputs are identical to the committed `.out` files, modulo timings.
- **Auditor scripts.** Five new scripts in code/auditor1/ (Sec. 5).

---------------------------------------------------------------------------------------------------------------------

## 2. Verdicts

| item (CONSTRUCTOR section) | verdict | issues |
|---|---|---|
| Lemma R0, Lemma R (Sec. 1.2) | VALID | - |
| Tools T1-T5, Lemma P (Sec. 1.3) | VALID | - |
| Thm A, class membership: A1(a)(b), A2, A3 incl. (T2) complex endpoint convexity | VALID | - |
| Thm A, the two sides: A1(c), A4, A5, constant $c_A$ | VALID | (M9: observation only) |
| Cor A' ($L$, $m$, padding, constants) | VALID WITH FIXES | M1 |
| Prop A (a) block signs, (b) Lemma P / constants uniform in $m$, (c) all-patterns bound | VALID | - |
| Cor A1 (thm:CE coefficients real; constants 2.066 / 2.31) | VALID | - |
| Prop D | VALID WITH FIXES | M2, M3 |
| Lemma ST (single and $m$ stopped walks; Maurey-Pisier example) | VALID | - |
| Remark on doubly stochastic kernels + LP counterexample (6,4) | VALID | - |
| Prop S (Hilbert, $L^p$, $p\le2$) | VALID | - |
| Prop E ($\ell_\infty^m$) and its sharpness | VALID | - |
| Cor U (incl. $5^d$-net) | VALID | M11 (summary only) |
| Consequence paragraph after Cor U | VALID WITH FIXES | M5 |
| Thm B (controlled Riesz product, induction) | VALID | - |
| Lemma C | VALID | - |
| Prop Ch | VALID | - |
| Lemma F | VALID | - |
| Sec. 4.7 (Conj K labeled CONJECTURE; ML-K reductions) | VALID | - |
| Prop V (a)-(e) and F1-F3 (hypotheses vs Pisier MRL) | VALID | - |
| Route W example (Sec. 5.4; route labeled FAILED) | VALID | - |
| Sec. 5.5 ($\gamma\le\sqrt2/m$; Elton reduction; alternating-pattern example) | VALID | - |
| Sec. 0 summary / answers / ledger | VALID WITH FIXES | M1, M3, M4, M11 |
| Numerics Sec. 7 (all tables reproduced) | VALID | M8 (wording) |
| Literature quotes (Sec. 6) | VALID WITH FIXES (cosmetic) | M6, M7 |

---------------------------------------------------------------------------------------------------------------------

## 3. Issue list

**Fatal:** none.

**Serious:** none.

**Minor:**

- **M1 (Cor A', rounding; Sec. 0 table line 33, Sec. 2.3 line 293, ledger line 994).**
  - *Problem.* The display $K\ge\max(1,0.0838\sqrt{\log_2n})\ge0.1007\sqrt{\ln n}$ has a false second inequality for
    $\ln n>98.6$.
    - For $\ln n>98.6$ the right side exceeds $1$.
    - The other term is $0.0838\sqrt{\log_2n}=(0.0838/\sqrt{\ln2})\sqrt{\ln n}=0.100654\sqrt{\ln n}$, which is
      $<0.1007\sqrt{\ln n}$.
  - *Conclusion still true.* The proof gives $K\ge(c_A/2)\sqrt{\log_2n}$ with $c_A/2=0.0838571\ldots$, which is
    $0.1007227\sqrt{\ln n}$ (interval-certified, a3).
  - *Fix.* Write $0.08385$ (or $c_A/2$) instead of $0.0838$, or $0.1006$ instead of $0.1007$.
- **M2 (Prop D, line 420).**
  - *Problem.* "$B\le A_*$, which holds for $L\ge16$" is asserted without proof. It is true but tight: at $L=18$,
    $B=8$ and $A_*=8.0456$.
  - *Why the obvious argument fails.* The continuous bound $\theta\sqrt L+1\le A_*$ only holds from $L=19$ on. At
    $L=16,17,18$ one needs the floor.
  - *Fix.* Add the line: "for $L\ge19$, $\lfloor\theta\sqrt L\rfloor+1\le\theta\sqrt L+1\le A_*$, since
    $A_*-\theta\sqrt L-1$ is increasing for $L\ge4$ and positive at $19$; $L=16,17,18$ by direct check."
    Certified in a3, together with $B\le A_*$ for all $16\le L\le10^5$.
- **M3 ("Sidon with constant 1"; line 38, line 877, ledger line 1000).**
  - *Problem.* The proof gives the real Sidon constant $\kappa_{\mathbb R}(\Psi)=1$, and only $\kappa(\Psi)\le\pi/2$
    for complex coefficients. BL's Sidon definition (TeX line 50) uses complex coefficients. Sec. 3.3 itself states it
    correctly.
  - *Fix.* Say "real Sidon constant 1 (complex $\le\pi/2$)" in the summary lines.
- **M4 (Sec. 0, answer 2, lines 60-61).**
  - *Problem.* "The order is $\sqrt{\log}$ in every sub-case we could settle: ... and stopped-walk systems
    ($\le p_L^{-2m}$)". Stopped walks give $O(1)$ for bounded $m$, as the Sec. 4 table says ("$\Theta(1)$ for
    $m=O(1)$"). The sentence contradicts the table.
  - *Fix.* Move stopped walks to the $\Theta(1)$ list.
- **M5 (Sec. 4.2, Consequence, lines 527-529).**
  - *Problem.* "(equivalently $\dim X\gg K^2/C^4$)" is not an equivalence. Prop E constrains the number of $\ell_\infty$
    coordinates, $m\ge\frac12e^{K^2/(4C^4)}$. Cor U gives the separate and much weaker
    $d\ge (K^2/(16C^4)-\ln2)/\ln5$.
  - *Fix.* Replace "equivalently" by "and, by Cor U,".
- **M6 (normalization; lines 24-25, 89-90).**
  - *Problem.* BL say "the Orlicz norm associated to $\psi_2(x)=e^{|x|^2}-1$" (TeX line 74). If they mean the Orlicz
    (Amemiya) norm rather than the Luxemburg norm, every explicit $\psi_2$ constant changes by a factor in $[1,2]$
    (2.9212 becomes at most 5.84).
  - *Impact.* Nothing qualitative or order-of-growth changes. CONSTRUCTOR declares its convention, so this is
    presentational.
  - *Fix.* One sentence noting the factor-2 equivalence.
- **M7 ("verbatim" quotes).**
  - The thm:CE quote (line 374) writes $\{\phi_0,\ldots,\phi_n\}$; the TeX has `\{\phi_0,\phi_1,\ldots, \phi_n \}`.
  - The Problem 10.3 quote (line 821) writes $\phi_1,\ldots,\phi_n$; the TeX has `\phi_1,\phi_2,\ldots,\phi_n`.
  - The Pisier "Lemma 10" quote (lines 601, 841) is the sentence introducing Lemma 10 (JFAA line 351), not the
    lemma's statement.
  - All of this is cosmetic. Every other quote I checked is exact: the Note added, MRL Remark 2.8, JFAA Remark 8,
    Talagrand Prop 19.4.5, Pisier's slides, and Astashkin's remark after Thm 6.
- **M8 (Sec. 2.2 line 264, Sec. 7.3 line 928).**
  - *Problem.* "Actual $\psi_2$ ratios are 1.23-1.55" are the values at five hand-picked coefficient vectors.
  - *Evidence.* An adversarial search (a2) reaches $1.5831$ at $L=12$. The numerical constant is therefore
    $\ge1.583$, still far below the proved $2.3094$.
  - *Fix.* Say "at the test vectors".
- **M9 (observation, not an error).**
  - *What.* The explicit constants are weak. $c_A\sqrt L>1$ only for $L\ge36$, so Cor A' improves on the trivial
    $K\ge1$ only for $\log_2n>142$.
  - *Evidence the effect appears early.* The certified exact lower bounds of a1 for $m=2^L$ give $K(\Phi_{L,2^L})\ge$:
    - $1.146$ at $L=6$ ($n=384$);
    - $1.5226$ at $L=8$;
    - $1.9168$ at $L=12$.
  - *Suggestion.* CONSTRUCTOR could quote these values.
- **M10 (cosmetic, line 980).**
  - *Problem.* "BL's thm:CE functions need not be centered". With Paley indexing ($W_0\equiv1$, so $W_1,\dots,W_n$ are
    non-constant) they are centered under $\Psi d\mu$, by the symmetry $r\mapsto-r$.
  - *Impact.* None: the block signs make centering irrelevant.
- **M11 (missing qualifier; Sec. 0 answer 2 line 59, ledger line 1005).**
  - *Problem.* "in general $K_n(C,M)\le\min(M\sqrt n,2C^2\sqrt{(n+1)\ln2})$" holds for real systems. $K_n(C,M)$ ranges
    over complex systems too, where Cor U proves $4C^2$. Sec. 0's results table and Sec. 4.2 carry the qualifier.
  - *Fix.* Add "for real systems ($4C^2$ for complex ones)".

---------------------------------------------------------------------------------------------------------------------

## 4. Audit notes (what was checked, step by step)

### 4.1 Theorem A, class membership

- **A1(a)** is pathwise (the walk freezes after the first exit), and was verified by full enumeration for
  $3\le L\le16$ (a1).
- **A1(b), $p_k^2\ge\frac12$.**
  - Up to the first exit, $S=W$ (the unstopped walk), so $\{v_k=0\}\subset\{\max_{j\le k-1}|W_j|>T\}$.
  - (T1) (Doob's maximal inequality for $e^{\lambda W}$ plus Hoeffding with $\ell_j=2$) gives probability
    $\le2e^{-T^2/(2(k-1))}$.
  - $T^2/(2(k-1))=\theta^2L/(2(k-1))>\theta^2/2=2\ln2$, hence $1-p_k^2<\frac12$. The inequality is in fact strict.
  - Exact integer DP (a1): $\min_kp_k^2\ge0.8083$ for every $L\le1500$; the minimum is at $L=1342$.
- **A2.** The MDS and independence arguments are correct. The Gram matrix is exact (rational) for $L\le16$ and on the
  full product space for 8 toy $(L,T,m)$ (a1).
- **A3 (MGF along the lexicographic filtration).**
  - $v_{R,k}$ is a function of $\omega_{R,1},\dots,\omega_{R,k-1}$, which all precede $(R,k)$ lexicographically.
  - $\omega_{R,k}$ is independent of $\mathcal H_{t-1}$.
  - $\cosh x\le e^{x^2/2}$ and $v/(2p_k^2)\le1$, so the proxy is $\sigma^2=2|a|^2$.
  - The tower property is used once over all $n$ terms, so independence of the blocks is not even needed separately.
  - Adversarial check (a2): $\sup\log\mathbb Ee^{\lambda\langle a,\varphi\rangle}/(\lambda^2|a|^2)=0.5001\le1$.
- **(T2) Gaussian trick.**
  - Real: $\mathbb Ee^{sX^2}\le(1-2s\sigma^2)^{-1/2}$, giving $t=\sqrt{8/3}\sigma$.
  - Complex: Cauchy-Schwarz, then $x\mapsto-\ln(1-4sx)$ is convex. Hence
    $x\mapsto-\frac14[\ln(1-4sx)+\ln(1-4s(\sigma^2-x))]$ is convex on $[0,\sigma^2]$ and maximal at the endpoints.
    So $\mathbb Ee^{s(U^2+V^2)}\le(1-4s\sigma^2)^{-1/4}$ and $t=\sqrt{64/15}\sigma$.
  - Full proxy: $4/\sqrt3\,\sigma$.
  - With $\sigma=\sqrt2|a|$ this gives $4/\sqrt3=2.309401$ and $\sqrt{128/15}=2.921187$. In Pisier's $\le e$
    normalization: $2.150830$ and $2.854691$.
  - Checked symbolically (a2(a)); endpoint convexity checked numerically (a2(b)). Adversarial $\psi_2$ ratios are
    $\le1.5831$ (a2(d)).

### 4.2 Theorem A, the two sides, and Corollary A'

- **Cap.** Integer $\pm1$ steps and freezing give $|S_k|\le\lfloor T\rfloor+1$, with $\lfloor T\rfloor$ certified
  from a $3\cdot10^{-63}$-wide enclosure of $\ln2$ (a1).
- **$\varphi$ side.** It is exactly $\max_R|S^R_L|$.
- **Rademacher side.**
  - The all-plus event in some block has probability $1-(1-2^{-L})^m\ge1-e^{-1}$, and $\sum p_k\ge L/\sqrt2$.
  - Full-product-space brute force for 8 toys confirms the closed forms of both sides exactly (a1(4)).
- **Arithmetic.**
  - $\lfloor\theta\sqrt L\rfloor+1\le(\theta+1)\sqrt L$.
  - $c_A\in[0.16771422721909247197,0.16771422721909247198]$.
  - The chain $(1-e^{-1})(L/\sqrt2)/(\lfloor\theta\sqrt L\rfloor+1)\ge c_A\sqrt L$ is verified for all $L\le10^5$ in
    interval arithmetic (a3); the minimal ratio$/\sqrt L$ is $0.2107$, at $L=2$.
  - Asymptotic constant: $0.268437$.
- **Certified exact ratio lower bounds** (a1(5); $m=2^L$; dyadic $p'_k\le p_k$ on the Rademacher side, valid by
  contraction):

  | $L$ | $\varphi$ side (exact) | ratio $\ge$ |
  |---|---|---|
  | 4 | 3.7639 | 1.000 |
  | 6 | 4.9839 | 1.146 |
  | 8 | 5 | 1.5226 |
  | 10 | 6 | 1.6049 |
  | 12 | 6 | 1.9168 |

  These agree with CONSTRUCTOR Sec. 7.2.
- **Cor A'.**
  - $L=\lfloor\frac12\log_2n\rfloor$ and $m=\lfloor n/L\rfloor$. The chain is
    $m\ge n/L-1\ge2n/\log_2n-1\ge\sqrt n\ge2^L$.
  - The middle step: $g(x)=2x/\log_2x-1-\sqrt x$ has $g(16)=3$ and $g'>0$ on $[16,\infty)$ (certified grid to
    $10^{12}$ plus an analytic tail).
  - Exact integer verification for every $16\le n\le2\cdot10^6$ of $m\ge2^L$, $L\ge\frac14\log_2n$ and padding
    $<L$, plus spot checks at $n\approx2^e$ for $e\le1000$ (a3).
  - Padding by independent Rademachers keeps orthonormality, the bound, and the MGF bound (product,
    $e^{\lambda^2a^2/2}\le e^{\lambda^2a^2}$). Setting $x=0$ on the padding leaves both sides unchanged.
  - For $n<16$, Rademacher systems have complex $\psi_2$ constant $\le2.066$, so they lie in the class.
  - Only M1 (rounding) is wrong.

### 4.3 Prop A and Cor A1

- **(a) Orthogonality via the signs.**
  - $\mathbb E\rho_R\rho_{R'}=0$ for $R\ne R'$, so no centering is needed.
  - Tested on the non-centered base system $W=\{1,w_1,w_2,w_1w_2\}$ (a5(1)): without signs the Gram entry between the
    two constant functions is $1$; with signs the Gram matrix is exactly $I$ ($m=2,3$).
- **(b) $\psi_2$ constants, uniform in $m$.**
  - Lemma P's proof is correct: $\mathbb EY^{2k}\le k!s^{2k}$ and $\binom{2k}k\ge2^k$.
  - The summands $\rho_RY_R$ are independent, symmetric, and satisfy $\Vert\rho_RY_R\Vert_{\psi_2}=\Vert Y_R\Vert_{\psi_2}\le C|a_R|$.
    The product of MGFs gives proxy $C^2|a|^2$ for every $m$.
  - Complex systems: $\operatorname{Re}$ and $\operatorname{Im}$ each have proxy $C^2|a|^2$, hence $4/\sqrt3$.
  - Numerically, for $W$: real-coefficient $C=1.5765$. The copies' sup ratios are $1.5765$, $1.6381$, $1.6558$ for
    $m=1,2,3$, against $\sqrt{8/3}C=2.574$; the complex ratios stay $\le3.256$.
  - Lemma P on 3000 random symmetric laws: $\le0.693$ against $1$ (a2(e)).
- **(c) Lower bound.**
  - Correct. The complex sign vector with $|\sum a_ks^*_k|\ge\frac2\pi\sum|a_k|$ follows by averaging
    $\sum|\operatorname{Re}(e^{it}a_k)|$ over $t$.
  - Exact test on $W$ with $a=(1,1,1,-1)/4$:

    | $m$ | 1 | 2 | 4 | 16 | 64 | 256 |
    |---|---|---|---|---|---|---|
    | ratio | 0.750 | 1.094 | 1.394 | 1.882 | 1.9998 | 2.0000 |

    The ratio is always $\ge(1-(15/16)^m)\kappa_{\mathbb R}(W)$ and tends to $\kappa_{\mathbb R}(W)=2$ (a5).
  - LP (float): $K(W^{(1)})=1.5$ and $K(W^{(2)})=1.75$. This is consistent with the bound, which is only informative
    for large $m$.
- **Cor A1.**
  - The thm:CE system lives on $(\Omega_1\times\Omega_2,\Psi d\mu)$. It is real-valued, bounded by $7$, and $\psi_2$
    via $\Lambda(p)\lesssim\sqrt p$ (TeX lines 582-590).
  - The bad coefficients $a_0=-1/\sqrt{\log n}$, $a_i=1/n$ are real (lines 593-600). I re-derived
    $|\sum a_i\phi_i|\le(1/\sqrt{\log n}+\sqrt{\log n}/n)\cdot6\lesssim1/\sqrt{\log n}$.
  - BL's displays contain typos, all harmless: $\psi_0$ for $\phi_0$, $\Omega_1/\Omega_2$ swapped in the $\psi_2$
    lemma, $\sigma_nW_n$ for $\sigma_iW_i$, and the sign and power of the second term.
  - Prop A uses only the real-coefficient $\psi_2$ property. Since $\sqrt{64/15}=2.06559<2.066$ and
    $4/\sqrt3=2.30940<2.31$, the stated classes are right.
  - Passing to finite subsystems is legitimate.

### 4.4 Prop D

- **Orthonormality** ($\xi(1-\xi)=0$) and the **bound** are correct.
- **$\psi_2$.** $\mathbb Ee^{|f|^2/t^2}$ is a $\delta$-mixture, so the constant is at most the larger of the two
  pieces.
- **Sidon constants.** $\kappa_{\mathbb R}=1$: $a=e_1$ gives $\ge1$, and the event $\{\xi=1,r'=\operatorname{sgn}a\}$
  (which needs $\delta>0$) gives $\le1$. Also $\kappa\le\pi/2$.
- **Reverse bound.** The $\Psi$ side is $\delta A+(1-\delta)\mathbb E\max|S|\le\delta A+B$. With $\delta=B/A_*$ the
  ratio is $\ge\frac AB\cdot\frac{A_*}{A+A_*}\ge A_*/(2B)\ge(c_A/2)\sqrt L$. Correct, apart from M2.
- **Toy check** (a5(4); $(L,T,m)=(3,1,2)$, $\delta=\frac12$): LP $\kappa_{\mathbb R}(\Psi)=1.000000$ and
  $K(\Psi)=1.2612\ge$ the mixture test ratio $1.0043$.

### 4.5 Lemma ST (single and $m$ walks)

- **Proof.** $M_L=M_\tau+\sum_{k>\tau}\omega_kz_k$. Since $\{\tau=t\}\in\mathcal F_t$ is independent of
  $\omega_{t+1..L}$, the remainder has expectation $\sum_{t<L}P(\tau=t)\,\mathbb E\Vert\sum_{k>t}r_kz_k\Vert\le(1-p_L^2)\,\mathbb E\Vert\sum r_kz_k\Vert$
  by (T5). Contraction then removes the $p_k$. Correct.
- **$m$ blocks.** The factor $1-p_L^{2m}$ is correct (the conditioning is on the vector of stopping times).
- **Maurey-Pisier example.** Pisier's Remark 2 example (JFAA lines 142-161) has
  $\{T_n\ge k\}=\{\sup_{j<k}|M_j|\le a_n\}$, which is exactly $\{v_k=1\}$. So Lemma ST applies with
  $\tau=T_n\wedge n$ and gives $K\le(1+\varepsilon)^2$.
- **Restarting walks.** The claim that the Thm 1 version (thresholds $a_{n-1}$ growing, so frozen walks can restart)
  is not covered is correct.
- **Certified LPs** (a4). Every walk toy and three random stopping times satisfy $K\le p_L^{-2m}$. For example, the
  random $\tau$ give $1.4934\le2$, $2.0258\le3.2$ and $2.4880\le5.33$.

### 4.6 Remark on doubly stochastic kernels and the toy constants

- The one-line proof ($\varepsilon=\operatorname{sgn}a$, $k\ge0$, $\int k(\varepsilon,\cdot)=K$) is correct.
- Certified enclosures (a4) confirm the claimed comparisons:

  | toy | $K$ | $\kappa_{\mathbb R}$ | comparison |
  |---|---|---|---|
  | $(8,3)$ | $1.216001$ | $1.900720$ | $K<\kappa_{\mathbb R}$ |
  | $(5,1)$ | $2.414214$ | $2.207107$ | $K>\kappa_{\mathbb R}$ |
  | $(6,4)$ | $1.064550$ | $1.387298$ | $K<\kappa_{\mathbb R}$ |

  Both endpoints of each enclosure agree to 6 decimals. At $(6,4)$, $K_+$ is $1.06455$ (float).

### 4.7 C2 upper bounds

- **Prop S.**
  - (T4): $e^y\ge1+y^2/2$ gives $\mathbb E|f|^4\le2t^4$; Hölder gives $\mathbb E|f|\ge(\mathbb E|f|^2)^{3/2}/(\mathbb E|f|^4)^{1/2}$.
  - Hilbert case: Minkowski in $L^2(\mu)$ over an orthonormal basis of $\operatorname{span}\{x_j\}$.
  - $L^p$ case: Khintchine with constant 1 for $p\le2$, then Minkowski's integral inequality.
  - Correct. Boundedness is indeed not used.
- **Prop E.** The subgaussian maximum over $2m$ variables gives $\sqrt{2\ln2m}\max|a_i|_2$. The $\varphi$ side is
  $\ge\max_i|a_i|_2/(\sqrt2C^2)$. The complex factor 2 is from splitting into real and imaginary parts. Correct.
  Sharpness: $c_A\sqrt{\log_2m}=0.20145\sqrt{\ln m}$.
- **Cor U.**
  - $m=2^n$ gives $\ln2m=(n+1)\ln2$.
  - A $\frac12$-net of the dual sphere has at most $5^d$ points and distortion $\le2$, which gives
    $4C^2\sqrt{d\ln5+\ln2}$. Correct (see M11 for the qualifier).
- **Theorem B.**
  - Step 1: $Q_\eta$ is a probability once $c_j\le1$, and its conditional law is $(1\pm\eta_jc_jv_j)/2$.
  - Step 2, mass: $\mathbb E_\varepsilon k=K$ by integrating $\varepsilon_{R,L},\varepsilon_{R,L-1},\dots$ in turn.
  - Step 2, reproduction:
    - the later factors integrate to 1 conditionally;
    - the earlier factors are the $Q$-density;
    - the cross term $\mathbb E[\cdots\omega_iv_i]=0$, and $\omega_i^2v_i^2=v_i$, giving $\varepsilon_ic_iq_i/p_i$.
  - Step 3 (induction):
    - drift $|D_k|\le(i-1)/(4\sqrt L)\le\sqrt L/4$;
    - $N$ is a $Q$-martingale with increments in $[A_j,A_j+2]$, where $A_j=(-1-\eta_jc_j)v_j$ is predictable (if
      $v_j=0$ the increment is $0\in[0,2]$);
    - Azuma under $Q$ with $\sum\ell^2=4(i-1)$;
    - $2e^{-(\theta-1/4)^2/2}\in[0.73482722532937,0.73482722532938]<3/4$ (a3).
  - The remark constants $15.1219$ and $15.0831$ are reproduced (a3; floating root-finding).
  - Independent implementation (a5(5)):
    - over all prefixes, $\min q_i\ge0.8587$ for $L\le12$ at $K=16\sqrt L$;
    - $k\ge0$, $\max|\mathbb E_\varepsilon k-K|\le1.1\cdot10^{-13}$ and reproduction error $\le4\cdot10^{-14}$ for
      $(L,m)=(6,1),(8,1),(3,2),(4,2)$;
    - the minimal feasible kernel constants for the toys, $1.93185$, $3.05896$ and $1.55167$, reproduce the
      "Riesz kernel" column of CONSTRUCTOR Sec. 7.6 exactly.
- **Lemma C.** Correct: $c_j\le1/(K\sigma^2)$ because $Q\ll P$ and $V_j\ge\sigma^2$ a.s.; positivity needs
  $c_j\le1/M$. On six random martingale-difference sequences the LP gives $K$ between $1.099$ and $1.211$, always
  $\le M/\sigma^2$ (a4; float).
- **Prop Ch.** Hölder on singular values, $\mathbb E\operatorname{tr}(AA^T)^2=2k^3-k^2$ and Jensen are all correct.
  - Exact enumeration of all $\pm1$ matrices for $k=2,3,4$ gives $12,45,112$, as claimed.
  - $\mathbb E\Vert A\Vert_{S_1}=2.414,4.382,6.759$, each $\ge k^{3/2}/\sqrt2$.
  - The $\psi_2$ lower bound $\ge\sqrt{k/\ln4}$ holds (exact laws, $k\le12$) (a5(2)).
- **Lemma F.** On $[-1,1]^n$ (diameter 2), Talagrand's convex concentration gives the constant $16$, and integrating
  the tail gives $8\sqrt\pi M|a|_2$. BL thm:RS needs only $\Vert\phi_j\Vert_2=1$ and $\psi_2(C)$ (TeX lines 91-96).
  Correct.
- **Sec. 4.7.** By Lemma R, ML-K is the upper half of Conj K. By Prop E it holds for $|T|\le n^A$ with
  $c=2C^2\sqrt{A+1}$ ($n\ge2$). Conj K is properly tagged CONJECTURE.

### 4.8 C3

- **Prop V (a)-(e).**
  - (a): Literal $\Rightarrow$ V1 with $\beta=\gamma/K$ (apply the literal inequality to $\lambda_jx_j$), and
    V1 $\Rightarrow$ V2.
  - (b), (c), (e): take $X=L^\infty$ and $x_j=\varphi_j/M$ (resp. $\psi_j/M'$). The hypothesis is BL thm:RS (resp.
    RS of $\psi$), and $\Vert G\Vert_{L^\infty(\mu\otimes\mu)}\ge\int\Vert G(\omega,\cdot)\Vert_\infty d\mu(\omega)$.
  - (d): F2 puts $\psi\otimes\psi$ in $\mathcal D(M^2,D(M,\gamma))$, then apply V2($\mathcal D$) with $x_j=\psi_j/M$.
  - All five implications are correct. "V1 is the exact converse of prop:main" is right once phases are absorbed into
    $x_j$.
- **F1.** MRL Thm 1.7 (line 254) applies to $\overline\varphi$. It is biorthogonal to $\varphi$, and "C-subGaussian"
  (the $\le e$ normalization) is implied by the Luxemburg $\psi_2(C)$.
- **F2.** MRL Remark 2.5 (line 610) needs biorthogonal $L^\infty$ sequences with $\Vert\cdot\Vert_\infty\le1$ on one
  side, which the pair $(M\psi_n,\overline{\psi_n}/M)$ satisfies. Prop 2.3 (line 587) then gives membership in
  $\mathcal D$, and the RS/randomly-Sidon equivalence for bounded systems is at lines 517-520.
- **F3.** MRL Thm 1.10 / Cor 1.12 (lines 280, 312), with the rescaling of Remark 1.18 (line 471).
- **Route W example.** All claims verified:
  - $nc^2-2c+\delta=0$ with $c=(1-1/\sqrt2)/n$, since $(u-1)^2=\frac12$ for $u=1-1/\sqrt2$;
  - exact Gram $=I$ by sympy for $n=2..7$;
  - the bound $(2-1/\sqrt2)/\sqrt{1-\delta}$;
  - $\kappa_{\mathbb R}\le2-1/\sqrt2$ (LP: $1.000$, $1.011$, $1.082$, $1.124$ for $n=2..5$);
  - the tensor-power $\psi_2$ lower bound.

  The route is correctly tagged FAILED, with nothing refuted.
- **Sec. 5.5.**
  - $\gamma\le\sqrt2/m$ is correct.
  - The Elton reduction is correct (real scalars, as stated). Pointwise
    $\Vert\sum_J\varphi_jx_j\Vert\ge\delta\sum_J|\varphi_j|$ and $\int|\varphi_j|\ge1/(\sqrt2C^2)$.
  - The alternating pattern never stops (since $\theta\sqrt L>1$), which gives $(1-e^{-1})\lceil L/2\rceil$ on $J$.
  - V1 and V2 are properly labeled OPEN.
  - "The Note's implication is vacuous" is right: it is an implication from a false premise.

---------------------------------------------------------------------------------------------------------------------

## 5. Independent computations (code/auditor1/)

Certification levels:
- EXACT: rational or integer arithmetic.
- CERTIFIED: mpmath interval arithmetic, or LP solutions rounded and then verified exactly or in intervals.
- NUMERICAL: floating point, used as sanity checks only.

- **a1_exact_block.py** (EXACT; 26 s):
  - an enclosure of $\ln2$ (width $3\cdot10^{-63}$) and certified $\lfloor\theta\sqrt L\rfloor$;
  - full enumeration of one block for $3\le L\le16$: A1(a), A1(c), Gram, MDS for every prefix;
  - an exact integer DP for $\min_kp_k^2$, $L\le1500$;
  - brute force over the full product space for 8 toy $(L,T,m)$ against the closed forms of both sides;
  - certified exact lower bounds on the Theorem A ratio for $m=2^L$, $L=4..12$, using the exact law of
    $\max$ over $m$ i.i.d. blocks.
- **a2_psi2.py** (sympy EXACT for the constants; the rest NUMERICAL):
  - the Gaussian-trick constants;
  - endpoint convexity;
  - an adversarial search of the A3 MGF ratio ($0.5001\le1$);
  - adversarial $\psi_2$ ratios ($\le1.5831$);
  - Lemma P on random laws ($0.693\le1$).
- **a3_arith.py** (CERTIFIED, 50-digit intervals, plus EXACT integers; 11 s):
  - all constants;
  - the Theorem A chain for $L\le10^5$;
  - Cor A' for $16\le n\le2\cdot10^6$, spot checks to $2^{1000}$, and $g'>0$;
  - Prop D: $B\le A_*$ for $16\le L\le10^5$ and the continuous bound from $L=19$;
  - Theorem B: $0.734827<3/4$; the thresholds $15.12$ and $15.08$ by floating root-finding.
- **a4_lp_certified.py** (CERTIFIED; 2.4 min).
  - *Independent LPs.* The test-vector LP (the dual of CONSTRUCTOR's kernel LP) and a separately coded kernel LP.
    They agree to $10^{-6}$ on all 8 walk toys.
  - *Lower bounds.* LP test vectors are rounded to $\mathbb Z/10^9$ and evaluated exactly, with $p_j$ in intervals.
  - *Upper bounds.* The rounded kernel is corrected by $\sum_jr_j(\varepsilon)\varphi_j$, which restores the
    reproduction identities exactly by orthonormality; the cost $\le\sum_j\mathbb E|r_j|/p_j$ is bounded in
    intervals.
  - *Sidon constants.* $\kappa_{\mathbb R}$ is certified the same way, with a corrected dual measure for each sign
    pattern.
  - *Also included.* Random stopping times (Lemma ST) and random martingale-difference sequences (Lemma C, float).
  - *Results.* Every CONSTRUCTOR Sec. 7.6 value is confirmed:

    | toy | $K$ | $\kappa_{\mathbb R}$ |
    |---|---|---|
    | $(3,1,1)$ | $1.707107$ | $1.707107$ |
    | $(4,1,1)$ | $1.707107$ | $1.707107$ |
    | $(5,1,1)$ | $2.414214$ | $2.207107$ |
    | $(6,1,1)$ | $2.414214$ | $2.207107$ |
    | $(6,4,1)$ | $1.064550$ | $1.387298$ |
    | $(7,2,1)$ | $1.436467$ | $2.077350$ |
    | $(8,3,1)$ | $1.216001$ | $1.900720$ |
    | $(3,1,2)$ | $1.707107$ | - |

    Both endpoints of each enclosure agree to 6 decimals.
- **a5_misc.py** (mixed; 56 s):
  - Prop A on a non-centered base system (exact Gram; NUMERICAL $\psi_2$; EXACT Prop A test ratios; float LP);
  - Prop Ch (EXACT moments, float SVD);
  - Route W (sympy EXACT Gram, float LP for $\kappa_{\mathbb R}$);
  - a Prop D toy (float LP);
  - the Theorem B kernel (float, independent implementation).

---------------------------------------------------------------------------------------------------------------------

## 6. Reproduction

Auditor scripts. From targets/sidon-ave/code/auditor1/ (dependencies: numpy, scipy with HiGHS, sympy, mpmath):

```
python3 a1_exact_block.py      > a1_exact_block.out
python3 a2_psi2.py             > a2_psi2.out
python3 a3_arith.py 100000 2000000 > a3_arith.out
python3 a4_lp_certified.py     > a4_lp_certified.out
python3 -u a5_misc.py          > a5_misc.out
```

Constructor scripts. Re-run from code/constructor/ this session, with outputs written to /tmp/a1rerun/, and diffed
against the committed `.out` files:
- verify_block_system.out, verify_upper_kernel.out and lp_exact_reverse.out are identical, modulo timings;
- sidon_vs_reverse_toys.out is byte-identical.

---------------------------------------------------------------------------------------------------------------------

## 7. Not checked / limits

- **Novelty (Sec. 6).** I did not redo the literature search. I checked the quoted passages against the stored texts
  (all accurate up to M7) and found no reverse-domination statement in the sources read for this audit.
- **Cited results used as black boxes:** Pisier's F1-F3, BL's thm:RS, Elton's theorem, and Talagrand's convex
  concentration inequality. Only their hypotheses were checked against the published statements. BL's thm:CE proof
  was checked line by line (Sec. 4.3).
- **Toy values.** The LP and Riesz-kernel values in CONSTRUCTOR Sec. 7.6 are floating point. a4 now certifies the LP
  values, and a5 reproduces the kernel values independently. The toys are too small to say anything about growth, as
  CONSTRUCTOR itself notes.
