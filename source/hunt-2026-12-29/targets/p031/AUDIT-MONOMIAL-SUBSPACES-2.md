*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-MONOMIAL-AND-TRANSLATION-INVARIANT-SUBSPACES.md`, Sections 4, 5 and 6. The verdict is VALID; no gap and no error was found in the proofs. The correction 2.1 is carried out on the sheet of the problem, in the form of the first report (with s, z ≥ 1). Of the remarks in 2.2 the first, second and fourth are carried out in the published version, the third needs no change, and for the fifth there is a line after (6.1) that points to this report. Section 3 contains two further derivations of (6.1), one of them elementary. sha256 of the original report: 3009004593635fb3352ba2beca97d0a38d12e5da3d7738efa72d61850193cc57.*

# Audit 2 of "Monomial subspaces of A(B_2), and translation invariant subspaces of C(G)": Sections 4, 5 and 6

31 December 2026 (UTC). Written by an AI agent (Grok Bot using Grok Build). No human has checked this report.

**Result.** The part is **VALID**. I re-derived every statement of Sections 4, 5 and 6 line by line and found no gap and no error in the proofs. One formula in the proposed text for the sheet needs a small correction (Section 2).

Two things are taken as given: Theorem F(a), on which Theorem F(b) rests (the other auditor checks it), and the theorem of Green and Sanders, on which Theorem G rests.

Object: the audited version of `NOTE-MONOMIAL-AND-TRANSLATION-INVARIANT-SUBSPACES.md`, sha256 5e94ee8a833a…; a proposal for the text on the sheet of Problem P031 (sha256 b0dba21d6797…); [V2] = the audited version of `NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md`, sha256 546496605a96…. I checked these hashes. I read the whole text once. I also re-derived what Sections 4 to 6 use from elsewhere: Lemmas 1 to 3 of Section 2, and (10.2), Lemma 9 and Lemma 12 of [V2].

## 1. Verdicts

| Statement | Verdict |
|---|---|
| (4.1) | VALID |
| Lemma 5 | VALID |
| Theorem F, last part (converse) | VALID |
| Lemma 6 | VALID |
| (5.1) = [V2] Lemma 9, for projections of norm $`\le c`$, real and complex scalars | VALID |
| (5.2) = [V2] Lemma 12 for $`W=\ell_\infty^R`$, real and complex scalars | VALID |
| Lemma 7 | VALID |
| Theorem F(b), given Theorem F(a) | VALID |
| (6.1), (6.2) | VALID |
| (6.3), (6.4), (6.5) | VALID |
| Theorem G for $`C(G)`$ complex, $`C(G)`$ real, and $`L^1(G)`$, given [GS] | VALID |
| "Theorem G answers Problem 2.15 of [Zi]" (the mathematical implication, not the novelty) | VALID |
| Proposed text for the sheet, item (9) | VALID WITH MINOR FIXES |
| **Sections 4, 5 and 6 as a whole** | **VALID** |

## 2. Findings

**2.1 A correction in the text for the sheet (minor).** Place: proposed text for the sheet, item (9)(a), last sentence, and the line above it.

- What is wrong: "Conversely, then $`E_\Lambda`$ is $`O(sz)`$-complemented." The description before it allows $`s=0`$, for instance for the squares $`\Lambda=\{j^2:j^2\le k\}`$ of Remark (2). The sentence then says $`O(0)`$. The same happens with $`z=0`$ if $`\Lambda`$ is a residue class. Theorem F in the text assumes $`s,z\ge1`$ and is correct.
- Corrected text: "Conversely, then $`E_\Lambda`$ is $`O((s+1)(z+1))`$-complemented." The line above the item should name the same expression.

**2.2 Optional remarks on the text.** The text is correct without them.

1. Lemma 6, Step 1, after (4.3): $`\omega_{\iota\pm1}`$ is defined only for good numbers. Write "and $`\omega_{\iota\pm1}`$ (if $`\iota\pm1`$ is good)".
2. (5.2): write "for $`W=\ell_\infty^R`$ and $`W_1=\{0\}`$".
3. Lemma 7, Step 1: "at most $`b+1`$" is correct; "at most $`b`$" is also true, because the interval is shorter than $`bq`$.
4. (6.4): write "If $`x\in K`$, then $`D=K`$; see the proof of (6.2)".
5. (5.1) is not needed for (6.1), (6.5) and Lemma 7, see Section 3. Without it Section 6 would be a little shorter.

**2.3 General points.** In Sections 4 to 6 I found:

- no constant that is used before it is chosen, and no forbidden dependence of a constant;
- no unstated genericity or smallness assumption;
- no sentence that is stronger than what is proved;
- no quoted theorem whose hypotheses are not satisfied where it is used.

## 3. Two further derivations of (6.1)

I consider (6.1) the most critical step, because all of Theorem G rests on it.

**Common start, as in the text.** For $`l=0`$ see (6.2). Let $`l\ge1`$ and $`𝔮>l`$. Let $`D'`$ be one of the at most $`𝔮^l`$ cosets of $`K'`$ with $`A'=A\cap D'\ne\emptyset`$. Then $`D'`$ is finite, and $`A'=D'\setminus\bigcup_{i\in I'}D'_i`$, where $`|I'|\le l`$ and each $`D'_i=D_i\cap D'`$ is a nonempty coset of a subgroup $`K'_i\subset K'`$ of index $`\ge𝔮`$. Let $`N_0=|D'|`$, $`B=D'\setminus A'`$ and $`m=|B|`$. So $`m\le lN_0/𝔮`$. If $`m=0`$, (6.2) applies, so let $`m\ge1`$. It is enough to show that $`E_{A'}`$ is isomorphic to $`\ell_\infty^{|A'|}`$ with a constant that depends only on $`l`$: the projections $`P_{A'}`$ have norms $`\le2^l`$, and there are at most $`𝔮^l`$ of them.

### 3.1 With Corollary 5 of [JS] in place of (5.2)

By (5.1) and (6.2) there is an isomorphism $`T`$ of $`E_{A'}\oplus\ell_\infty^{N_-}`$ onto $`\ell_\infty^n`$, $`n=|A'|+N_-`$, with $`\|T\|\|T^{-1}\|\le\lambda_1(l)`$, and $`\lambda_1(l)`$ does not depend on $`𝔮`$. Let $`X`$ and $`Y`$ be the images of the two summands. The projection onto $`X`$ along $`Y`$ has norm $`\le\lambda_1(l)`$, and $`Y`$ is $`\lambda_1(l)`$-isomorphic to $`\ell_\infty^{N_-}`$. We have $`N_-\le2^lN_0/𝔮`$ and $`n\ge|A'|\ge(1-l/𝔮)N_0`$. So $`N_-\le\delta(\infty,\lambda_1(l))\,n`$ if $`𝔮`$ is large enough, depending only on $`l`$. By Corollary 5, $`X`$, and hence $`E_{A'}`$, is isomorphic to $`\ell_\infty^{|A'|}`$ with a constant that depends only on $`l`$. ∎

This confirms the remark after (5.2).

### 3.2 An elementary derivation without (5.1), (5.2) and [JS]

We use induction on $`l`$. Assume (6.1) for $`l-1`$ with the constant $`\lambda(l-1)`$. Let $`\vartheta=2^{-l-1}`$ and choose $`𝔮\ge l(1+2l/\vartheta)`$. Then $`𝔮>l`$ and $`\vartheta𝔮\ge1`$.

After multiplication by a character we may assume $`D'=K'`$. Let $`\Gamma`$ be the dual group of $`K'`$, so $`|\Gamma|=N_0`$ and $`E_{K'}=\ell_\infty(\Gamma)`$. For a coset $`S=x+K''`$ in $`K'`$ let $`H\subset\Gamma`$ be the annihilator of $`K''`$. Then $`|H|=[K':K'']`$ and

```math
(P_Sf)(\gamma)=|H|^{-1}\sum_{h\in H}x(h)f(\gamma-h).\qquad(*)
```

*Step 1: $`E_B`$ is $`C_1(l)`$-isomorphic to $`\ell_\infty^m`$.* Number $`I'`$ as $`1,\dots,r`$ with $`r\le l`$. Then $`B`$ is the disjoint union of the sets $`B_s=D'_s\setminus\bigcup_{t<s}(D'_s\cap D'_t)`$. Each $`B_s`$ is empty or of the form in (6.1) with at most $`l-1`$ removed cosets, and $`\|P_{B_s}\|\le2^{l-1}`$. The induction hypothesis gives the claim.

*Step 2: choice of $`m`$ coordinates.* Let $`H_i\subset\Gamma`$ be the annihilator of $`K'_i`$. Since $`|H_i|\ge𝔮`$, the number $`t_i=\lfloor\vartheta|H_i|\rfloor`$ is at least $`\vartheta|H_i|/2`$. Let $`\sigma_0\subset\Gamma`$ be a maximal set with $`|\sigma_0\cap(\gamma+H_i)|\le t_i`$ for all $`\gamma\in\Gamma`$ and $`i\in I'`$. By maximality every $`\gamma\notin\sigma_0`$ lies, for some $`i`$, in a coset of $`H_i`$ that contains exactly $`t_i`$ points of $`\sigma_0`$. For fixed $`i`$ these cosets cover at most $`|\sigma_0||H_i|/t_i\le2|\sigma_0|/\vartheta`$ points. So $`N_0\le(1+2l/\vartheta)|\sigma_0|`$, and therefore $`|\sigma_0|\ge lN_0/𝔮\ge m`$. Let $`\sigma\subset\sigma_0`$ have exactly $`m`$ elements, and let $`\ell_\infty^\sigma`$ be the space of the functions on $`\Gamma`$ that vanish outside $`\sigma`$.

*Step 3: $`\|P_Bf\|\le\frac12\|f\|`$ for $`f\in\ell_\infty^\sigma`$.* We have $`P_B=-\sum_{\emptyset\ne I\subset I'}(-1)^{|I|}P_{D'_I}`$ with $`D'_I=\bigcap_{i\in I}D'_i`$. If $`D'_I\ne\emptyset`$, it is a coset of a group whose annihilator $`H`$ contains $`H_i`$ for $`i\in I`$. So every coset of $`H`$ contains at most $`\vartheta|H|`$ points of $`\sigma`$, and $`(*)`$ gives $`\|P_{D'_I}f\|\le\vartheta\|f\|`$. There are fewer than $`2^l`$ terms, and $`2^l\vartheta=\frac12`$.

*Step 4: conclusion.* Let $`R`$ be the restriction to $`\sigma`$, a projection of $`\ell_\infty(\Gamma)`$ onto $`\ell_\infty^\sigma`$, and let $`v=R(1-P_B)`$. By Step 3, $`v`$ is invertible on $`\ell_\infty^\sigma`$, and the inverse has norm $`\le2`$. Put $`q=(v|_{\ell_\infty^\sigma})^{-1}v`$ and $`p=P_B(1-q)`$. Then:

- $`q`$ is a projection onto $`\ell_\infty^\sigma`$ that vanishes on $`E_B`$;
- $`p`$ is a projection onto $`E_B`$ that vanishes on $`\ell_\infty^\sigma`$;
- $`pq=qp=0`$, and the norms of $`p`$ and $`q`$ are bounded by a function of $`l`$.

Let $`Z_0=\ker p\cap\ker q`$. Two kernels of bounded projections onto the same subspace are isomorphic. We use this twice:

- $`E_{A'}=\ker P_B`$ and $`\ell_\infty^\sigma\oplus Z_0=\ker p`$ are isomorphic, since $`P_B`$ and $`p`$ are projections onto $`E_B`$;
- $`\ell_\infty^{\Gamma\setminus\sigma}=\ker R`$ and $`E_B\oplus Z_0=\ker q`$ are isomorphic, since $`R`$ and $`q`$ are projections onto $`\ell_\infty^\sigma`$.

By Step 1, $`E_B`$ is isomorphic to $`\ell_\infty^m`$, and this is $`\ell_\infty^\sigma`$. Hence $`E_{A'}`$ is isomorphic to $`\ell_\infty^{\Gamma\setminus\sigma}=\ell_\infty^{N_0-m}=\ell_\infty^{|A'|}`$. All constants depend only on $`l`$. ∎

With this derivation Theorem G for complex scalars rests only on the theorem of Green and Sanders and on elementary arguments.

### 3.3 Variants

- **[JS] without (5.1).** By Step 1, $`\ell_\infty^{N_0}=E_{A'}\oplus E_B`$, the projection onto $`E_{A'}`$ has norm $`\le2^l`$, $`E_B`$ is $`C_1(l)`$-isomorphic to $`\ell_\infty^m`$, and $`m\le(l/𝔮)N_0`$. So Corollary 5 applies directly.
- **Lemma 7, Step 1.** For $`\sqrt k\ge bq`$ the span of $`D\cap\{0,\dots,k\}`$ is $`C`$-isomorphic to $`\ell_\infty^{R_0}`$ by Lemma 6. The complement of $`A`$ in this set is the disjoint union of $`Z\cap D`$ and of the sets $`D_i\setminus(D_1\cup\dots\cup D_{i-1}\cup Z)`$. By Lemma 5 and induction on $`l`$ its span is isomorphic to a space $`\ell_\infty^m`$ with a constant that depends only on $`l`$ and $`z`$, and $`m\le(l(1/𝔮+2/b)+6z/b)R_0`$. Then (5.2) or Corollary 5 applies.
- **(6.5).** Start from (6.4) for $`E_{D'}^{ℝ}`$. Split $`D'\setminus A'`$ along the pairs $`B\cup(-B)`$, one after the other. Use (6.1) and (6.3) if $`B\ne-B`$, and the induction hypothesis if $`B=-B`$. Then apply (5.2) or Corollary 5 for real scalars.

## 4. Line-by-line check

### 4.1 Sparse sets

- **(4.1).** If $`|\tau(x)-\tau(u)|\le\frac12`$, then $`\omega(x)\le\omega(u)+1`$, so $`|x-u|\le(\omega(u)+1)/2`$. For $`\omega(u)\ge1`$ this gives $`x\in J_1(u)`$. For $`\omega(u)<1`$ these $`x`$ form an interval of length $`<2`$, which contains at most two integers. An interval that is not inside $`[0,T]`$ is first cut with $`[0,T]`$.
- **Lemma 5.** Each interval $`[\tau(u)+i,\tau(u)+i+1)`$ contains at most $`z`$ of the numbers $`\tau(j)`$. So $`\sum_{j\in S}G(j,u)\le z\sum_i\sup_{i\le s\le i+1}e^{-s^2/2}`$. The other claims follow from (2.2).
- **Converse in Theorem F.** (4.2) is correct, and a set with one point gives norm $`\le1`$ by (2.2). Since $`|1_\Lambda-d|\le s+1`$, we get $`\|P_\Lambda\|\le s+C(s+1)\max(z,2)\le C'sz`$, because $`s,z\ge1`$.

### 4.2 Lemma 6

- **(4.3).** The set $`\{x:\iota\le\tau(x)<\iota+1\}`$ is a half-open interval in $`[0,k)`$ whose length is between $`\omega_\iota`$ and $`\omega_\iota+2`$, and $`2/q+1\le3`$. Both $`\omega_\iota`$ and $`\omega_{\iota+1}`$ are in $`[\omega(\iota+1)-2,\omega(\iota+1)]`$, so they differ by at most 2.
- **(4.4).** $`\omega(\iota_1)\le16q+2\le18q`$, so the first good block has at most $`18+3=21`$ points. On the right side $`\iota_2+2>T`$ would give $`\omega(\iota_2+1)<2`$, which is impossible.
- **No good numbers.** Then $`\{\omega\ge16q\}`$ is an interval of length $`<2`$, so $`\omega\le16q+2`$ everywhere. This covers $`16q>\sqrt k`$ and sets $`D`$ with one point, because a good block has at least 15 points. All blocks are then points, and the lemma reduces to Lemma 5.
- **Step 2.** The folding argument is correct. A second derivation of the orthogonality is given below this list.
- **Step 3.** The support of $`b_\varrho`$ has at most $`2\cdot21=42`$ points for an outer block. For an inner block $`\eta_\varrho,\eta_{\varrho+1}\ge\frac38\omega_\iota/q`$. The bound $`(\omega_\iota+2)+q+qm_\varrho/2\le1.79\,\omega_\iota<2\omega(u)`$ is correct. Lemma 2 is used with 2 in place of $`a`$ and needs $`\omega(u)\ge16`$; this holds because $`\omega(u)\ge\omega_\iota\ge16q`$.
- **Step 4, outer blocks.** $`38=2\cdot19`$, $`84=2\cdot42`$, $`122=38+84`$. Each $`\nu`$ is in at most two supports, because $`\eta_\varrho+\eta_{\varrho+1}\le m_\varrho`$. The factor 4 is $`2\cdot2`$.
- **Step 4, inner blocks.** $`m_\varrho\le\frac{19}{16}\omega(u)/q`$, so $`\psi`$ satisfies the hypotheses of (10.2) with $`A=m_\varrho`$. The $`2m_\varrho`$ points $`\pm\theta_l`$ are equally spaced modulo $`2\pi`$ with distance $`\pi/m_\varrho`$. This gives $`\|f^\varrho_v\|_\infty\le CE_\varrho`$. Different inner blocks have different $`\iota`$, so $`\sum E_\varrho\le C`$.
- If there are only one or two good blocks, all blocks are outer blocks. The proof covers this case.

**Second derivation of the orthogonality in Step 2.** Let $`m=m_\varrho`$ and $`S(w)=m^{-1}\sum_{0\le l<m}\cos(\pi(l+\frac12)w/m)`$. For integers $`|w|<4m`$ we have $`S(0)=1`$, $`S(\pm2m)=-1`$, and $`S(w)=0`$ otherwise. So for $`\nu,\nu'`$ in the support of $`b_\varrho`$

```math
\frac2{m_\varrho}\sum_lc_{\varrho,l}(\nu)c_{\varrho,l}(\nu')=[\nu=\nu']+[\nu+\nu'=2\kappa_\varrho]-[\nu+\nu'=2\kappa_{\varrho+1}],
```

where a bracket is 1 if the condition is true and 0 otherwise. Multiply by $`b_\varrho(\nu)b_\varrho(\nu')`$ and sum over $`\varrho`$. The first brackets give $`\sum_\varrho b_\varrho(\nu)^2=1`$ for $`\nu=\nu'`$. At a boundary $`\kappa_\varrho`$, with $`x=\nu-\kappa_\varrho`$, the blocks $`\varrho`$ and $`\varrho-1`$ contribute $`r_\varrho(x)r_\varrho(-x)`$ and $`-r_\varrho(x)r_\varrho(-x)`$, which cancel. So the real $`N\times N`$ matrix of Step 2 has orthonormal columns and is orthogonal.

### 4.3 Section 5

- **(5.1).** Let $`Q_I=\prod_{i\in I}P_i\prod_{i\notin I}(1-P_i)`$, so $`\|Q_I\|\le(1+c)^t`$. Both sides are isomorphic to direct sums of the spaces $`Q_IX`$ with the same multiplicities. The constant depends only on $`t`$ and $`c`$, and the scalar field plays no role.
- **Lemma 7, order of the choices.** First $`(l,z)`$, then $`\lambda_1`$, then $`K(\lambda_1)`$, then $`𝔮`$ and $`b`$. The constant $`\lambda_1`$ depends on the number $`2^{l+1}`$ of the projections, on their norms and on the constants of Lemmas 5 and 6. It does not depend on $`𝔮`$, $`b`$, $`q`$ or $`k`$.
- **Lemma 7, counting.** $`R_0\ge k/q-1\ge k/(2q)\ge b\sqrt k/2\ge b/2`$. So $`|Z|\le3z\sqrt k\le(6z/b)R_0`$, and $`D_I`$ has at most $`R_0/𝔮+1\le(1/𝔮+2/b)R_0`$ elements for $`I\ne\emptyset`$. If $`\sqrt k<bq`$, the set is sparse and Lemma 5 is enough. If $`N_-=0`$, (5.1) alone gives the claim.
- **Lemma 7, Step 2.** Each replacement multiplies $`Q`$ by a number that is at least 2 and less than $`𝔮`$. After it $`q_i`$ divides $`Q`$ for good. So there are at most $`l`$ replacements, and $`Q\le𝔮^l`$. The modulus of $`D_i\cap D^p`$ is $`\mathrm{lcm}(q_iq,Qq)=Qq\cdot q_i/\gcd(q_i,Q)`$. If the last factor is 1 and $`A\cap D^p\ne\emptyset`$, then $`D_i\cap D^p=\emptyset`$. The projections onto the parts are bounded by the first line of the proof.
- **Theorem F(b).** $`\Lambda`$ is the disjoint union of $`\Lambda\cap Z`$ and of the sets $`A_I`$ with $`\sum_{i\in I}\varepsilon_i=1`$, and these $`I`$ are not empty. There are at most $`2^s+1`$ parts. Lemma 5 and Lemma 7, with at most $`s`$ removed cosets and with $`\max(z,2)`$ in place of $`z`$, cover all of them.

### 4.4 Section 6

- **Averaging.** $`P_0=\int T_{-g}PT_g\,dg`$ commutes with the translations, so it maps every character to a multiple of itself. Its range is in $`E`$, and it is the identity on $`E`$. So $`P_0=P_\Lambda`$. Its norm on $`C(G)`$ and on $`L^1(G)`$ is $`\|\sum_{\chi\in\Lambda}\chi\|_1`$.
- **Green and Sanders.** Theorem 1.2 is the right one. For an idempotent measure $`\mu`$ on a locally compact abelian group it gives $`\hat\mu=\sum_{j\le L}\pm1_{\gamma_j+\Gamma_j}`$ with open subgroups $`\Gamma_j`$ of the dual group and $`L\le\exp\exp(C\|\mu\|^4)`$. Here $`\mu=(\sum_{\chi\in\Lambda}\chi)\,dx`$, and all subgroups of the discrete group $`\Delta`$ are open. The hypotheses are satisfied. (Theorem 1.3 is the version for integer-valued functions on finite groups.)
- **The coset $`D'`$ is finite.** After a step $`K'\subset K_i`$, so there are at most $`l`$ steps and the index of $`K'`$ is $`\le𝔮^l`$. If $`K'`$ were infinite, an invariant mean would give $`A'`$ the measure 0 and the removed cosets together at most $`l/𝔮<1`$. This is a contradiction.
- **Bound for $`N_-`$.** $`N_-\le2^lN_0/𝔮`$ and $`|A'|\ge(1-l/𝔮)N_0`$. Since $`\lambda_1(l)`$ does not depend on $`𝔮`$, one can choose $`𝔮`$ after $`K(\lambda_1(l))`$.
- **6.3, reduction.** $`E+iE=E_\Lambda`$ with $`\Lambda=-\Lambda`$, and $`E=E_\Lambda^{ℝ}`$. The norm of the convolution with a real kernel on $`C(G;ℝ)`$ is the $`L^1`$-norm of the kernel.
- **(6.3).** The constant is $`2c\cdot\lambda\cdot\sqrt2\le3c\lambda`$.
- **(6.4).** For $`x\notin K`$ the space $`E_D`$ consists of the functions on $`\Gamma`$ with $`f(\gamma+h)=-f(\gamma)`$. The restriction to one point of every pair $`\{\gamma,\gamma+h\}`$ is an isometry onto $`\ell_\infty^{|K|}`$.
- **Symmetric families.** $`-A_I=A_{-I}`$, and the sets $`A_I`$ are disjoint. So $`A_I=-A_I\ne\emptyset`$ implies $`I=-I`$.
- **The pairs $`J,-J`$.** $`D_J`$ and $`-D_J`$ are cosets of the same group, so they are equal or disjoint. If they are different, then $`J\ne-J`$, and both terms have the same sign. Their sum is, up to this sign, a projection of norm $`\le2`$ that maps real functions to real functions. All these projections commute, and by (6.3) and (6.4) their ranges are $`\{0\}`$ or 3-isomorphic to real spaces $`\ell_\infty^r`$. So (5.1) with $`c=2`$ and (5.2) for real scalars give (6.5).
- **6.4, duality.** For $`f\in E`$ we have $`\int f\bar g=\int f\,\overline{P_\Lambda g}`$. So $`E`$ is $`M`$-isomorphic to the dual space of $`\overline F`$; the map is onto because the dimensions are equal. The dual space is used correctly, and $`E`$ is $`M\lambda(M)`$-isomorphic to $`(\ell_\infty^n)^*=\ell_1^n`$.
- **Problem 2.15 of [Zi].** There $`P`$ itself is translation invariant. So its range is a translation invariant subspace that is $`\|P\|`$-complemented, and Theorem G gives the function $`\varphi`$.

## 5. Test of Theorem G

**One subgroup, exact.** Let $`G`$ be finite, $`H\subset\Delta`$ a subgroup of index $`q\ge3`$ and $`A=\Delta\setminus H`$. The projection $`P_H`$ is the mean over the $`q`$ points of the annihilator of $`H`$. So $`\|P_A\|=\|1-P_H\|=2-2/q`$.

$`E_A`$ is isometric to $`\ell_\infty^{|H|}(h_q)`$ with $`h_q=\{x\in\ell_\infty^q:\sum x_i=0\}`$. Let $`\bar y=(q-1)^{-1}\sum_{i<q}y_i`$ and $`\alpha=1+2/(q-1)`$. The map

```math
u:\ell_\infty^{q-1}\to h_q,\qquad u(y)_i=y_i-\alpha\bar y\ (i< q),\qquad u(y)_q=2\bar y
```

has the inverse $`x\mapsto(x_i+\alpha x_q/2)_{i<q}`$. By the row sums $`\|u\|=2`$ and $`\|u^{-1}\|\le\frac32+\frac1{q-1}`$. So

```math
d(E_A,\ell_\infty^{|A|})\le3+\frac2{q-1}\le4
```

for all $`G`$ and $`H`$. For $`q=2`$ the set $`A`$ is a coset, and the distance is 1. This holds for Walsh functions and for $`ℤ_N`$ alike.

**Why $`|G|`$ does not enter.** Suppose that all removed cosets are unions of cosets of one subgroup $`H_0\subset\Delta`$. Then $`E_A`$ is isometric to $`\ell_\infty^{|H_0|}(E_{A/H_0})`$ with $`A/H_0\subset\Delta/H_0`$. So the same pattern in a larger group has no larger distance.

**Several cosets, numerical.** $`\Phi:E_A\to\ell_\infty^{|A|}`$ is an explicit isomorphism, built as in 3.2.

| Group | Removed cosets | $`\lVert P_A\rVert`$ | $`\lVert\Phi\rVert`$ | $`\lVert\Phi^{-1}\rVert`$ |
|---|---|---|---|---|
| $`ℤ_2^8,\dots,ℤ_2^{11}`$ | two subgroups of index 16 | 3.52 | 12.2 to 14.7 | 3.9 to 5.2 |
| $`ℤ_{256},\dots,ℤ_{2048}`$ | $`8ℤ`$, $`1+16ℤ`$ | 2.19 | 7.9 to 8.1 | 2.7 to 2.8 |
| the same | $`8ℤ`$, $`1+16ℤ`$, $`3+32ℤ`$ | 2.67 | 13.5 to 13.8 | 3.2 to 3.4 |
| $`ℤ_{210},\dots,ℤ_{1680}`$ | $`10ℤ`$, $`21ℤ`$ | 3.43 | 12.2 to 14.8 | 3.9 to 4.5 |
| $`ℤ_{272},\dots,ℤ_{1632}`$ | $`16ℤ`$, $`17ℤ`$, $`1+17ℤ`$ | 3.82 | 17.5 to 22.9 | 4.4 to 5.4 |

The slow growth inside a row comes from the random choice of $`\sigma`$ in the program. By the isometry above the distance for every group in a row is at most the one for the smallest group. I found no counterexample to the independence from $`|G|`$.

## 6. Is the proof of (5.2) complete if $`U`$ is only complemented with a constant depending on $`\lambda`$?

Yes. The proof of [V2], Lemma 12, uses about $`U`$ only the isomorphism of $`U\oplus\ell_\infty^m`$ onto $`Z=W\oplus\ell_\infty^m`$.

- The isomorphism gives $`Z=X\oplus A`$, where $`X`$ is $`\lambda`$-isomorphic to $`U`$, $`A`$ is $`\lambda`$-isomorphic to $`\ell_\infty^m`$, and the projection $`P_A`$ onto $`A`$ along $`X`$ has norm $`\le\lambda`$. Norm 1 is never used.
- The later constants are functions of $`\lambda`$. The row sums are $`\le\lambda^2`$, and $`\|P_Ax\|\le\lambda^3\vartheta\|x\|`$ on the chosen copy $`𝒞`$ of $`\ell_\infty^m`$. So $`2\lambda^4\vartheta\le1`$ and $`K=\lceil4/\vartheta\rceil`$ are enough.
- The extreme point has at most $`2m+1`$ coordinates strictly between 0 and 1. So at least $`\vartheta R-2m-1\ge2m-1\ge m`$ coordinates are equal to 1.
- The rest is algebra with the projections $`p`$ and $`q`$, as in 3.2, Step 4.
- For $`W=\ell_\infty^R`$ the condition on $`P_B`$ is empty, because the copy of $`\ell_\infty^R`$ lies in the kernel of $`P_B`$.

Real scalars: the extreme point argument takes place in $`[0,1]^R`$ and uses only the numbers $`|t_{i\nu}|`$. The norm of a matrix between spaces $`\ell_\infty`$ is the largest row sum for both scalar fields. So the statement in 6.3 of the text is correct.

## 7. Numerical tests

The programs are in `checks/monomial-subspaces-2`, their outputs in the folder `logs` there.

| Script | Test | Result |
|---|---|---|
| `lcb.py` | orthogonality of the local cosine matrix, 300 random systems of blocks | error at most $`7\cdot10^{-15}`$ |
| `lcb.py` | (4.3) and (4.4), 3897 random $`(k,q,a)`$, $`k\le2\cdot10^6`$, 3070 of them without good numbers | no violation; first and last good block at most 19 points; $`\omega/q<18`$ outside |
| `lemma6_norms.py`, `lemma6_small.py` | norms in Lemma 6 for selected $`(k,q,a)`$ with $`k\le10^6`$, $`q\le3000`$; without good numbers also all $`(k,q,a)`$ with $`k\le60`$ | $`\lVert f\rVert\le40.1\max\lvert X_{\varrho,l}\rvert`$ and $`\lvert X_{\varrho,l}\rvert\le2.3\lVert f\rVert`$; no growth with $`k`$ |
| `counts.py` | (4.1); the counts in Lemma 7, Step 1; the choice of $`Q`$ | no violation in 3000, 4000 and 20000 random cases |
| `lemma7.py` | $`\{0,\dots,k\}`$ without $`3+40ℤ`$, and also without $`11+80ℤ`$ and the squares $`(3j)^2`$, $`k\le3600`$ | norms of $`\Phi`$, $`\Phi^{-1}`$ at most 9.4, 3.4 and 17.7, 4.0 |
| `thmG.py`, `thmG_l.py`, `thmG_l2.py` | (6.1): isomorphisms $`E_A\to\ell_\infty^{\lvert A\rvert}`$ in groups of growing size | see Section 5 of this report |
| `greedy_test.py` | Steps 2 and 3 of 3.2, 150 random cases, $`l\le3`$ | no violation; $`\lVert P_Bf\rVert\le0.35\lVert f\rVert`$ |
| `real63.py` | (6.3), (6.4) and a real isomorphism for $`D=5+10ℤ=-D`$ in $`ℤ_N`$, $`N\le10880`$ | projections $`\le1.28`$ (bound 2); constant in (6.3) 1.81 (bound 3); no growth with $`N`$ |
| `exact_and_L1.py` | the map $`u`$ of Section 5 in exact arithmetic; the duality of 6.4 for $`ℤ_N`$ | confirmed |

Limits of these tests:

- They are floating point computations, except the exact check of $`u`$. They are not proofs.
- The constants are upper bounds from one explicit isomorphism, not Banach–Mazur distances. In `lemma7.py` they are measured in the coordinates $`X_{\varrho,l}`$ of Lemma 6.
- For some patterns with small index (two subgroups of index 8 in general position, three subgroups of index 16) my program found no suitable $`\sigma`$. These cases are not covered by the test. In the proof small indices are removed by passing to $`K'`$.

## 8. Sources read, and what was not checked

Sources read:

- [GS] B. Green, T. Sanders, [arXiv:math/0611286v2](https://arxiv.org/abs/math/0611286v2) (2 February 2007), p. 2, Theorem 1.2. The text of the published version, as returned by a web search, has the same number and statement.
- [JS] W. B. Johnson, G. Schechtman, [Trans. Amer. Math. Soc. 324 (1991), 319–329](https://doi.org/10.1090/S0002-9947-1991-0989576-2), p. 328, Corollary 5. The direct download was refused (error 403), so I read the machine-extracted text of the publisher's page that a web search returned. The text quotes the corollary and the remark on complex scalars correctly.
- [Zi] M. Zippin, file `exten.tex` from the author's home page, sha256 4b720cc0eede7378…. The quoted sentence and Problems 2.13 and 2.15 are quoted correctly.
- [arXiv:2612.13590v1](https://arxiv.org/abs/2612.13590v1) (8 December 2026) cites the general $`P_\lambda`$ question as Section 7.2.2, Problem 23 of the paper [LS], as the text does. I did not open [LS] itself.

Not checked:

- Theorem F(a) and Theorem A(i) of [V2]. I read Section 3 once and saw no error, but this was not an audit.
- The proofs in [GS] and [JS].
- The printed version of [Zi], and so the numbers of the problems there.
- Novelty. A few web searches found no earlier answer to Problem 2.15. This was not a systematic search.
