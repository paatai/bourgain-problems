# sidon-ave: CONSTRUCTOR report (first pass, 2026-12-05)

Target: J. Bourgain, M. Lewko, "Sidonicity and variants of Kaczmarz's problem", Ann. Inst. Fourier 67 (2017),
arXiv:1504.05290 (below "BL"). The target is Problem 10.3 (`pro:Ave`) and the "Note added".

Inputs read:
- PROTOCOL.md, prompts/ROLES.md;
- targets/sidon-ave/NOTE.md (locked);
- the TeX of BL, /agent/work/arxiv/txt/1504.05290v3.txt;
- targets/sidon-union/STATUS.md (Sec. 6.1 proposal, Sec. 10 searches);
- /agent/work/sidon_union/check_ave_example.py.

Not read on this pass: KILLER.md, code/killer/.

Code: targets/sidon-ave/code/constructor/ (four scripts, each with its `.out`; see Sec. 7).

Tags:
- PROVED: a complete proof is written below. Every PROVED item is pending the audit and blind reconstruction required
  by PROTOCOL.
- CONDITIONAL, NUMERICAL, FAILED, CONJECTURE: as in PROTOCOL.

Notation used throughout:
- $\theta := 2\sqrt{\ln 2} = \sqrt{2\ln 4} = 1.665109$.
- $\psi_2$ norms use the Luxemburg normalization $\mathbb E e^{|f|^2/t^2}\le 2$ (BL: "the Orlicz norm associated to
  $\psi_2(x)=e^{|x|^2}-1$").

---------------------------------------------------------------------------------------------------------------------

## 0. Results at a glance

| ID | Statement (short form; exact statements in the sections) | Tag |
|---|---|---|
| Thm A (Sec. 2) | For $L\ge1$ and $m\ge 2^L$: an explicit real OS $\Phi_{L,m}$ of $n=mL$ functions on the uniform cube $\{-1,1\}^{mL}$ with $\Vert\varphi\Vert_\infty\le\sqrt2$. It is $\psi_2$ with constant $4/\sqrt3=2.3094$ (real coefficients) and $\sqrt{128/15}=2.9212$ (complex coefficients). In $X=\ell_\infty^m$ there are $x_j$ with $\Vert x_j\Vert\le1$ and $\mathbb E\Vert\sum r_jx_j\Vert\ \ge\ 0.1677\sqrt L\int\Vert\sum\varphi_jx_j\Vert$. | PROVED |
| Cor A' (Sec. 2) | For every $n\ge2$, $K_n(2.93,\sqrt2)\ \ge\ \max(1,\,0.0838\sqrt{\log_2 n})\ \ge\ 0.1007\sqrt{\ln n}$. | PROVED |
| Lemma P (Sec. 1.3) | A real symmetric $Y$ with $\Vert Y\Vert_{\psi_2}\le s$ has $\mathbb Ee^{\lambda Y}\le e^{\lambda^2s^2/2}$. | PROVED |
| Prop A (Sec. 3.1) | Independent copies with random block signs stay in the class: bound $M$ unchanged, $\psi_2$ constant times $\sqrt{8/3}$, $\sqrt{64/15}$ or $4/\sqrt3$. They satisfy $K(\Phi^{(m)})\ge(1-(1-2^{-L})^m)\,\kappa_{\mathbb R}(\Phi)$. | PROVED |
| Cor A1 (Sec. 3.2) | A uniform reverse inequality would make every bounded $\psi_2$ OS Sidon. This contradicts BL thm:CE, so the literal Problem 10.3 has a negative answer. | PROVED |
| Prop D (Sec. 3.3) | The literal reverse inequality fails even for bounded orthonormal $\psi_2$ systems that are Sidon with constant 1: $K\ge 0.0838\sqrt L$. | PROVED |
| Lemma ST (Sec. 3.4) | A single stopped walk has $K\le 1/p_L^2\le 2$; this includes the Maurey-Pisier example of Pisier JFAA Remark 2. $m$ stopped walks have $K\le p_L^{-2m}$. So the independent copies are essential, and $K$ is not stable under independent sums. | PROVED |
| Lemma R (Sec. 1.2) | Lévy/Hahn-Banach reduction: $K(\Phi)$ is attained in $\ell_\infty^{2^n}$ and certified by a kernel. | PROVED (standard) |
| Prop S (Sec. 4.1) | $X$ a Hilbert space or $L^p$ with $1\le p\le2$, scalars included: $K\le\sqrt2\,C^2$. (This is the NOTE's scalar "check".) | PROVED |
| Prop E (Sec. 4.2) | $X=\ell_\infty^m$: $K\le 2C^2\sqrt{\ln 2m}$ (real) and $4C^2\sqrt{\ln 2m}$ (complex). The order $\sqrt{\log m}$ is sharp by Thm A. | PROVED |
| Cor U (Sec. 4.2) | $K_n(C,M)\le\min\big(M\sqrt n,\ 2C^2\sqrt{(n+1)\ln2}\big)$ for real systems (complex systems: $4C^2$). | PROVED |
| Thm B (Sec. 4.3) | $K(\Phi_{L,m})\le16\sqrt L$ for all $L,m$. Hence $K(\Phi_{L,2^L})\asymp\sqrt L\asymp\sqrt{\log n}$. | PROVED |
| Lemma C (Sec. 4.4) | A real martingale difference sequence (MDS) with $\vert d_j\vert\le M$ and $\mathbb E[d_j^2\vert\mathcal F_{j-1}]\ge\sigma^2$ has $K\le M/\sigma^2$. | PROVED |
| Prop Ch (Sec. 4.5) | Without $\psi_2$, $K$ can be polynomial: a bounded orthonormal chaos of $N$ functions has $K\ge N^{1/4}/\sqrt2$. | PROVED |
| Lemma F (Sec. 4.6) | Flat-pattern lemma: for flat coefficients, all but exponentially few sign patterns are Sidon-good. | PROVED (cites BL thm:RS and Talagrand's convex concentration) |
| Conj K (Sec. 4.7) | $K_n(C,M)\asymp_{C,M}\sqrt{\log n}$. | CONJECTURE |
| Prop V (Sec. 5) | Precise $\ell_1$-level converses V1, V2 over classes $\mathcal C\subset\mathcal D$ and RS, with their implications: Pisier $\otimes^2$, "$\psi_2\otimes$RS is Sidon", "RS $\Rightarrow\otimes^3$", "RS $\Rightarrow\otimes^2$". | PROVED (implications only; V1 and V2 OPEN) |
| Route W (Sec. 5.4) | Getting "RS $\Rightarrow\otimes^3$" from the $\psi_2$-class converse through tensor powers. | FAILED |
| Numerics (Sec. 7) | Exact rational checks, the ratio, $\psi_2$ norms, feasibility of the controlled Riesz product, and exact LP reverse constants of toy systems. | NUMERICAL |

Answers to the four tasks.

1. **C1 is PROVED, both quantitatively (Thm A, Cor A') and qualitatively (Prop A, Cor A1).** The literal
   Problem 10.3 has a negative answer. The worst reverse constant grows at least like $0.1\sqrt{\ln n}$ inside the
   class of orthonormal systems bounded by $\sqrt2$ that are $\psi_2$ with constant $2.93$.
2. **C2 is partial.**
   - Proved bounds: $0.1\sqrt{\ln n}\le K_n(2.93,\sqrt2)$, and in general $K_n(C,M)\le\min(M\sqrt n,2C^2\sqrt{(n+1)\ln 2})$.
   - The order is $\sqrt{\log}$ in every sub-case we could settle: $\ell_\infty^m$ ($\Theta(\sqrt{\log m})$), the extremal
     family ($\Theta(\sqrt{\log n})$), and stopped-walk systems ($\le p_L^{-2m}$). Hilbert and $L^p$ targets give $\Theta(1)$.
   - The general sharp order is not determined: CONJECTURE $\sqrt{\log n}$, with the obstruction explained in Sec. 4.7.
3. **C3: the formulations are made precise and the implications proved (Sec. 5).**
   - The Note's "RS $\Rightarrow\otimes^3$" follows from the $\ell_1$-level converse V2 over the class $\mathcal D$ of
     bounded systems that are biorthogonal to a Gaussian-dominated system ($\mathcal D$ contains all bounded $\psi_2$ OS).
     "RS $\Rightarrow\otimes^2$" follows from V2 over the RS class. Over the $\psi_2$ class $\mathcal C$ alone, V2 gives
     Pisier's $\otimes^2$ theorem and the new statement "$\psi_2\otimes$RS is Sidon".
   - The construction refutes the literal (operator-level) versions over all of these classes. It does not test
     V1 or V2, which remain open (Sec. 5.5).
   - Since the literal premise is false, the Note's deduction "from an affirmative answer to Problem 10.3" is vacuous as stated.
4. **Novelty: no source states or refutes reverse domination for bounded orthonormal $\psi_2$ systems (Sec. 6).**
   - Checked: Pisier's papers 2016-2019, his survey and talks; Talagrand 2021, Sec. 19.4; Astashkin 2017;
     Bednorz-Latała 2014; all citers of BL.
   - Closest statement: Astashkin 2017, the remark after his Theorem 6. It is unproved there, concerns general Sidon
     systems and has no normalization. Prop D realizes it inside bounded orthonormal $\psi_2$ Sidon systems.

---------------------------------------------------------------------------------------------------------------------

## 1. Setting, reduction, tools

### 1.1 Definitions

Let $(\Omega,\mu)$ be a probability space and $\Phi=(\varphi_1,\dots,\varphi_n)\subset L^\infty(\mu)$, complex valued.

- **OS:** $\int\varphi_i\overline{\varphi_j}\,d\mu=\delta_{ij}$.
- **Bounded by $M$:** $\Vert\varphi_j\Vert_\infty\le M$ for all $j$.
- **$\psi_2(C)$:** $\Vert\sum_ja_j\varphi_j\Vert_{\psi_2}\le C|a|_2$ for all $a\in\mathbb C^n$, where
  $\Vert f\Vert_{\psi_2}:=\inf\{t>0:\int e^{|f|^2/t^2}d\mu\le2\}$.
  For real systems we also report the real-coefficient constant (sup over $a\in\mathbb R^n$).
  Pisier uses $\le e$ instead of $\le 2$; that only lowers constants.
- **Class $\mathcal C(M,C)$:** finite OS bounded by $M$ satisfying $\psi_2(C)$.
- **Rademacher system:** $D=\{-1,1\}^n$ with uniform measure, $r_j(\varepsilon)=\varepsilon_j$; we write $\mathbb E$ or
  $\mathbb E_\varepsilon$.
- **Sidon constant:** $\kappa(\Phi):=\sup_{a\ne0}\sum|a_j|/\Vert\sum a_j\varphi_j\Vert_\infty$. The real constant
  $\kappa_{\mathbb R}$ takes the sup over real $a$. For real $\Phi$, $\kappa_{\mathbb R}\le\kappa\le2\kappa_{\mathbb R}$
  (split $a$ into real and imaginary parts).
- **RS (Rademacher-Sidon):** $\mathbb E\Vert\sum\lambda_jr_j\varphi_j\Vert_\infty\ge\gamma\sum|\lambda_j|$ for all $\lambda$.

BL thm:RadMajor, eq:radMaj (orthonormality not needed): if $\Phi$ is $\psi_2(C)$ and bounded by $M$, then for every
normed space $X$ and $x_j\in X$,
$$\int\Big\Vert\sum\varphi_jx_j\Big\Vert\,d\mu\ \lesssim\ CM\ \mathbb E\Big\Vert\sum r_jx_j\Big\Vert .$$

**Reverse constant.**
$$K(\Phi):=\sup\Big\{\ \mathbb E\Big\Vert\sum_j r_jx_j\Big\Vert_X\Big/\int\Big\Vert\sum_j\varphi_jx_j\Big\Vert_X d\mu\ :\ X\text{ normed},\ x\in X^n\setminus\{0\}\Big\}.$$
The denominator is positive. If $\sum\varphi_jx_j=0$ a.e., then $x_k=\int(\sum_j\varphi_jx_j)\overline{\varphi_k}\,d\mu=0$
for every $k$ (Bochner integral, orthonormality).

Two trivial bounds:
- $K(\Phi)\ge1$: take $X=\mathbb C$ and $x=e_1$; then $\mathbb E|r_1|=1\ge\int|\varphi_1|$.
- $K(\Phi)\le M\sqrt n$: use Lemma R0 below with the kernel $k=\sum_j\varepsilon_j\overline{\varphi_j}$, for which
  $\mathbb E_\varepsilon|k|\le(\sum_j|\varphi_j|^2)^{1/2}\le M\sqrt n$.

Define $K_n(C,M):=\sup\{K(\Phi):\Phi\in\mathcal C(M,C),\ |\Phi|=n\}$.

**Literal Problem 10.3.** Is $\sup_nK_n(C,M)<\infty$ for all $C,M$? Equivalently: is there a $K(C,M)$ with
$\mathbb E\Vert\sum r_jx_j\Vert\le K(C,M)\int\Vert\sum\varphi_jx_j\Vert$ for all such systems, spaces and vectors?

Since $K(\Phi)\le M\sqrt n<\infty$ for each fixed system, the uniform reading is the only meaningful one. By Lemma R
it says exactly that the Rademacher sequence is uniformly dominated, in Pisier's sense, by every bounded
orthonormal $\psi_2$ system.

### 1.2 Kernels and the extremal space

**Lemma R0 (kernel bound). PROVED.** Let $k:D\times\Omega\to\mathbb C$ be bounded and measurable with
$\int k(\varepsilon,\omega)\varphi_j(\omega)\,d\mu(\omega)=\varepsilon_j$ for all $\varepsilon,j$. Then
$K(\Phi)\le\operatorname{ess\,sup}_\omega\mathbb E_\varepsilon|k(\varepsilon,\omega)|$.

*Proof.* For every $\varepsilon$, the Bochner integral gives
$\sum_j\varepsilon_jx_j=\int k(\varepsilon,\omega)\sum_j\varphi_j(\omega)x_j\,d\mu(\omega)$. Take norms, average over
$\varepsilon$ and use Fubini:
$\mathbb E_\varepsilon\Vert\sum\varepsilon_jx_j\Vert\le\int\mathbb E_\varepsilon|k(\varepsilon,\omega)|\,\Vert\sum\varphi_j(\omega)x_j\Vert\,d\mu$. $\square$

**Lemma R (extremal space; Lévy's extension criterion). PROVED (standard).** For $K\ge0$ the following are
equivalent:
- (i) $\mathbb E\Vert\sum r_jx_j\Vert\le K\int\Vert\sum\varphi_jx_j\Vert$ for all normed $X$ and all $x$;
- (ii) the same for $X=\ell_\infty(D)=\ell_\infty^{2^n}$ (real $\ell_\infty$ if $\Phi$ is real);
- (iii) there is a kernel as in R0 with $\operatorname{ess\,sup}_\omega\mathbb E_\varepsilon|k|\le K$, equivalently an
  operator $U:L^1(\mu)\to L^1(D)$ with $\Vert U\Vert\le K$ and $U\varphi_j=r_j$.

*Proof.* (iii)$\Rightarrow$(i) is R0, and (i)$\Rightarrow$(ii) is trivial. For (ii)$\Rightarrow$(iii):
1. Let $Y=L^1(\mu;\ell_\infty(D))$. Since $\ell_\infty(D)$ is finite dimensional, $Y^*=L^\infty(\mu;\ell_1(D))$ with the
   pairing $\langle k,F\rangle=\int\mathbb E_\varepsilon k(\varepsilon,\omega)F(\omega)(\varepsilon)\,d\mu$.
2. On $Z=\{\sum_j\varphi_jx_j\}\subset Y$ (well defined by linear independence), define
   $\Lambda(\sum\varphi_jx_j):=\mathbb E_\varepsilon\sum_j\varepsilon_jx_j(\varepsilon)$.
3. By (ii), $|\Lambda(F)|\le\mathbb E_\varepsilon\Vert\sum_j\varepsilon_jx_j\Vert_\infty\le K\Vert F\Vert_Y$.
4. Hahn-Banach extends $\Lambda$ to $Y$ with norm $\le K$. The extension is represented by $k$ with
   $\operatorname{ess\,sup}_\omega\mathbb E_\varepsilon|k(\varepsilon,\omega)|\le K$.
5. Testing on $F=\varphi_j\mathbf 1_{\{\varepsilon_0\}}$ gives $\int k(\varepsilon_0,\cdot)\varphi_j\,d\mu=\varepsilon_{0,j}$. $\square$

The same criterion appears as Pisier JFAA (10)-(11) ("it is easy to see that we may restrict consideration to the
single space $B=\ell_\infty$") and as Talagrand 2021, Lemma 19.4.7 (M. Lévy). For real $\Phi$ the real kernel also
serves complex $X$, so $K(\Phi)$ is the same over real and complex spaces.

### 1.3 Tools

**(T1) Azuma-Hoeffding with predictable intervals.**
- *Statement.* Let $N_k$ be a martingale with $N_0=0$ whose increments lie in $[A_j,A_j+\ell_j]$, with $A_j$
  $\mathcal F_{j-1}$-measurable and $\ell_j$ constants. Then
  $P(\max_{k\le N}|N_k|\ge t)\le2\exp(-2t^2/\sum_{j\le N}\ell_j^2)$.
- *Proof.* The conditional Hoeffding lemma gives $\mathbb E[e^{\lambda d_j}|\mathcal F_{j-1}]\le e^{\lambda^2\ell_j^2/8}$.
  Apply Doob's maximal inequality to the submartingale $e^{\lambda N_k}$ and optimize in $\lambda$; then do the same
  for $-N$.
- *Special case.* For $\pm1$ steps ($\ell_j=2$) the bound is $2e^{-t^2/(2N)}$.

**(T2) Gaussian trick.**
- *Real case.* If $\mathbb Ee^{\lambda X}\le e^{\sigma^2\lambda^2/2}$ for all real $\lambda$, then
  $\mathbb Ee^{sX^2}=\mathbb E_g\mathbb E e^{\sqrt{2s}gX}\le(1-2s\sigma^2)^{-1/2}$, so $\Vert X\Vert_{\psi_2}\le\sqrt{8/3}\,\sigma$.
- *Complex case.* Let $U,V$ be real with proxies $\sigma_U^2+\sigma_V^2=\sigma^2$. By Cauchy-Schwarz,
  $\mathbb Ee^{s(U^2+V^2)}\le(1-4s\sigma_U^2)^{-1/4}(1-4s\sigma_V^2)^{-1/4}\le(1-4s\sigma^2)^{-1/4}$. The last step holds
  because the logarithm of the left side is convex in $\sigma_U^2\in[0,\sigma^2]$, so its maximum is at an endpoint.
  Hence $\Vert U+iV\Vert_{\psi_2}\le\sqrt{64/15}\,\sigma$.
- *Both parts with full proxy.* If $U$ and $V$ each have proxy $\sigma^2$, then
  $\mathbb Ee^{s(U^2+V^2)}\le(1-4s\sigma^2)^{-1/2}$ and $\Vert U+iV\Vert_{\psi_2}\le(4/\sqrt3)\sigma$.

**(T3) Lemma P. PROVED.** Let $Y$ be real and symmetric with $\mathbb Ee^{Y^2/s^2}\le2$. Then
$\mathbb Ee^{\lambda Y}\le e^{\lambda^2s^2/2}$ for every real $\lambda$.

*Proof.*
1. Since $(Y^2/s^2)^k/k!\le e^{Y^2/s^2}-1$, we get $\mathbb EY^{2k}\le k!\,s^{2k}$.
2. By symmetry, $\mathbb Ee^{\lambda Y}=\mathbb E\cosh(\lambda Y)\le1+\sum_{k\ge1}(\lambda^2s^2)^k\frac{k!}{(2k)!}$.
3. Compare termwise with $e^{\lambda^2s^2/2}=\sum_k(\lambda^2s^2/2)^k/k!$: this needs $\frac{k!}{(2k)!}\le\frac{2^{-k}}{k!}$,
   i.e. $\binom{2k}{k}\ge2^k$.
4. This holds because $\binom{2k}{k}=\prod_{i=1}^k\frac{k+i}{i}$ and each factor is $\ge2$. $\square$

The same moment argument is Pisier, survey arXiv:1607.01053, Lemma 3.2, with other normalizations and constants.
The exact check $\binom{2k}k\ge2^k$ for $k\le2000$ is in verify_block_system.py.

**(T4) Hölder minoration.** For any $f$, $\mathbb E|f|\ge(\mathbb E|f|^2)^{3/2}/(\mathbb E|f|^4)^{1/2}$. If
$\mathbb Ee^{|f|^2/t^2}\le2$, then $\mathbb E|f|^4\le2t^4$, because $e^y\ge1+y^2/2$. Hence for $\Phi$ orthonormal and
$\psi_2(C)$:
$$\int\Big|\sum a_j\varphi_j\Big|\,d\mu\ \ge\ |a|_2/(\sqrt2\,C^2).$$

**(T5) Contraction principle.**
- For real $\lambda_j\in[-1,1]$: $\mathbb E\Vert\sum\lambda_jr_jz_j\Vert\le\mathbb E\Vert\sum r_jz_j\Vert$.
- For any (deterministic) subset $A$: $\mathbb E\Vert\sum_{j\in A}r_jz_j\Vert\le\mathbb E\Vert\sum_jr_jz_j\Vert$, by
  conditional expectation.

---------------------------------------------------------------------------------------------------------------------

## 2. C1, quantitative: Theorem A (explicit system and constants)

### 2.1 Construction

Fix integers $L\ge1$, $m\ge1$, and let $T:=\theta\sqrt L$.

- *Probability space:* $\Omega=\{-1,1\}^{[m]\times[L]}$ with the uniform probability $P$ and coordinates $\omega_{R,k}$
  ($R$ is the block, $k$ the time).
- *Stopped walk in block $R$:* $S^R_0:=0$ and, for $k=1,\dots,L$,
$$v_{R,k}:=\mathbf 1[|S^R_{k-1}|\le T],\qquad f_{R,k}:=\omega_{R,k}v_{R,k},\qquad S^R_k:=S^R_{k-1}+f_{R,k}.$$
  The walk moves by $\pm1$ while $|S^R|\le T$ and freezes at the first time it exceeds $T$.
- *Normalization:* $p_k^2:=P(v_{R,k}=1)$ does not depend on $R$. Put $\varphi_{R,k}:=f_{R,k}/p_k$ and
  $\Phi_{L,m}:=(\varphi_{R,k})_{R\le m,k\le L}$, a system of $n=mL$ real functions.

A single block is the stopped walk of Pisier JFAA 2019, Remark 2. Pisier credits it to B. Maurey as a neater form
of the example in his Theorem 1; here the threshold is explicit. If a nonatomic space is preferred, identify the cube
with dyadic intervals of $[0,1]$.

### 2.2 Lemmas

**Lemma A1.**
- (a) $v_{R,k}=1$ iff $|S^R_j|\le T$ for all $j\le k-1$.
- (b) $1-p_k^2\le2e^{-T^2/(2(k-1))}\le\tfrac12$, so $p_k^2\ge\tfrac12$ (and $p_1=1$).
- (c) $|S^R_k|\le\lfloor T\rfloor+1$ for all $k$ and all $\omega$.

*Proof.*
- (a) Suppose $|S_j|>T$ for some $j\le k-1$ and let $j_0$ be the first such $j$. Then $v_{j_0+1}=0$, so $S$ stays
  equal to $S_{j_0}$ from then on, and $|S_{k-1}|>T$. The converse is immediate.
- (b) Let $W_j=\sum_{i\le j}\omega_{R,i}$ be the unstopped walk. By (a), $S_i=W_i$ up to the first exit, so
  $\{v_k=0\}\subset\{\max_{j\le k-1}|W_j|>T\}$. By (T1) this has probability
  $\le2e^{-T^2/(2(k-1))}\le2e^{-\theta^2/2}=2e^{-\ln4}=\tfrac12$.
- (c) $S$ is integer valued with $\pm1$ steps. At the first exit time $j$ we have $|S_{j-1}|\le\lfloor T\rfloor$, so
  $|S_j|\le\lfloor T\rfloor+1$, and after that $S$ is frozen. $\square$

**Lemma A2 (OS, bounded).** $\Phi_{L,m}$ is a real orthonormal system with $\Vert\varphi_{R,k}\Vert_\infty=1/p_k\le\sqrt2$.

*Proof.*
- *Same block.* Let $\mathcal F^R_k=\sigma(\omega_{R,1},\dots,\omega_{R,k})$. Then $v_{R,k}$ is $\mathcal F^R_{k-1}$-measurable
  and $\omega_{R,k}$ is independent of $\mathcal F^R_{k-1}$ and centered, so $(f_{R,k})_k$ is an MDS. Hence
  $\mathbb Ef_{R,k}f_{R,k'}=0$ for $k\ne k'$, and $\mathbb Ef_{R,k}^2=\mathbb Ev_{R,k}=p_k^2$.
- *Different blocks.* For $R\ne R'$ the functions are independent and centered, so they are orthogonal.
- *Bound.* $|f|\le1$, hence $|\varphi_{R,k}|\le1/p_k\le\sqrt2$. $\square$

(Exact check: the Gram matrix of $(f_{R,k})$ is enumerated in rational arithmetic for $L\le14$, see Sec. 7.1.)

**Lemma A3 (subgaussian MGF and $\psi_2$ constants).** For real $a=(a_{R,k})$ and real $\lambda$,
$\mathbb E\exp(\lambda\sum a_{R,k}\varphi_{R,k})\le e^{\lambda^2|a|_2^2}$. Consequently:

| coefficients | $\Vert\sum a_{R,k}\varphi_{R,k}\Vert_{\psi_2}/\vert a\vert_2$ | in Pisier's normalization ($\le e$) |
|---|---|---|
| real | $\le4/\sqrt3=2.3094$ | $2.1509$ |
| complex | $\le\sqrt{128/15}=2.9212$ | $2.8547$ |

*Proof.*
1. Order the pairs $(R,k)$ lexicographically as $\iota_1<\dots<\iota_n$ and let
   $\mathcal H_t=\sigma(\omega_{\iota_1},\dots,\omega_{\iota_t})$.
2. The term $d_t=a_{\iota_t}\omega_{\iota_t}v_{\iota_t}/p_k$ has $v_{\iota_t}$ $\mathcal H_{t-1}$-measurable (it depends
   only on earlier coordinates of the same block) and $\omega_{\iota_t}$ uniform and independent of $\mathcal H_{t-1}$.
3. So $\mathbb E[e^{\lambda d_t}|\mathcal H_{t-1}]=\cosh(\lambda av/p_k)\le e^{\lambda^2a^2v/(2p_k^2)}\le e^{\lambda^2a^2}$,
   using $v^2=v\le1$ and $p_k^2\ge1/2$.
4. The tower property gives the MGF bound. Then apply (T2) with $\sigma^2=2|a|^2$: the real case gives $4/\sqrt3$;
   for complex coefficients $a=b+ic$, apply (T2) to $\sum b\varphi$ and $\sum c\varphi$, which gives
   $\sqrt{64/15}\cdot\sqrt2=\sqrt{128/15}$. $\square$

(Equivalently, the system is subgaussian in Pisier's sense with constant $\sqrt2$. NUMERICAL: actual $\psi_2$ ratios
are $1.23$-$1.55$; see Sec. 7.3.)

**Lemma A4 (the $\varphi$ side).** Let $X=\ell_\infty^m$ with unit vectors $e_R$ and set $x_{R,k}:=p_ke_R$, so
$\Vert x_{R,k}\Vert=p_k\le1$. Then $\sum_{R,k}\varphi_{R,k}x_{R,k}=(S^R_L)_{R\le m}$, and
$\Vert\sum\varphi x\Vert_\infty=\max_R|S^R_L|\le\lfloor\theta\sqrt L\rfloor+1$ pointwise.

*Proof.* $p_k\varphi_{R,k}=f_{R,k}$ and $\sum_kf_{R,k}=S^R_L$; then apply A1(c). $\square$

**Lemma A5 (the Rademacher side).** With the same $x$,
$$\mathbb E\Big\Vert\sum r_{R,k}x_{R,k}\Big\Vert_\infty=\mathbb E\max_R\Big|\sum_kp_kr_{R,k}\Big|\ \ge\ \big(1-(1-2^{-L})^m\big)\sum_kp_k\ \ge\ \big(1-(1-2^{-L})^m\big)\,L/\sqrt2 .$$

*Proof.* On the event $E_R=\{r_{R,\cdot}\equiv+1\}$, coordinate $R$ equals $\sum_kp_k$. The events $E_R$ are independent,
each of probability $2^{-L}$. Finally $p_k\ge1/\sqrt2$. $\square$

### 2.3 Theorem A and Corollary A'

**Theorem A. PROVED.** Let $L\ge1$ and $m\ge2^L$.
- $\Phi_{L,m}$ is a real OS of $n=mL$ functions on the uniform cube $\{-1,1\}^{mL}$.
- It is bounded by $\sqrt2$, and $\psi_2$ with constants $4/\sqrt3$ (real coefficients) and $\sqrt{128/15}$ (complex).
- For $X=\ell_\infty^m$ and $x_{R,k}=p_ke_R$:
$$\frac{\mathbb E\Vert\sum r_{R,k}x_{R,k}\Vert}{\int\Vert\sum\varphi_{R,k}x_{R,k}\Vert dP}\ \ge\ \frac{(1-e^{-1})L/\sqrt2}{\lfloor\theta\sqrt L\rfloor+1}\ \ge\ c_A\sqrt L,\qquad c_A:=\frac{1-e^{-1}}{\sqrt2(\theta+1)}=0.167714.$$
- Asymptotically the middle expression is $\ge(0.268437-o(1))\sqrt L$.

*Proof.* Combine A2-A5. Use $(1-2^{-L})^{2^L}\le e^{-1}$, and $\lfloor\theta\sqrt L\rfloor+1\le(\theta+1)\sqrt L$ for
$L\ge1$. $\square$

**Corollary A'. PROVED.** For every $n\ge2$ there is a real OS of $n$ functions, bounded by $\sqrt2$ and
$\psi_2(2.9212)$, with
$$K(\Phi)\ \ge\ \max\big(1,\ 0.0838\sqrt{\log_2n}\big)\ \ge\ 0.1007\sqrt{\ln n},$$
witnessed in $\ell_\infty^m$ with $m\le n$.

*Proof.*
1. *Case $n\ge16$.* Let $L=\lfloor\frac12\log_2n\rfloor\ge2$ and $m=\lfloor n/L\rfloor$.
2. *Enough blocks.* $m\ge n/L-1\ge 2n/\log_2n-1\ge\sqrt n\ge2^L$. The middle inequality holds at $n=16$ ($7\ge4$) and
   the gap increases with $n$.
3. *Padding.* Add $n-mL$ independent Rademacher functions on an extra cube factor, with $x=0$ for them. They keep
   orthonormality, the bound $\sqrt2$ and the MGF bound of A3 (their MGF is $\le e^{\lambda^2a^2/2}$), so the
   $\psi_2$ constants are unchanged.
4. *Ratio.* Theorem A gives $\ge c_A\sqrt L\ge c_A\sqrt{\frac14\log_2n}$, since $\frac12\log_2n-1\ge\frac14\log_2n$ for
   $\log_2n\ge4$.
5. *Case $n<16$.* Then $0.0838\sqrt{\log_2n}<1\le K$, using e.g. $n$ Rademacher functions, which belong to the class.
6. *Conversion.* $\sqrt{\log_2n}=1.2011\sqrt{\ln n}$. $\square$

### 2.4 Remarks on Theorem A

- *What is used.*
  - From the walk: the deterministic cap A1(c), the bound $p_k^2\ge1/2$, and the MDS structure.
  - From the copies: the probability that some block shows the all-plus pattern.
- *Credit.* The single-block system is Maurey's stopped walk from Pisier JFAA 2019, Remark 2, a fixed-threshold
  variant of the system in his Thm 1. The amplification by $2^L$ independent copies and the test vectors in $\ell_\infty^m$ are the mechanism proposed in
  sidon-union STATUS Sec. 6.1, here written out with constants.
- *NUMERICAL.* The true ratio is $0.47$-$0.55\sqrt L$ for $L=6,\dots,20$ (Sec. 7.2).
- *Copies are necessary.* A single block has $K(\Phi_{L,1})\le2$ (Lemma ST). The stopped walk alone does not refute
  reverse domination.

---------------------------------------------------------------------------------------------------------------------

## 3. C1, qualitative: copies with block signs, Sidon systems, single stopping times

### 3.1 Proposition A (copies stay in the class and force $K\gtrsim\kappa_{\mathbb R}$). PROVED.

Let $\Phi=(\varphi_1,\dots,\varphi_L)$ be a real OS on $(\Omega_0,\mu_0)$, bounded by $M$, with
$\Vert\sum a_k\varphi_k\Vert_{\psi_2}\le C|a|_2$ for real $a$. For $m\ge1$:
- let $\Omega^{(m)}=\Omega_0^m\times\{-1,1\}^m$ with measure $\mu_0^{\otimes m}\otimes$uniform;
- set $\varphi_{R,k}(\omega,\rho):=\rho_R\varphi_k(\omega_R)$ for $R\le m$, $k\le L$.

Then:
- **(a)** $\Phi^{(m)}$ is a real OS of $mL$ functions, bounded by $M$.
- **(b)** $\Vert\sum a_{R,k}\varphi_{R,k}\Vert_{\psi_2}\le C_0C|a|_2$, with $C_0=\sqrt{8/3}=1.6330$ for real $a$ and
  $C_0=\sqrt{64/15}=2.0656$ for complex $a$.
  If $\Phi$ is complex valued and $\psi_2(C)$ for complex coefficients, the same construction (real signs $\rho_R$)
  gives $C_0=4/\sqrt3=2.3094$.
- **(c)** For every real $a\in\mathbb R^L$,
  $K(\Phi^{(m)})\ge(1-(1-2^{-L})^m)\,\sum|a_k|/\Vert\sum a_k\varphi_k\Vert_\infty$. Hence
  $K(\Phi^{(m)})\ge(1-(1-2^{-L})^m)\kappa_{\mathbb R}(\Phi)$. For complex systems,
  $K(\Phi^{(m)})\ge(1-(1-2^{-L})^m)\frac2\pi\kappa(\Phi)$.

*Proof of (a).* $\int\varphi_{R,k}\varphi_{R',k'}=\mathbb E[\rho_R\rho_{R'}]\,\mathbb E[\varphi_k(\omega_R)\varphi_{k'}(\omega_{R'})]$.
This is $0$ for $R\ne R'$ and $\delta_{kk'}$ for $R=R'$. The signs $\rho_R$ are what make different copies orthogonal:
the $\varphi_k$ need not have mean zero, and BL's thm:CE system need not either.

*Proof of (b).*
1. For real $a$, $X=\sum_R\rho_RY_R$ with $Y_R=\sum_ka_{R,k}\varphi_k(\omega_R)$. The summands are independent, and
   $\rho_RY_R$ is symmetric with $\Vert\rho_RY_R\Vert_{\psi_2}=\Vert Y_R\Vert_{\psi_2}\le C|a_R|$.
2. Lemma P gives $\mathbb Ee^{\lambda\rho_RY_R}\le e^{\lambda^2C^2|a_R|^2/2}$. Multiplying over $R$,
   $\mathbb Ee^{\lambda X}\le e^{\lambda^2C^2|a|^2/2}$.
3. (T2) gives $\sqrt{8/3}$ for real $a$, and $\sqrt{64/15}$ for complex $a$ (real and imaginary parts of $a$
   separately).
4. For a complex system, $\operatorname{Re}X$ and $\operatorname{Im}X$ each have proxy $C^2|a|^2$, because
   $\Vert\operatorname{Re}Y_R\Vert_{\psi_2}\le\Vert Y_R\Vert_{\psi_2}$. The last line of (T2) then gives $4/\sqrt3$.

*Proof of (c).*
1. Take $X=\ell_\infty^m$ and $x_{R,k}:=a_ke_R$.
2. *$\varphi$ side.* $\Vert\sum\varphi_{R,k}x_{R,k}\Vert=\max_R|F(\omega_R)|\le\Vert F\Vert_\infty$ a.s., where
   $F=\sum a_k\varphi_k$.
3. *Rademacher side.* It is $\mathbb E\max_R|\sum_ka_kr_{R,k}|\ge P(\exists R:\ r_{R,\cdot}=\operatorname{sgn}a)\sum|a_k|$.
4. *Complex case.* Use instead a sign vector $s^*$ with $|\sum a_ks^*_k|\ge\frac2\pi\sum|a_k|$. It exists by averaging
   $\sum_k|\operatorname{Re}(e^{i t}a_k)|$ over $t$. $\square$

### 3.2 Corollary A1 (negative answer from BL's own thm:CE). PROVED.

**Statement.** Suppose $K_\infty(C',M):=\sup_nK_n(C',M)<\infty$. Then:
- every real OS (finite or infinite) bounded by $M$ and $\psi_2(C'/2.066)$ is Sidon, with
  $\kappa_{\mathbb R}\le K_\infty(C',M)$ and $\kappa\le2K_\infty(C',M)$;
- every complex OS bounded by $M$ and $\psi_2(C'/2.31)$ satisfies $\kappa\le\frac\pi2K_\infty(C',M)$.

*Proof.* Apply Prop A, let $m\to\infty$, and pass to finite subsystems.

**Consequence.** BL thm:CE (verbatim, line 77 of the TeX): "For all large $n$, there exists a real-valued OS
$\{\phi_0,\ldots,\phi_n\}$ with $n+1$ elements satisfying $||\phi_j||_{L^\infty}\le7$ and satisfying the $\psi_2(C)$
condition with some universal constant $C$, and such that
$||\sum_{j=0}^n a_j\phi_j||_{L^\infty}\lesssim\frac1{\sqrt{\log n}}\sum_{j=0}^n|a_j|$ for some choice $\{a_j\}$."
The bad coefficients are real ($a_0=-1/\sqrt{\log n}$, $a_i=1/n$), so $\kappa_{\mathbb R}(\Phi_n)\gtrsim\sqrt{\log n}\to\infty$.
Hence $\sup_nK_n(2.066\,C_{BL},7)=\infty$, i.e. **the literal Problem 10.3 has a negative answer.**

**Checks that the argument stays in BL's class.**
- Orthonormality of the copies uses only the signs $\rho_R$.
- The $\psi_2$ bound uses only the real-coefficient $\psi_2$ property of $\Phi$ and Lemma P. The constant $C_0$ does
  not depend on $m$.
- The bound $M$ is unchanged.
- Neither Rademacher-Sidonicity nor BL thm:RS is used.

**Quantitative versions.**
- With thm:CE itself and $m=2^{n+1}$ copies, one gets $K\ge(1-e^{-1})c\sqrt{\log n}$ for $N=(n+1)2^{n+1}$ functions,
  i.e. only $\sqrt{\log\log N}$.
- With a bounded subgaussian OS of Sidon constant $\gtrsim\sqrt{\#}$ (Pisier JFAA Thm 1: $C_n\ge\delta_\varepsilon\sqrt n$),
  one gets $\gtrsim\sqrt{\log N}$ with non-explicit constants.
- Theorem A is that second route made explicit: its single block has
  $\kappa_{\mathbb R}(\Phi_{L,1})\ge\sum p_k/(\lfloor T\rfloor+1)\ge0.2653\sqrt L$.

**Remark (the direct route only reaches $\otimes^2$).** Under a uniform reverse inequality, the direct use of BL
thm:RS takes $X=L^\infty(\mu)$ and $x_j=a_j\varphi_j$. It gives
$\Vert\sum a_j\varphi_j\otimes\varphi_j\Vert_\infty\ge\int\Vert\sum_ja_j\varphi_j(\omega)\varphi_j\Vert_\infty d\mu(\omega)\ge(\tilde\gamma/K)\sum|a_j|$,
which is Pisier's $\otimes^2$-Sidon property and not Sidonicity. Reaching Sidon needs the copies of Prop A.

### 3.3 Proposition D (the literal reverse inequality fails inside Sidon systems). PROVED.

**Construction.** Let $\Phi=\Phi_{L,2^L}$ with $n=L2^L$, let $A_*:=(1-e^{-1})L/\sqrt2$, $B:=\lfloor\theta\sqrt L\rfloor+1$
and $\delta:=\min(1,B/A_*)$. Let $\xi\sim$Bernoulli($\delta$) and let $r'_1,\dots,r'_n$ be independent signs, all
independent of $\omega$. Set
$$\Psi_j:=\xi r'_j+(1-\xi)\varphi_j .$$

**Properties.**
- *Orthonormal:* $\mathbb E\Psi_i\Psi_j=\delta\,\mathbb Er'_ir'_j+(1-\delta)\mathbb E\varphi_i\varphi_j=\delta_{ij}$.
- *Bounded by $\sqrt2$.*
- *$\psi_2$:* $\mathbb Ee^{|f|^2/t^2}$ is a convex combination of the two pieces, so the $\psi_2$ constant is at most
  the maximum of those of the Rademacher system (at most $2.066$) and $\Phi$. That gives
  $\le2.9212$ (complex coefficients) and $\le2.3094$ (real).
- *Sidon:* $\kappa_{\mathbb R}(\Psi)=1$ and $\kappa(\Psi)\le\pi/2$. On $\{\xi=1,\ r'=\operatorname{sgn}a\}$, an event of
  positive probability, $\sum a_j\Psi_j=\sum|a_j|$.
- *Reverse constant:* $K(\Psi)\ge\max(1,\ 0.0838\sqrt L)$.

*Proof of the reverse bound.* Use the vectors of Theorem A and write
$A=\mathbb E\max_R|\sum_kp_kr_{R,k}|\ge A_*$ for the Rademacher side.
1. The $\Psi$ side equals $\delta A+(1-\delta)\mathbb E\max_R|S^R_L|\le\delta A+B$.
2. If $B\le A_*$, which holds for $L\ge16$, then $\delta=B/A_*$ and the ratio is
   $\ge A/(\delta A+B)=\frac AB\frac{A_*}{A+A_*}\ge\frac{A_*}{2B}\ge\frac{1-e^{-1}}{2\sqrt2(\theta+1)}\sqrt L=0.0838\sqrt L$.
3. For $L\le15$ the claim is trivial, since $0.0838\sqrt{15}<1$. $\square$

So "Sidon $\Rightarrow$ literal reverse domination" fails as well. Any meaningful converse must live at the
$\ell_1$ level (Sec. 5).

### 3.4 Lemma ST (single stopping time) and consequences. PROVED.

**Statement.** Let $\omega_1,\dots,\omega_L$ be i.i.d. signs with natural filtration $(\mathcal F_k)$, and let $\tau$ be a
stopping time with values in $\{0,\dots,L\}$ and $p_k^2:=P(\tau\ge k)>0$. Put $\varphi_k:=\omega_k\mathbf 1[\tau\ge k]/p_k$.
- $(\varphi_k)$ is a real OS (an MDS), bounded by $1/p_L$.
- For every normed $X$ and $x_k\in X$:
$$\mathbb E\Big\Vert\sum r_kx_k\Big\Vert\ \le\ p_L^{-2}\int\Big\Vert\sum\varphi_kx_k\Big\Vert dP .$$
- For $m$ independent such blocks with the same $\tau$-law, the constant is $p_L^{-2m}$.

*Proof.*
1. Put $z_k=x_k/p_k$, $M_L=\sum_k\omega_kz_k$ (which has the law of $\sum r_kz_k$) and
   $M_\tau=\sum_{k\le\tau}\omega_kz_k=\sum_k\varphi_kx_k$. Then
   $\mathbb E\Vert M_L\Vert\le\mathbb E\Vert M_\tau\Vert+\mathbb E\Vert\sum_{k>\tau}\omega_kz_k\Vert$.
2. For $t<L$ we have $\{\tau=t\}\in\mathcal F_t$, and $\sum_{k>t}\omega_kz_k$ depends only on $\omega_{t+1},\dots,\omega_L$.
   So the second term is $\sum_{t<L}P(\tau=t)\,\mathbb E\Vert\sum_{k>t}r_kz_k\Vert\le(1-p_L^2)\,\mathbb E\Vert\sum r_kz_k\Vert$,
   by (T5).
3. Hence $p_L^2\,\mathbb E\Vert\sum r_kz_k\Vert\le\mathbb E\Vert\sum\varphi_kx_k\Vert$.
4. Finally $\mathbb E\Vert\sum r_kx_k\Vert=\mathbb E\Vert\sum r_kp_kz_k\Vert\le\mathbb E\Vert\sum r_kz_k\Vert$ by contraction.
5. *$m$ blocks.* Condition on all $(\tau_R)_R$. The remainder is a Rademacher sum over the deterministic set
   $\{(R,k):k>t_R\}$, which is independent of $\{\tau=t\}$. It vanishes unless some $t_R<L$, so the factor becomes
   $1-p_L^{2m}$. $\square$

**Consequences.**
- *Single blocks.* For the block system, $\tau=\min\{j:|S_j|>T\}\wedge L$ and $v_k=\mathbf 1[\tau\ge k]$ (A1(a)). So
  $K(\Phi_{L,1})\le1/p_L^2\le2$, whereas $\kappa_{\mathbb R}(\Phi_{L,1})\ge0.2653\sqrt L$.
  - The Maurey-Pisier example (JFAA Remark 2: fixed threshold, $P(T_n\ge n)\ge(1+\varepsilon)^{-2}$) has
    $K\le(1+\varepsilon)^2$.
  - Lemma ST does not cover the Theorem 1 version, whose thresholds $a_n=c\sqrt n$ grow so a frozen walk can restart.
    We have not bounded its reverse constant.
  - The reverse constant and the Sidon constant are therefore unrelated in general.
  - $K$ is not stable under independent sums: $K(\Phi_{L,1})\le2$ but $K(\Phi_{L,2^L})\ge0.1677\sqrt L$, and
    Prop A gives $K(\Phi^{(m)})\to\ge\kappa_{\mathbb R}(\Phi)$ as $m\to\infty$.
- *NUMERICAL (exact LP, Sec. 7.6).* $K<\kappa_{\mathbb R}$ occurs, e.g. $(L,T)=(8,3)$: $K=1.2160\le1/p_L^2=1.3333$
  while $\kappa_{\mathbb R}=1.9007$. $K>\kappa_{\mathbb R}$ also occurs: $(5,1)$ gives $2.4142$ versus $2.2071$.
- *Doubly stochastic kernels.* If $k\ge0$ with $\mathbb E_\varepsilon k(\varepsilon,\omega)=K$ for all $\omega$ and
  $\int k(\varepsilon,\cdot)d\mu=K$ for all $\varepsilon$, then $K\ge\kappa_{\mathbb R}(\Phi)$. Indeed, for real $a$ and
  $\varepsilon=\operatorname{sgn}a$, $\sum|a_j|=\int k(\varepsilon,\cdot)\sum a_j\varphi_j\le K\Vert\sum a_j\varphi_j\Vert_\infty$.
  General positive kernels do not force this: the LP for $(6,4)$ gives $K_+=1.0646<\kappa_{\mathbb R}=1.3873$.

---------------------------------------------------------------------------------------------------------------------

## 4. C2: the order of the worst reverse constant

Summary of what is PROVED:

| setting | upper bound | lower bound | order |
|---|---|---|---|
| general, real $\Phi\in\mathcal C(M,C)$ of size $n$ | $\min(M\sqrt n,\ 2C^2\sqrt{(n+1)\ln2})$ (Cor U) | $0.1007\sqrt{\ln n}$ for $(C,M)=(2.93,\sqrt2)$ (Cor A') | OPEN (gap $\sqrt{\log n}$ vs $\sqrt n$) |
| $X=\ell_\infty^m$ | $2C^2\sqrt{\ln2m}$ (real), $4C^2\sqrt{\ln 2m}$ (complex) (Prop E) | $0.2015\sqrt{\ln m}$ (Thm A, $m=2^L$) | $\Theta(\sqrt{\log m})$ |
| $\dim X=d$ (real) | $4C^2\sqrt{d\ln5+\ln2}$ | $\gtrsim\sqrt{\log d}$ | OPEN |
| $X$ Hilbert, $L^p$ with $1\le p\le2$, scalars | $\sqrt2C^2$ (Prop S) | $1$ | $\Theta(1)$ |
| family $\Phi_{L,m}$, $m\ge2^L$ | $16\sqrt L$ (Thm B) | $0.1677\sqrt L$ (Thm A) | $\Theta(\sqrt L)=\Theta(\sqrt{\log n})$ |
| one stopped walk / $m$ stopped walks | $p_L^{-2}\le2$ / $p_L^{-2m}$ (Lemma ST) | $1$ | $\Theta(1)$ for $m=O(1)$ |
| real MDS with $\mathbb E[d^2\vert\mathcal F]\ge\sigma^2$ | $M/\sigma^2$ (Lemma C) | $1$ | $\Theta(1)$ |
| bounded OS, not $\psi_2$ (chaos) | $\le\sqrt N$ | $N^{1/4}/\sqrt2$ (Prop Ch) | polynomial |

### 4.1 Proposition S (Hilbert space and $L^p$, $1\le p\le2$). PROVED.

**Statement.** Let $\Phi$ be orthonormal and $\psi_2(C)$ (boundedness is not needed). If $X$ is a Hilbert space, or
$X=L^p(\nu)$ with $1\le p\le2$ (scalars included), then
$\mathbb E\Vert\sum r_jx_j\Vert\le\sqrt2\,C^2\int\Vert\sum\varphi_jx_j\Vert$.

*Proof for Hilbert $X$.*
1. Let $F=\sum\varphi_jx_j$. Then $\mathbb E\Vert F\Vert^2=\sum\Vert x_j\Vert^2$.
2. In an orthonormal basis $(e_i)$ of $\operatorname{span}\{x_j\}$, write $F_i=\sum_ja_{ij}\varphi_j$.
3. Minkowski in $L^2(\mu)$ and (T4) give
   $(\mathbb E\Vert F\Vert^4)^{1/2}=\Vert\sum_i|F_i|^2\Vert_{L^2}\le\sum_i(\mathbb E|F_i|^4)^{1/2}\le\sqrt2C^2\sum\Vert x_j\Vert^2$.
4. Hölder (T4) then gives $\mathbb E\Vert F\Vert\ge(\sum\Vert x_j\Vert^2)^{1/2}/(\sqrt2C^2)$, which is
   $\ge\mathbb E\Vert\sum r_jx_j\Vert/(\sqrt2C^2)$.

*Proof for $L^p$.*
1. Khintchine with constant 1 for $p\le2$ gives
   $\mathbb E\Vert\sum r_jx_j\Vert_p\le\Vert(\sum_j|x_j(s)|^2)^{1/2}\Vert_{L^p(ds)}$.
2. Minkowski's integral inequality and the scalar case of (T4) give
   $\int\Vert\sum\varphi_jx_j\Vert_pd\mu\ge\Vert\int|\sum_j\varphi_j(\omega)x_j(s)|d\mu(\omega)\Vert_{L^p(ds)}\ge\Vert(\sum|x_j(s)|^2)^{1/2}\Vert_p/(\sqrt2C^2)$. $\square$

This settles the NOTE's Sec. 3 "check": no counterexample can live in the scalars, in Hilbert spaces or in $L^p$ with
$p\le2$. Vector-valued $X$ containing large $\ell_\infty^m$'s is essential (Prop E).

### 4.2 Proposition E ($X=\ell_\infty^m$) and Corollary U. PROVED.

**Prop E.** For $\Phi\in\mathcal C(M,C)$ and $X=\ell_\infty^m$:
$\mathbb E\Vert\sum r_jx_j\Vert\le2C^2\sqrt{\ln(2m)}\int\Vert\sum\varphi_jx_j\Vert$ (real scalars), and with $4C^2$ for
complex.

*Proof.* Let $a_i=(x_j(i))_j$ be the $i$-th coordinate row.
- *Rademacher side:* $\mathbb E\max_i|\langle r,a_i\rangle|\le\sqrt{2\ln2m}\,\max_i|a_i|_2$, by the subgaussian maximal
  inequality over $2m$ variables. For complex scalars, split into real and imaginary parts (factor 2).
- *$\varphi$ side:* $\int\max_i|\sum_j\varphi_ja_i(j)|\ge\max_i\int|\cdots|\ge\max_i|a_i|_2/(\sqrt2C^2)$ by (T4). $\square$

**Sharpness.** Theorem A works in $\ell_\infty^m$ with $m=2^L$ and gives $0.1677\sqrt L=0.2015\sqrt{\ln m}$. So in
$\ell_\infty^m$ the order is $\Theta(\sqrt{\log m})$, uniformly in $n$.

**Corollary U.**
- For real $\Phi\in\mathcal C(M,C)$: $K(\Phi)\le2C^2\sqrt{(n+1)\ln2}$, by Lemma R with $m=2^n$; complex systems give
  $4C^2\sqrt{(n+1)\ln 2}$.
- Also $K(\Phi)\le M\sqrt n$ (Sec. 1.1).
- For a real $d$-dimensional $X$: embed $X$ into $\ell_\infty^{5^d}$ with distortion 2, using a $\frac12$-net of the
  dual sphere. This gives $K_X(\Phi)\le4C^2\sqrt{d\ln5+\ln2}$.

**Consequence (where a large counterexample must live).** By Prop E, a test in $\ell_\infty^m$ with ratio $K$ needs
$m\ge\frac12\exp(K^2/(4C^4))$. Any system with $K\gg\sqrt{\log n}$ would therefore need a super-polynomial number of
test coordinates (equivalently $\dim X\gg K^2/C^4$).

### 4.3 Theorem B (controlled Riesz product: $K(\Phi_{L,m})\le16\sqrt L$ for every $m$). PROVED.

**Statement.** For all $L,m\ge1$, $K(\Phi_{L,m})\le16\sqrt L$. Combined with Theorem A, for $m\ge2^L$:
$$0.1677\sqrt L\le K(\Phi_{L,m})\le16\sqrt L .$$
For $m=2^L$ (so $n=L2^L$) this is $K\asymp\sqrt{\log n}$.

*Proof.*

**Step 1 (tilted laws and the coefficients $c_i$).** Work within one block. Let $K>0$. For
$\eta\in\{-1,1\}^{i-1}$, define recursively $c_i(\eta)\in[0,1]$ and the probability $Q_\eta$ on the block. Under
$Q_\eta$, the coordinates $(\omega_1,\dots,\omega_{i-1})$ have density $\prod_{j<i}(1+\eta_jc_j(\eta_{<j})\,\omega_jv_j)$
with respect to the uniform law, and the later coordinates are uniform.
- Each factor is $\ge0$ and has conditional mean 1, so $Q_\eta$ is a probability.
- Under $Q_\eta$: $Q(\omega_j=\pm1|\mathcal F_{j-1})=(1\pm\eta_jc_jv_j)/2$.

Set
$$q_i(\eta):=Q_\eta(v_i=1),\qquad c_i(\eta):=\frac{p_i}{K\,q_i(\eta)}.$$
This requires $q_i(\eta)>0$ and $c_i(\eta)\le1$, which Step 3 verifies. Note that $q_i$ depends only on
$c_1,\dots,c_{i-1}$.

**Step 2 (the kernel and its identities).** For $m$ blocks define
$$k(\varepsilon,\omega):=K\prod_{R=1}^m\prod_{i=1}^L\big(1+\varepsilon_{R,i}\,c_i(\varepsilon_{R,<i})\,\omega_{R,i}v_{R,i}(\omega)\big),$$
with a single global factor $K$.
1. *Positivity:* $k\ge0$.
2. *Mass in $\varepsilon$:* $\mathbb E_\varepsilon k(\cdot,\omega)=K$ for every $\omega$. Integrate out $\varepsilon_{R,L}$, then
   $\varepsilon_{R,L-1}$, and so on. Each $\varepsilon_{R,i}$ appears linearly in its own factor, and in later factors
   only through $c_j(\varepsilon_{R,<j})$, $j>i$, which have already been integrated.
3. *Reproduction:* $\int k(\varepsilon,\cdot)\varphi_{R,i}\,dP=\varepsilon_{R,i}$ for every $\varepsilon$.
   - Blocks $R'\ne R$ integrate to 1 (martingale property).
   - In block $R$, the factors with index $j>i$ integrate to 1 conditionally.
   - What remains is
     $\frac1{p_i}\mathbb E[\prod_{j<i}(\cdot)(1+\varepsilon_{R,i}c_i\omega_iv_i)\omega_iv_i]=\frac{\varepsilon_{R,i}c_i}{p_i}\mathbb E[\prod_{j<i}(\cdot)v_i]=\varepsilon_{R,i}c_iq_i/p_i$.
   - Multiplying by $K$ gives $\varepsilon_{R,i}$, by the choice of $c_i$.

By Lemma R0, $K(\Phi_{L,m})\le K$ as soon as all $c_i(\eta)\le1$. The conditions do not depend on $m$, so the kernel
is doubly stochastic and uniform in $m$.

**Step 3 (induction: $q_i(\eta)\ge1/4$ for $K=16\sqrt L$).**
1. *Base and consequence.* $q_1=1$. If $q_j\ge1/4$ for all $j<i$ and all prefixes, then
   $c_j\le4p_j/K\le4/K=1/(4\sqrt L)$.
2. *Decomposition under $Q_\eta$.* For $k\le i-1$ write $S_k=D_k+N_k$, where $D_k=\sum_{j\le k}\eta_jc_jv_j$ and
   $N_k=\sum_{j\le k}(\omega_j-\eta_jc_j)v_j$.
   - $|D_k|\le L/(4\sqrt L)=\sqrt L/4$.
   - $N$ is a $Q$-martingale. Its increments lie in the predictable interval $[(-1-\eta_jc_j)v_j,(1-\eta_jc_j)v_j]$ of
     length $\le2$.
3. *Exit probability.* By A1(a), $\{v_i=0\}=\{\max_{k\le i-1}|S_k|>T\}\subset\{\max|N_k|>(\theta-\frac14)\sqrt L\}$.
   So by (T1),
   $$1-q_i\le2\exp\Big(-\frac{(\theta-\frac14)^2L}{2(i-1)}\Big)\le2e^{-(\theta-1/4)^2/2}=0.734827<\tfrac34 .$$
4. Hence $q_i\ge1/4$, and $c_i\le1/(4\sqrt L)\le1$ for every prefix. $\square$

**Remarks.**
- *Constant.* The same induction works for $K=\kappa\sqrt L$ whenever $2e^{-(\theta-4/\kappa)^2/2}\le3/4$, i.e.
  $\kappa\ge15.12$. Optimizing the threshold $q$ gives $\kappa\approx15.08$.
- *NUMERICAL.* The minimal feasible constant for this kernel is $0.50$-$0.71\sqrt L$ (all prefixes, $L\le20$), and
  $0.58$-$0.65\sqrt L$ for the constant prefix up to $L=4096$ (Sec. 7.5).
- *Limitation.* The kernel is doubly stochastic, so it cannot beat $\kappa_{\mathbb R}(\Phi_{L,1})\ge0.2653\sqrt L$.
  For $m=1$ the optimal kernels are different (Lemma ST gives $\le2$).

### 4.4 Lemma C (MDS with nondegenerate conditional variance). PROVED (likely folklore).

**Statement.** Let $(d_j)_{j\le n}$ be a real MDS with respect to $(\mathcal F_j)$ ($\mathcal F_0$ trivial), with
$|d_j|\le M$, $\mathbb Ed_j^2=1$ and $V_j:=\mathbb E[d_j^2|\mathcal F_{j-1}]\ge\sigma^2$ a.s. Then $K(d)\le M/\sigma^2$.

*Proof.*
1. Use the kernel $k=K\prod_j(1+\varepsilon_jc_j(\varepsilon_{<j})d_j)$ with $c_j=1/(K\,\mathbb E_{Q_{\varepsilon_{<j}}}V_j)$,
   where $Q$ has density $\prod_{i<j}(1+\varepsilon_ic_id_i)$.
2. As in Thm B, $\mathbb E_\varepsilon k=K$ and $\int kd_j=K\varepsilon_jc_j\mathbb E_QV_j=\varepsilon_j$.
3. Positivity needs $c_j\le1/M$. Since $c_j\le1/(K\sigma^2)$, this holds when $K=M/\sigma^2$. $\square$

**Remarks.**
- This is the reverse counterpart of Pisier JFAA Lemma 10 ("any real valued martingale difference sequence with
  values in $[-1,1]$ is 1-dominated by $(\varepsilon_n)$").
- Problem 10.3 therefore has an affirmative answer on this subclass. A counterexample needs conditional variances
  that degenerate, as stopping does in $\Phi_{L,m}$ ($V_k=v_k/p_k^2\in\{0,1/p_k^2\}$). Thm B is the controlled
  substitute for this lemma.

### 4.5 Proposition Ch (contrast: without $\psi_2$ the growth can be polynomial). PROVED.

**Statement.** Let $N=k^2$ and $f_{ij}(\omega,\omega')=\omega_i\omega'_j$ on $\{-1,1\}^k\times\{-1,1\}^k$ (a decoupled chaos).
It is orthonormal and bounded by 1, and $K(f)\ge N^{1/4}/\sqrt2$. Its $\psi_2$ constant is $\ge\sqrt{k/\ln4}=0.849N^{1/4}$.

*Proof.*
1. *Test.* Take $X=S_1^k$ (trace class) and $x_{ij}=E_{ij}$.
2. *$f$ side.* $\sum f_{ij}E_{ij}=\omega\omega'^{\,T}$ has trace norm exactly $|\omega|_2|\omega'|_2=k$.
3. *Rademacher side.* For a $\pm1$ matrix $A$:
   - Hölder on singular values gives $\Vert A\Vert_{S_1}\ge\Vert A\Vert_{S_2}^3/\Vert A\Vert_{S_4}^2$;
   - $\mathbb E\Vert A\Vert_{S_4}^4=\mathbb E\operatorname{tr}(AA^T)^2=2k^3-k^2$;
   - Jensen then gives $\mathbb E\Vert A\Vert_{S_1}\ge k^3/\sqrt{2k^3-k^2}\ge k^{3/2}/\sqrt2$.
4. *$\psi_2$ lower bound.* Take $a_{ij}=1/k$. Then $f=k$ with probability $2\cdot4^{-k}$, which forces $t^2\ge k/\ln4$. $\square$

This matches Astashkin 2017, Prop. 1 / Lemma 1 (an $\ell_\infty$ version, with an extra Gaussian factor).

### 4.6 Lemma F (flat sign patterns are Sidon-good). PROVED (cites BL thm:RS and Talagrand's convex concentration).

**Statement.** Let $\Phi$ be real, $\psi_2(C)$, with $\Vert\varphi_j\Vert_2=1$, bounded by $M$, and let
$\tilde\gamma=\tilde\gamma(C)$ be the RS constant of BL thm:RS. For real $a$ and $\beta<\tilde\gamma$,
$$P_\eta\Big(\Big\Vert\sum\eta_ja_j\varphi_j\Big\Vert_\infty\le\beta|a|_1\Big)\le4\exp\Big(-\frac{((\tilde\gamma-\beta)|a|_1-8\sqrt\pi M|a|_2)_+^2}{16M^2|a|_2^2}\Big).$$

*Proof.*
1. $F(\eta)=\Vert\sum\eta_ja_j\varphi_j\Vert_\infty$ is convex and $M|a|_2$-Lipschitz on $[-1,1]^n$.
2. Talagrand's inequality gives $P(|F-\operatorname{Med}F|\ge s)\le4e^{-s^2/(16M^2|a|_2^2)}$.
3. Hence $|\mathbb EF-\operatorname{Med}F|\le8\sqrt\pi M|a|_2$.
4. BL thm:RS gives $\mathbb EF\ge\tilde\gamma|a|_1$. $\square$

**Reading.** For flat coefficient vectors, all but an exponentially small fraction of sign patterns are Sidon-good.
In Theorem A the defect sits on the patterns $\pm(1,\dots,1)$ within a block (probability $2^{1-L}$). Exploiting it
needs about $2^L$ independent copies, and the $\sqrt{\log m}$ of Prop E is the price of the union over $m$ such
events. This is a heuristic link, not a proof.

### 4.7 Status of C2; conjecture and obstruction

**CONJECTURE (Conj K).** $K_n(C,M)\asymp_{C,M}\sqrt{\log n}$.

Evidence:
1. The order is sharp in $\ell_\infty^m$ for every $m\le n^{O(1)}$ (Prop E and Thm A).
2. It is sharp on the extremal family (Thm A and Thm B).
3. The other natural mechanisms give $O(1)$: stopped walks (Lemma ST), nondegenerate MDS (Lemma C), and Hilbert or
   $L^p$ targets (Prop S).
4. The exact LP toys are consistent with Lemma ST and Thm B (Sec. 7.6). They are too small to say anything about
   growth.

Obstruction to a proof:
- By Lemma R, an upper bound $C'\sqrt{\log n}$ is the statement
  $\mathbb E\sup_{t\in T}|\langle r,t\rangle|\le C'\sqrt{\log n}\ \mathbb E\sup_{t\in T}|\langle\varphi,t\rangle|$ for all finite
  $T\subset\mathbb C^n$, i.e. a Bernoulli-type minoration for $\varphi$-processes with a $\sqrt{\log n}$ loss.
- The only lower-bound input available for general bounded orthonormal $\psi_2$ systems is the one-functional estimate
  (T4). It yields exactly Prop E and Cor U, and loses $\sqrt{\log|T|}$, which is up to $\sqrt n$.
- The tools for Bernoulli processes do not transfer: Sudakov minoration, majorizing measures and the Bednorz-Latała
  decomposition $b(T)\approx\inf\{\sup_{T_1}\Vert t\Vert_1+g(T_2)\}$.
  - For the Gaussian part, Theorem A is a failure of Sudakov minoration for the $\varphi$-process by exactly
    $\sqrt{\log}$: $2m$ orthogonal directions of norm $\ge\sqrt{L/2}$, with $\varphi$-supremum $\le\theta\sqrt L+1$.
  - For the $\ell_1$ part, the $\varphi$-process satisfies no Sidon-type bound (thm:CE, Prop A).
- We could not prove $O(\sqrt{\log n})$, nor $O(\log n)$, nor any $o(\sqrt n)$ bound in general.

**Smallest missing lemma (ML-K). OPEN.** For real $\Phi\in\mathcal C(M,C)$ of size $n$ and every finite
$T\subset\mathbb R^n$:
$$\mathbb E\sup_{t\in T}|\langle r,t\rangle|\ \le\ c(C,M)\sqrt{\log n}\int\sup_{t\in T}|\langle\varphi,t\rangle|\,d\mu .$$
- By Lemma R (with $|T|\le2^n$), ML-K is exactly the upper half of Conj K.
- By Prop E it already holds, with $c=2C^2\sqrt{A+1}$, whenever $|T|\le n^A$. The open case is super-polynomial $|T|$.
- Theorem A shows the factor $\sqrt{\log n}$ cannot be removed.

What a counterexample to Conj K would have to look like:
- by Prop E: super-polynomially many test coordinates;
- not a stopped-walk system (Lemma ST), not a nondegenerate MDS (Lemma C);
- it must defeat every doubly stochastic Riesz-type kernel at scale $\sqrt{\log n}$ (cf. Thm B).

Caveat: we have no argument excluding systems that suppress exponentially many independent rare patterns at once
with a bounded system. The heuristic against it is that the union bound needed for simultaneous stopping in many
directions destroys either boundedness or the $\psi_2$ bound.

---------------------------------------------------------------------------------------------------------------------

## 5. C3: the $\ell_1$-level converse the authors plausibly intended

### 5.1 The forward statements in BL

- **BL prop:main (verbatim structure):** if $\Phi$ is $\psi_2(C)$ with $\Vert\varphi_j\Vert_2=1$, $\Vert x_j\Vert\le1$, then
  $\int\Vert\sum|\lambda_j|\varphi_jx_j\Vert\ge\beta\sum|\lambda_j|$ implies
  $\int\Vert\sum\lambda_jr_jx_j\Vert\ge\gamma(\beta,C)\sum|\lambda_j|$.
- **BL thm:RS** follows from it with $X=L^\infty$ and $x_j=\overline{\varphi_j(x)}$: every $\psi_2$ system is RS with
  $\tilde\gamma(C)$.

So the forward direction is an $\ell_1$-level transfer, "$\varphi$-side $\ell_1$-large $\Rightarrow$ Rademacher side
$\ell_1$-large". Problem 10.3 asks for the converse at the operator level. Theorem A shows that is false.

### 5.2 Classes and formulations

Classes of finite systems:
- $\mathcal C(M,C)$: bounded orthonormal $\psi_2$ systems (Sec. 1.1).
- $\mathcal D(M,D)$: systems $\psi\subset L^\infty(\mu)$ bounded by $M$ that are biorthogonal to a $D$-Gaussian-dominated
  system. That is, there is $u:L^1(P_g)\to L^1(\mu)$ with $\Vert u\Vert\le D$ and $\int u(g_j)\psi_k\,d\mu=\delta_{jk}$,
  for i.i.d. standard Gaussians $g_j$. By Pisier MRL Prop. 2.3 this is equivalent (up to $1+\varepsilon$) to his (2.2):
  $|\sum_na_{nn}|\le D\,\mathbb E\Vert\sum_ng_n(\sum_ka_{nk}\psi_k)\Vert_\infty$ for all matrices.
- $\mathcal{RS}(M,\gamma_0)$: orthonormal systems bounded by $M$ with RS constant $\ge\gamma_0$.

Facts from Pisier (MRL 2017; hypotheses checked):
- **(F1)** $\mathcal C(M,C)\subset\mathcal D(M,\tau_0C)$ with $\tau_0$ numerical.
  - MRL Thm 1.7: "any C-subGaussian sequence $\{\varphi_n\}\subset L_1(T,m)$ is $\tau_0C$-dominated by $(g_n)$".
  - Pisier's "C-subGaussian" is the $\psi_2(C)$ condition (0.1) with the $\le e$ normalization (0.2). It is implied
    by ours and needs no mean-zero assumption.
  - Apply this to $\overline\varphi$, which is $\psi_2(C)$ and biorthogonal to $\varphi$.
- **(F2)** If $\psi$ is an OS bounded by $M$ and RS with constant $\gamma$, then $\psi\otimes\psi\in\mathcal D(M^2,D(M,\gamma))$.
  - Pisier (MRL Sec. 2, lines 517-520): for bounded systems, Rademacher RS is equivalent to "randomly Sidon" with
    Gaussians.
  - Then apply MRL Remark 2.5 to the biorthogonal pair $(M\psi_n,\overline{\psi_n}/M)$, which needs
    $\Vert\overline{\psi_n}/M\Vert_\infty\le1$, and then Prop. 2.3.
- **(F3)** If $\psi^1\in\mathcal D(M_1,D_1)$ and $\psi^2\in\mathcal D(M_2,D_2)$, possibly on different probability spaces,
  then $\psi^1\otimes\psi^2$ is Sidon with a constant depending only on $D_iM_i$.
  - MRL Thm 1.10 / Cor. 1.12: systems biorthogonal to 1-dominated systems and bounded by $C'_i$ give
    $\sum|a_n|\le\alpha(C'_1,C'_2)\sup|\sum a_n\psi^1_n(t_1)\psi^2_n(t_2)|$.
  - $D$-domination reduces to 1-domination by rescaling (MRL Remark 1.18).

Known consequences: $\psi_2\Rightarrow\otimes^2$ (F1+F3); RS $\Rightarrow\otimes^4$ (F2+F3; MRL Thm 2.7);
$\varphi\otimes\psi\otimes\psi$ is Sidon for $\varphi\in\mathcal C$ and $\psi$ bounded RS (F1+F2+F3).

Formulations for a class $\mathcal K$ ($\beta$ depends only on $\gamma$ and the class parameters; $\Vert x_j\Vert\le1$):
- **Literal($\mathcal K$):** $\sup_{\Phi\in\mathcal K}K(\Phi)<\infty$.
- **V1($\mathcal K$), fixed $\lambda$:** $\mathbb E\Vert\sum\lambda_jr_jx_j\Vert\ge\gamma\sum|\lambda_j|\ \Rightarrow\ \int\Vert\sum\lambda_j\varphi_jx_j\Vert\ge\beta\sum|\lambda_j|$.
- **V2($\mathcal K$), all $\lambda$:** if $\mathbb E\Vert\sum\lambda_jr_jx_j\Vert\ge\gamma\sum|\lambda_j|$ for all $\lambda$, then
  $\int\Vert\sum\lambda_j\varphi_jx_j\Vert\ge\beta\sum|\lambda_j|$ for all $\lambda$.

V1 is the exact converse of prop:main. Since $x_j$ may absorb phases, $\lambda_j\ge0$ may be assumed.

### 5.3 Proposition V (implications). PROVED.

- **(a)** Literal($\mathcal K$) with constant $K$ $\Rightarrow$ V1($\mathcal K$) with $\beta=\gamma/K$ $\Rightarrow$ V2($\mathcal K$).
- **(b)** V2($\mathcal C$) + BL thm:RS $\Rightarrow$ every $\Phi\in\mathcal C(M,C)$ is $\otimes^2$-Sidon with constant
  $\le1/(M\beta(\tilde\gamma/M))$. This is Pisier's theorem; V2($\mathcal C$) is consistent with it and implies it.
- **(c)** V2($\mathcal C$) $\Rightarrow$ for $\varphi\in\mathcal C(M,C)$ and $\psi$ any bounded (by $M'$) RS system with
  constant $\gamma'$, $\varphi\otimes\psi$ is Sidon with constant $\le1/(M'\beta(\gamma'/M'))$. This would improve the
  known $\varphi\otimes\psi\otimes\psi$.
- **(d)** V2($\mathcal D$) $\Rightarrow$ every bounded RS orthonormal $\psi$ is $\otimes^3$-Sidon. This is plausibly the
  Note's "three-fold".
- **(e)** V2($\mathcal{RS}$) $\Rightarrow$ every bounded RS orthonormal $\psi$ is $\otimes^2$-Sidon. This is the Note's
  "two-fold".

*Proof.*
1. (a) is immediate.
2. (b) Take $X=L^\infty(\mu)$ and $x_j=\varphi_j/M$. BL thm:RS gives the V2 hypothesis with $\gamma=\tilde\gamma/M$.
   The conclusion is $\int\Vert\sum\lambda_j\varphi_j(\omega)\varphi_j(\cdot)\Vert_\infty d\mu(\omega)\ge M\beta\sum|\lambda_j|$.
   Finally $\Vert G\Vert_{L^\infty(\mu\otimes\mu)}\ge\Vert G(\omega,\cdot)\Vert_\infty$ for a.e. $\omega$ (Fubini on the
   exceptional null set).
3. (c) Same, with $X=L^\infty(\mu')$, $x_j=\psi_j/M'$, and RS of $\psi$ as the hypothesis.
4. (d) By (F2), $\Phi:=\psi\otimes\psi\in\mathcal D$. Apply V2($\mathcal D$) to $\Phi$ with $X=L^\infty$, $x_j=\psi_j/M$ and
   the RS hypothesis. The conclusion is Sidonicity of $\psi^{\otimes3}$.
5. (e) Same as (b), with RS replacing thm:RS. $\square$

### 5.4 FAILED route (W): from the $\psi_2$-class converse to "RS $\Rightarrow\otimes^3$" through tensor powers

The natural input for (d) using only V2($\mathcal C$) would be $\psi^{\otimes k}\in\mathcal C$, i.e. tensor powers of an
RS system being $\psi_2$. This fails even for Sidon systems.

**Example.** Let $P(E)=\delta=\frac1{2n}$, put Rademachers $r_j$ on $E^c$, and set
$w_j=\mathbf 1_E+\mathbf 1_{E^c}v_j$ with $v_j=(1-\delta)^{-1/2}(r_j-c\sum_kr_k)$ and $c=(1-1/\sqrt2)/n$.
- *Orthonormal:* this requires $nc^2-2c+\delta=0$, which the choice of $c$ satisfies.
- *Bounded:* $|w_j|\le(1-\delta)^{-1/2}(2-1/\sqrt2)\approx1.30$.
- *Sidon:* for real $a$, $\Vert\sum a_jw_j\Vert_\infty\ge\max(|A|,\ \sum|a_j|-(1-\frac1{\sqrt2})|A|)$ with $A=\sum a_j$.
  So $\kappa_{\mathbb R}\le2-1/\sqrt2=1.293$, and $\kappa\le2.59$.
- *Not $\psi_2$, in every tensor power:* on $E^k$, which has probability $(2n)^{-k}$, every $w_j^{\otimes k}$ equals 1.
  With $a_j=n^{-1/2}$ this gives $\psi_2$ constant $\ge\sqrt{n/\ln(2^{k+1}n^k)}\to\infty$ for every $k$.

So V2($\mathcal C$) cannot be fed with $\psi^{\otimes k}$. (By (F2), $w\otimes w\in\mathcal D$ nevertheless.) We could not
derive "RS $\Rightarrow\otimes^3$" (or $\otimes^2$) from V1 or V2 over $\mathcal C$. Getting it requires the larger class
$\mathcal D$, as in (d). Status: FAILED (route only; nothing is refuted). The trivial fact
$\kappa(\psi^{\otimes k})\le\kappa(\psi)^k$ shows the example says nothing about the conclusions themselves.

### 5.5 What the construction says about V1 and V2

1. **It refutes Literal($\mathcal K$) for $\mathcal K=\mathcal C$, $\mathcal D$, $\mathcal{RS}$.** The systems of
   Theorem A lie in $\mathcal C\subset\mathcal D$, and they are RS by BL thm:RS. It also refutes Literal for bounded
   orthonormal $\psi_2$ Sidon systems (Prop D). So any meaningful converse has to be $\ell_1$-level.
2. **It does not test V1 or V2.**
   - In the Theorem A test, the Rademacher side is about $L$, while $\sum_{R,k}\Vert x_{R,k}\Vert\ge mL/\sqrt2$. So
     the $\ell_1$-ratio is $\gamma\le\sqrt2/m=\sqrt2\,2^{-L}$, and $\beta(\gamma)$ may be that small.
   - Grouping blocks into $\ell_1$-sums of $\ell_\infty$'s gives the same $\gamma\approx2^{-L}$.
   - $\ell_1$-sums over blocks split both sides, so the ratio is a weighted average of single-block ratios. Single
     blocks satisfy the literal inequality with $K\le2$ (Lemma ST), hence V1 with $\beta=\gamma/2$.
   - For the full family, Theorem B gives V1 only with $\beta=\gamma/(16\sqrt L)$, which is not uniform.
     **V1($\mathcal C$) for the family $\Phi_{L,m}$ with $\beta$ independent of $L$ is open.** This is the smallest
     missing lemma for C3 (ML-V).
   - *Reduction for ML-V* (PROVED, using Elton's theorem, Trans. AMS 279 (1983)). Take $\Phi\in\mathcal C(M,C)$ real,
     $X$ real and $\lambda\equiv1$.
     - Elton: $\mathbb E\Vert\sum r_jx_j\Vert\ge\gamma n$ gives $J$ with $|J|\ge c(\gamma)n$ and
       $\Vert\sum_Ja_jx_j\Vert\ge\delta(\gamma)\sum_J|a_j|$ for real $a$.
     - Pointwise $\Vert\sum_J\varphi_j(\omega)x_j\Vert\ge\delta\sum_J|\varphi_j(\omega)|$, so (T4) gives
       $\int\Vert\sum_J\varphi_jx_j\Vert\ge\delta\,c(\gamma)\,n/(\sqrt2C^2)$.
     - So V1 holds for the sub-sum over $J$. The missing step is $\int\Vert\sum_j\varphi_jx_j\Vert\gtrsim\int\Vert\sum_J\varphi_jx_j\Vert$
       for such $J$; for Rademachers this is (T5).
     - For $\Phi_{L,m}$ with $m\ge2^L$ this comparison fails at the operator level by $\sqrt L$. With $x_{R,k}=p_ke_R$
       and $J=\{(R,k):k\text{ odd}\}$, a block showing the alternating pattern $+,-,+,\dots$ never stops. So
       $\int\max_R|\sum_{k\in J}f_{R,k}|\ge(1-e^{-1})\lceil L/2\rceil$, while the full sum is $\le\lfloor T\rfloor+1$.
       These $x$ are not $\ell_1$-equivalent on $J$, so ML-V is not refuted.
3. **Status: V1 and V2 over $\mathcal C$, $\mathcal D$ and $\mathcal{RS}$ are OPEN.** No example known to us violates them.
   Proving V2($\mathcal D$) would give RS $\Rightarrow\otimes^3$, and V2($\mathcal{RS}$) would give RS $\Rightarrow\otimes^2$.
   Both are open problems of Pisier: MRL Remark 2.8, "We do not know whether, in the situation of Theorem 2.7,
   $\otimes^4$-Sidon already implies $\otimes^2$-Sidon"; slides, "Open question: What about k = 2 or k = 3 ?".
4. **The Note's implication is vacuous as stated.** The Note says RS $\Rightarrow\otimes^2/\otimes^3$ "would follow from
   an affirmative answer to Problem 10.3". That premise is false (Cor A1, Thm A), and the question RS
   $\Rightarrow\otimes^2/\otimes^3$ remains open.

---------------------------------------------------------------------------------------------------------------------

## 6. Novelty check

**Question:** does any source state, prove or disprove that the Rademacher sequence is uniformly dominated by bounded
orthonormal $\psi_2$ systems, i.e. that eq:radMaj can be reversed?

**Answer:** no source found does.

1. **BL (2017).** Problem 10.3, verbatim: "Are all orthonormal $\psi_2(C)$ averages equivalent? In other words, if
   $\phi_1,\ldots,\phi_n$ are uniformly bounded, orthonormal and $\psi_2(C)$ can the inequality (eq:radMaj) be
   reversed?" The Note added: "This raises the problem of deciding if Rademacher-Sidonicty implies that the three or
   two-fold tensor is Sidon. This would follow from an affirmative answer to Problem 10.3." BL treat it as open.
   Their thm:CE is exactly what Cor A1 needs, but they do not draw the conclusion.
2. **Pisier, "On uniformly bounded orthonormal Sidon systems", MRL 24 (2017), arXiv:1602.02430.** Forward domination
   only:
   - Thm 1.7: subgaussian implies dominated by Gaussians.
   - Thm 1.10 / Cor 1.12: tensor products of dominated systems are Sidon.
   - Prop 2.3, Remarks 2.4-2.6, Thm 2.7: randomly Sidon iff $\otimes^4$-Sidon.
   - Remark 2.8, verbatim: "We do not know whether, in the situation of Theorem 2.7, ⊗4-Sidon already implies
     ⊗2-Sidon. By [5], it does not imply Sidon."
   - No converse domination statement.
3. **Pisier, "A note on Sidon sets in bounded orthonormal systems", JFAA 25 (2019), arXiv:1704.02969.**
   - Thm 1: a walk-type MDS, bounded by $1+\varepsilon$, subgaussian, with Sidon constant $C_n\ge\delta_\varepsilon\sqrt n$.
     Its Remark 2 gives Maurey's fixed-threshold stopped version, which is our block.
   - Lévy's criterion (10)-(11) is our Lemma R.
   - Remark 8, verbatim: "If we assume moreover that the β-subgaussian sequence $(\varphi_n)$ is uniformly bounded, i.e.
     that $\Vert\varphi_n\Vert_\infty\le\alpha$ for all n, then, for some numerical constant K′, the sequence
     $(\varphi_n)$ is K′(β+α)-dominated by $(\varepsilon_n)$. This follows from the solution by Bednorz and Latala [1]
     of Talagrand's Bernoulli conjecture."
   - Lemma 10: "any real valued martingale difference sequence with values in [−1, 1] is 1-dominated by $(\varepsilon_n)$".
   - All forward. By Lemma ST, the Remark 2 example has reverse constant $\le(1+\varepsilon)^2$, so the paper's
     examples are not counterexamples to the reverse as they stand.
4. **Pisier, "Subgaussian sequences in probability and Fourier analysis", survey, arXiv:1607.01053 (2016).**
   - Sec. 4: Def. 4.5 of domination and Prop. 4.6 (Maurey/Lévy criterion).
   - Sec. 10 discusses BL ($\otimes^5$, $\otimes^2$) but not Problem 10.3.
   - Lemma 3.2 is the moment argument behind our Lemma P.
5. **Pisier, "Completely Sidon sets in C*-algebras", Monatsh. Math. (2018), arXiv:1705.08680.** Domination is used in
   the forward direction only.
6. **Pisier, talks** (IAS May 2016; Copenhagen June 2016; RAFA Oct 2018).
   - "Open question: What about k = 2 or k = 3 ?" (about randomly Sidon $\Rightarrow\otimes^k$).
   - "Open Question: Are subGaussian systems finite unions of Sidon systems ?"
   - No reverse domination.
7. **Talagrand, Upper and Lower Bounds for Stochastic Processes, 2nd ed. (2021), Sec. 19.4 "Sidon sets".**
   - Thm 19.4.4 ($\otimes^2$ with $LA^2(A+B)^4$).
   - Prop 19.4.5, verbatim: "Under the conditions of Theorem 19.4.4, there exist operators
     $U_j:L_1(T,\mu)\to L_1(\Omega,\nu)$ such that $U_j(\varepsilon_n)=\varphi_{j,n}$ and $\Vert U_j\Vert\le L(A+B)$."
   - Lemma 19.4.7 (Lévy extension).
   - Forward only; no converse.
8. **Astashkin, "On comparing systems of random variables with the Rademacher sequence", Izv. Math. 81 (2017).**
   - Prop. 1, verbatim (Russian; translation):
     - "Последовательность $\{g_k\}$ мажорирует по распределению систему Радемахера, но
       $\sup_{\{x_k\}\subset l_\infty}\frac{E\Vert\sum x_kr_k\Vert_{l_\infty}}{E\Vert\sum x_kg_k\Vert_{l_\infty}}=\infty$".
     - Translation: "The sequence $\{g_k\}$ majorizes the Rademacher system in distribution, but [the ratio] $=\infty$."
     - Here $g_k=2gf_k$ with $f_k$ the decoupled chaos $r_{2i-1}r_{2j}$ and $g$ an independent Gaussian. This system
       is unbounded and not $\psi_2$; cf. our Prop Ch.
   - Remark after Thm 6 (Thm 6 is the two-sided distributional comparison for Sidon sets of characters,
     Asmar-Montgomery-Smith), verbatim:
     - "Учитывая локальный характер свойства сидоновости, нетрудно привести пример системы Сидона $\{g_i\}$,
       состоящей из с.в., не являющихся характерами, для которой не выполняется ни одно из неравенств теоремы 6."
     - Translation: "Taking into account the local character of the Sidon property, it is not difficult to give an
       example of a Sidon system $\{g_i\}$ of random variables that are not characters for which neither of the
       inequalities of Theorem 6 holds."
     - This is the closest statement found. It is unproved there, concerns general (unnormalized, unrestricted) Sidon
       systems, and can be realized trivially by scaling or by non-orthonormal systems.
     - Prop D realizes failure of the left inequality of Thm 6, in integrated form with growth $\gtrsim\sqrt{\log n}$,
       inside bounded orthonormal $\psi_2$ Sidon systems with constant 1.
   - Thm 7 and the remark after it: BL thm:RadMajor, which Astashkin notes is essentially equivalent to his Thm 4
     ("a uniformly bounded sequence is $\psi_2(C)$ iff $\{g_k\}\prec\{r_k\}$"). Forward only.
   - Astashkin's 2020 book chapter "The Comparison of Systems of Random Variables" was not accessible beyond its
     abstract. It is cited as containing the 2017 material; NOT READ.
9. **Bednorz-Latała, Ann. of Math. 180 (2014).** Bernoulli processes; nothing on orthonormal systems. It is used by BL
   and Pisier for the forward direction.
10. **Citers.** All citers of BL in two citation databases were checked by title and abstract, with full text where
    relevant (sidon-union STATUS Sec. 10): Lewko 2026, Kashin 2024, Limonova-Malykhin-Temlyakov 2024, Bakas,
    Breuillard-Pisier, Pisier, Astashkin, Talagrand. The stored citer lists of Pisier's MRL, survey and JFAA papers
    (/agent/work/status_early/cit*.json) were rescanned by title on this pass. None addresses Problem 10.3.

**Verdict: the negative answer appears new.**
- The qualitative part (Cor A1) is a short deduction from BL's own thm:CE ("easy in hindsight").
- The following appear new as far as searched:
  - the quantitative $\sqrt{\log n}$ lower bound with explicit constants (Thm A, Cor A');
  - the matching upper bound for the extremal family (Thm B);
  - sharpness in $\ell_\infty^m$ (Prop E);
  - the single-stopping-time bound (Lemma ST);
  - Prop D;
  - the C3 formulations and implications, including (c) and (d) of Prop V.

---------------------------------------------------------------------------------------------------------------------

## 7. Numerics (all NUMERICAL unless marked exact)

To reproduce, run from targets/sidon-ave/code/constructor/:
- `python3 verify_block_system.py` (5 s);
- `python3 verify_upper_kernel.py` (seconds);
- `python3 -u lp_exact_reverse.py` (about 4 min);
- `python3 -u sidon_vs_reverse_toys.py` (about 2.5 min).

Outputs are in the matching `.out` files. Dependencies: numpy and scipy (HiGHS LP).

**7.1 Exact (rational) block checks.** `verify_block_system.out`.
- $\lfloor T\rfloor$ is certified from rational enclosures of $\ln2$.
- $\min_kp_k^2\ge1/2$ holds for every tested $L\in\{4,6,\dots,20,24,30,40\}$. The smallest value is $0.8386$
  ($L=40$); for example $\min_kp_k^2=55/64$ at $L=8$.
- $\max|S_k|\le\lfloor T\rfloor+1$.
- For $L\le14$ the Gram matrix has off-diagonal entries exactly $0$ and diagonal exactly $p_k^2$.

**7.2 Ratio in Theorem A** ($m=2^L$, $x_{R,k}=p_ke_R$). The Rademacher side is NUMERICAL (exact enumeration of one
block, float for the max over $m$ blocks).

| $L$ | $\varphi$ side | cap $\lfloor T\rfloor+1$ | Rademacher side | ratio | ratio$/\sqrt L$ | proven |
|---|---|---|---|---|---|---|
| 8 | 5.000 | 5 | 7.613 | 1.523 | 0.538 | 0.1677 |
| 12 | 6.000 | 6 | 11.501 | 1.917 | 0.553 | 0.1677 |
| 16 | 7.000 | 7 | 15.414 | 2.202 | 0.551 | 0.1677 |
| 20 | 8.000 | 8 | 19.367 | 2.421 | 0.541 | 0.1677 |

**7.3 $\psi_2$ norms** ($m=1$, real coefficients). Values are $1.23$-$1.55$ against the proven $2.3094$.
- Lemma P sanity check: symmetric three-point laws with $\mathbb Ee^{Y^2}\le2$ give
  $\max\log\mathbb Ee^{\lambda Y}/(\lambda^2/2)=0.682\le1$.
- The exact check $\binom{2k}k\ge2^k$ passes for $k\le2000$.

**7.4 Prop D mixture.** The ratio is $1.17$-$1.53$ for $L=10$-$20$ ($0.33$-$0.37\sqrt L$). The script uses
$\delta=B/A$ with the computed Rademacher side $A$, whereas the proof uses the lower bound $A_*$.

**7.5 Theorem B kernel feasibility** (`verify_upper_kernel.out`).
- At $K=16\sqrt L$ the kernel is feasible for all prefixes, $L\le20$, with $\min Q(v=1)\ge0.8457$.
- The minimal feasible $K^*/\sqrt L$ is $0.50$-$0.71$ (all prefixes, $L\le20$).
- With the constant prefix only, the ratio is $0.58$-$0.65$ up to $L=4096$.
- In 9 of 10 cases the worst prefix is the constant one.

**7.6 Exact LP reverse constants of toys** (Lemma R LP over all $\varepsilon$ and atoms; HiGHS).
`lp_exact_reverse.out` and `sidon_vs_reverse_toys.out`:

| $(L,T,m)$ | $n$ | $K$ (LP) | $K_+$ (LP) | Riesz kernel | Theorem A test | $1/p_L^{2m}$ (Lemma ST) | $\kappa_{\mathbb R}$ |
|---|---|---|---|---|---|---|---|
| (3,1,1) | 3 | 1.70711 | 1.70711 | 1.93185 | 0.902 | 2.000 | 1.70711 |
| (5,1,1) | 5 | 2.41421 | 2.41421 | 3.05896 | 0.845 | 4.000 | 2.20711 |
| (6,4,1) | 6 | 1.06455 | 1.06455 | 1.55167 | 1.000 | 1.0667 | 1.38730 |
| (7,2,1) | 7 | 1.43647 | - | - | - | 1.7778 | 2.07735 |
| (8,3,1) | 8 | 1.21600 | - | - | - | 1.3333 | 1.90072 |
| (3,1,2) | 6 | 1.70711 | 1.70711 | 1.93185 | 1.009 | 4.000 | 1.70711 |
| (4,1,2) | 8 | 1.70711 | 1.70711 | 1.93185 | 1.040 | 4.000 | 1.70711 |

These toys use small thresholds. With the threshold $\theta\sqrt L$, small $L$ have almost no stopping, which is why
the LP toys use $T$ as listed.
- For $m=2$ (copies without block signs), $\kappa_{\mathbb R}$ equals that of one block, by the odd symmetry
  $\omega\mapsto-\omega$.
- The toys confirm Lemma ST: $K\le1/p_L^{2m}$ in all cases.
- They show $K<\kappa_{\mathbb R}$ is possible.
- They also show $K(\Phi^{\oplus2})=K(\Phi)$ for these toys: growth needs about $2^L$ copies, not 2.

---------------------------------------------------------------------------------------------------------------------

## 8. Auditor: check these three steps first

1. **Theorem A, the class membership (Lemmas A1(b), A2, A3).**
   - $p_k^2\ge1/2$ from the maximal Azuma bound $2e^{-T^2/(2(k-1))}$ with $\theta^2=2\ln4$.
   - The conditional-cosh MGF bound $\mathbb Ee^{\lambda\sum a\varphi}\le e^{\lambda^2|a|^2}$ along the lexicographic
     filtration. This needs $v_{R,k}$ to be predictable and the blocks to be independent.
   - The Gaussian-trick constants $4/\sqrt3$ and $\sqrt{128/15}$; the complex case relies on the endpoint-convexity
     step in (T2).
2. **Theorem A, the two sides (Lemmas A1(c), A4, A5 and the arithmetic).**
   - The deterministic cap $|S^R_L|\le\lfloor T\rfloor+1$ (frozen walk, integer steps).
   - The choice $x_{R,k}=p_ke_R$, which makes the $\varphi$ side exactly $\max_R|S^R_L|$.
   - The all-plus event with probability $1-(1-2^{-L})^m\ge1-1/e$ for $m\ge2^L$, and $\sum p_k\ge L/\sqrt2$.
   - $c_A=(1-e^{-1})/(\sqrt2(\theta+1))=0.167714$.
   - Corollary A': $L=\lfloor\frac12\log_2n\rfloor$, $m=\lfloor n/L\rfloor\ge2^L$, and padding by independent signs.
3. **Prop A / Cor A1, the qualitative route.**
   - Orthogonality across copies through the block signs $\rho_R$; BL's thm:CE functions need not be centered.
   - Lemma P: $\mathbb EY^{2k}\le k!s^{2k}$ and $\binom{2k}k\ge2^k$, giving $C_0=\sqrt{8/3},\sqrt{64/15},4/\sqrt3$,
     uniform in $m$.
   - The all-patterns argument giving $(1-(1-2^{-L})^m)\kappa_{\mathbb R}$, and the fact that thm:CE's bad
     coefficients are real.

Next in priority: Theorem B's induction (Step 3: drift $\le\sqrt L/4$, interval length 2,
$2e^{-(\theta-1/4)^2/2}=0.7348<3/4$, $c_i\le1/(4\sqrt L)$), and Lemma ST's conditioning step.

---------------------------------------------------------------------------------------------------------------------

## 9. Claim ledger

| claim | statement | tag |
|---|---|---|
| Thm A | $\Phi_{L,m}$ ($m\ge2^L$): OS, $\Vert\cdot\Vert_\infty\le\sqrt2$, $\psi_2$ $2.3094$ / $2.9212$, ratio $\ge0.167714\sqrt L$ in $\ell_\infty^m$ | PROVED (pending audit) |
| Cor A' | $K_n(2.93,\sqrt2)\ge\max(1,0.0838\sqrt{\log_2n})\ge0.1007\sqrt{\ln n}$ for all $n\ge2$ | PROVED (pending audit) |
| Lemma P | symmetric $Y$ with $\Vert Y\Vert_{\psi_2}\le s$ $\Rightarrow$ $\mathbb Ee^{\lambda Y}\le e^{\lambda^2s^2/2}$ | PROVED (pending audit) |
| Prop A | copies: OS, bound $M$, $\psi_2$ $\times\{1.633,2.066,2.309\}$; $K\ge(1-(1-2^{-L})^m)\kappa_{\mathbb R}$ | PROVED (pending audit) |
| Cor A1 | $\sup_nK_n(2.066\,C_{BL},7)=\infty$ (from thm:CE): negative answer to literal 10.3 | PROVED (pending audit) |
| Prop D | Sidon (constant 1) bounded $\psi_2$ OS with $K\ge0.0838\sqrt L$ | PROVED (pending audit) |
| Lemma ST | stopped walk: $K\le p_L^{-2}$; $m$ blocks: $K\le p_L^{-2m}$ | PROVED (pending audit) |
| Lemma R | Lévy/Hahn-Banach: extremal space $\ell_\infty^{2^n}$, kernel certificate | PROVED (standard) |
| Prop S | Hilbert space and $L^p$ ($p\le2$): $K\le\sqrt2C^2$ | PROVED (pending audit) |
| Prop E | $\ell_\infty^m$: $K\le2C^2\sqrt{\ln2m}$ (real), $4C^2\sqrt{\ln 2m}$ (complex); sharp order | PROVED (pending audit) |
| Cor U | $K_n(C,M)\le\min(M\sqrt n,2C^2\sqrt{(n+1)\ln2})$; $\dim d$: $4C^2\sqrt{d\ln5+\ln2}$ | PROVED (pending audit) |
| Thm B | $K(\Phi_{L,m})\le16\sqrt L$ for all $m$; with Thm A, $\Theta(\sqrt{\log n})$ on the family | PROVED (pending audit) |
| Lemma C | real MDS with $\vert d\vert\le M$ and conditional variance $\ge\sigma^2$: $K\le M/\sigma^2$ | PROVED (pending audit) |
| Prop Ch | bounded orthonormal chaos: $K\ge N^{1/4}/\sqrt2$; $\psi_2\ge0.849N^{1/4}$ | PROVED (pending audit) |
| Lemma F | flat-pattern concentration bound | PROVED (cites BL thm:RS and Talagrand's convex concentration) |
| Remark 3.4 | doubly stochastic positive kernel $\Rightarrow K\ge\kappa_{\mathbb R}$; not for general positive kernels | PROVED + NUMERICAL counterexample (6,4) |
| Conj K | $K_n(C,M)\asymp\sqrt{\log n}$ | CONJECTURE |
| ML-K | $\sqrt{\log n}$-lossy minoration of $\varphi$-processes over super-polynomial $T$ (= upper half of Conj K) | OPEN (smallest missing lemma) |
| Prop V | Literal $\Rightarrow$ V1 $\Rightarrow$ V2; V2($\mathcal C$) $\Rightarrow\otimes^2$ and $\psi_2\otimes$RS Sidon; V2($\mathcal D$) $\Rightarrow$ RS $\Rightarrow\otimes^3$; V2($\mathcal{RS}$) $\Rightarrow$ RS $\Rightarrow\otimes^2$ | PROVED (implications); V1/V2 OPEN |
| ML-V | V1($\mathcal C$) for $\Phi_{L,m}$ with $\beta$ independent of $L$; reduced (via Elton) to a contraction step for $\varphi$-averages on $\ell_1$-subsets | OPEN (smallest missing lemma); reduction PROVED |
| (F1)-(F3) | Pisier MRL facts: Thm 1.7, Rem 2.5 + Prop 2.3, Thm 1.10 / Cor 1.12 | LITERATURE (hypotheses checked) |
| Route W | V2($\mathcal C$) through tensor powers to RS $\Rightarrow\otimes^3$ (tensor powers of a Sidon OS need not be $\psi_2$) | FAILED |
| Novelty | no prior statement of reverse domination failing for bounded orthonormal $\psi_2$ systems | searched (Sec. 6); Astashkin's book chapter NOT READ |
| Numerics | Sec. 7 tables | NUMERICAL (7.1 exact) |
