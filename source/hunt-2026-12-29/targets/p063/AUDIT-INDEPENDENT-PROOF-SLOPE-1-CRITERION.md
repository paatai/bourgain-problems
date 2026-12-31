*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is `INDEPENDENT-PROOF-SLOPE-1-CRITERION.md`. Its remarks F1 to F7 are carried out in the published version by a word or a line each. F1 is added there as a remark; the countable exceptional set in the proof of Lemma 3 was kept. Line numbers refer to the audited file (two less than in the published text). sha256 of the original report: 641fe38bd8e199aa9a2ee540b1d0601e7a37f4cff9f93e5fc1fcf8d2e763ac3c.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

# Audit of the independent proof of the criterion (G) (P063, slope 1)

**Object.** The first version of `INDEPENDENT-PROOF-SLOPE-1-CRITERION.md`, 20602 bytes, sha256 `d4e475f0516f1cffbd79b15f24c408eb42c7a405805d80004998a26e96962023` (checked before and after copying). Line numbers below are lines of that file.

**Not opened.** Other texts on this problem, this repository, reports of other agents, Bourgain's paper. No gap was filled from another text. Derivations of my own are marked "own".

**Auditor.** AI agent, 30 December 2026.

## 1. Verdict

**The whole text: VALID.** Every line was re-derived. I found no gap, no wrong mathematical statement, no constant used before it is chosen, and no hidden dependence of $`\delta`$ on $`S`$. The findings in Section 5 are optional or editorial. None of them touches the proof.

| Item | Lines | Verdict |
|---|---|---|
| Setting; comments after the Theorem | 5-23 | VALID |
| 2.1 Borel reduction | 29 | VALID |
| 2.2, inequality (1) | 31-35 | VALID |
| 2.3, bounds (2), (3), (4), continuity in $`x`$ | 37-49 | VALID |
| 2.4, identities (5), (6), (7) | 51-69 | VALID |
| 2.5, (8) and Lemma 1 (all four implications) | 71-87 | VALID |
| Proposition 2, (9), and (K) ⟹ (G) | 91-103 | VALID |
| Lemma 3, (10) | 107-129 | VALID |
| Lemma 4, (11) | 131-149 | VALID |
| Conclusion and Theorem | 17-21, 151 | VALID |
| Remark 1 (rational $`s`$) | 155 | VALID |
| Remark 2 (weights) | 156 | VALID |
| Remark 3 (second proof of the last sentence of the claim) | 157 | VALID (for the interval $`J_1`$; see F2) |
| Sections 6 and 7 (comments, limits) | 159-168 | correct, not stronger than what is proved |

What is confirmed: for $`\alpha\in C^1(ℝ)`$ and $`E`$ bounded, measurable, with $`\inf_E|\alpha'|>0`$, the statements (K), (G) and (G_fin) are equivalent. Here (G_fin) uses $`J_0=[-3-2R,3+2R]`$, where $`R`$ is any integer with $`|y|,|\alpha(y)|\le R`$ on $`E`$. Since (G) ⟹ (G for $`𝒮(I)`$) ⟹ (G_fin) for every bounded interval $`I\supset J_0`$, every such $`I`$ works as well.

## 2. Line-by-line check

**Setting (5-23).** $`J-J=(-3-2R,3+2R)\subset J_0`$. So $`A\in𝒮(J)`$ and rational $`w'\in J`$ give $`A-w'\in𝒮(J_0)`$. The version with open, closed or half-open intervals does lie between (G) and (G_fin). $`T(f_1+if_2,g_1+ig_2)`$ splits into four real terms, so the real and the complex reading of (K) are equivalent.

**2.1.** $`y-z+s\in E\setminus E_0`$ means $`y\in(E\setminus E_0)+z-s`$, as stated. The case $`|E|=0`$ is trivial.

**2.2.** Take $`r\le1`$ with $`|\alpha'(u)-\alpha'(v)|\le\kappa/2`$ for $`|u-v|\le r`$ on $`\{\mathrm{dist}(\cdot,\overline E)\le1\}`$. On an interval of length $`r`$ that meets $`\overline E`$ this gives $`|\alpha'|\ge\kappa/2`$. Then $`\int_{E\cap I_i}\varphi(x+\alpha(y))dy\le\int_{x+\alpha(I_i)}\varphi\,|\alpha'|^{-1}du\le\frac2\kappa\int\varphi`$. The constant depends on $`E,\alpha`$ only. $`\beta'`$ does not occur.

**2.3.**
- (2): Cauchy-Schwarz with $`\|1_Ef(x+\alpha(\cdot))\|_2\le C_0^{1/2}\|f\|_2`$ and $`\|1_Eg(x+\cdot)\|_2\le\|g\|_2`$, for every $`x`$.
- Continuity: (1) with $`\varphi(u)=|f(u)-f(u+x'-x)|^2`$.
- (3): $`\|T\|_2^2\le\|T\|_\infty\|T\|_1\le C_0^{1/2}|E|(\|f\|_2\|g\|_2)^2`$, and $`C_0\ge1`$.
- (4): $`\|T\|_\infty\le C_0\min`$, $`\|T\|_1\le|E|\min`$, product $`C_0|E|\min^2`$.

**2.4.**
- (5): $`y=w-x`$ gives $`x+\alpha(w-x)=w+\beta(w-x)`$.
- (6): with $`x=w-y`$, $`w+\beta(y)\in A`$ is $`\beta(y)+z\in A-w'`$, and $`w'-(x-s)=y-z+s`$.
- (7): the four terms are $`m_S(z,0)`$, $`-m_S(z,-s)`$, $`-m_S(z,s)`$, $`m_S(z,0)`$, because $`\int F_w(x-s)F_{w'}(x)dx=\int F_w(x)F_{w'}(x+s)dx=m_S(z,-s)`$.

**Lemma 1.**
- *(K) ⟹ $`\omega_0\to0`$.* $`(f,g)\mapsto(f(\cdot+a),g(\cdot+a))`$ is a bijection of the product of the unit balls, so the restrictions to $`[-1,0]`$ and $`[1,2]`$ are translates of the same set. A set in $`L^2[-1,2]`$ whose three restrictions are totally bounded is totally bounded. The net argument gives $`\limsup\omega_0\le2\varepsilon`$.
- *$`\omega_0\to0`$ ⟹ $`\omega\to0`$.* $`\|1_Jf(\cdot+n)\|_2=\|f1_{J+n}\|_2`$; homogeneity in $`f`$ and in $`g`$. $`J`$ is half-open of integer length $`3+2R`$, so every point lies in exactly $`3+2R`$ of the $`J+n`$.
- *$`\omega\to0`$ ⟹* $`\omega_0\to0`$ is trivial.
- *$`\omega_0\to0`$ ⟹ (K).* $`P_tF-F=\frac1t\int_0^tD_sF\,ds`$, Minkowski, sup bound (2), Lipschitz constant $`2C_0^{1/2}/t`$, Arzelà-Ascoli, total boundedness. Correct.

**Proposition 2.** $`\int F_z^S(x)dz=\int_E1_S(x+\alpha(y))dy`$ holds with $`y=z-x`$. $`|Z|<\infty`$ is proved before $`|Z|`$ is used as a norm and before the division. The Fubini majorant $`1_Z(z)|D_sF_0^S(x)|`$ has integral $`\le2|E||Z|`$. $`\int u(x)(F(x-s)-F(x))dx=\int(u(x+s)-u(x))F(x)dx`$, and $`(D_su)(x+s)=-D_{-s}u(x)`$. So only $`\omega(s)`$ enters. (9) follows.

**(K) ⟹ (G).** $`c^{-2}|E|\omega(s)^2|S|\le c|S|`$ as soon as $`|E|\omega(s)^2\le c^3`$.

**Lemma 3.**
- (i): (7) for $`w\in B`$, that is $`z\in B-w'`$. Each of the two terms is at most $`c|B|+|E|\cdot c|A|`$, since $`0\le m_S\le|E|`$.
- (ii): $`\{y\in E:w_0+\beta(y)\in\partial A\}`$ is a finite union of level sets $`\{\beta=a-w_0\}`$, each a null set for the chosen $`w_0`$. Domination by $`1_E`$; the constant $`4|B||E|^{1/2}`$ is right.
- (iii): the majorant $`|D_sF_w^A|`$ has $`x`$-integral $`\le2|E|`$, so Fubini applies on $`B\times B\timesℝ`$. The countable set is a null set for $`dw'`$.
- Case $`|B|\le c^{-1/2}|A|`$: $`2c|B|^2\le2c^{1/2}|A||B|`$ and $`2c|E||A||B|\le2|E|c^{1/2}|A||B|`$. Case $`|B|>c^{-1/2}|A|`$: $`4C_1^2|A|^2\le4C_1^2c^{1/2}|A||B|`$. $`C_2`$ covers both.

**Lemma 4.** $`\theta\le2C_1`$ by (4). Density of $`𝒟`$ with norm $`\le1`$ and (3) reduce to $`𝒟`$. Level sets lie in $`𝒮(J)`$ because $`J`$ has rational end points. (i): the coefficients $`t_l-t_{l-1}`$ have sum $`t_L\le1`$; 16 pairs. (ii): $`u_j^2=4\cdot2^{2j}|A_j|\le4\int_{A_j}|f|^2`$; both bounds are right. (iii): $`16\cdot4\cdot(2M+1)=64(2M+1)`$; $`32\cdot2^{-M}\cdot4=128\cdot2^{-M}`$ on each side.

**Conclusion.** Order of the limits: $`M`$ fixed, $`s\to0`$, then $`M\to\infty`$. Correct.

## 3. Delicate points, in eight groups

**(a)** (2), (3), (4) hold with the stated constants and (2) holds for every $`x`$. A null set lies in a Borel null set, and (1) makes its preimage in $`E`$ a null set for every $`x`$. $`F_w^A`$ is defined for the set $`A`$ and every $`w`$. If $`\beta`$ is constant or $`\beta_*(1_Edy)`$ is singular, nothing changes, because only $`\alpha'`$ enters (1)-(4).

**(b)** Signs, substitutions and both conditions "in $`E`$" are right. $`F^A_{w'}`$ is the translate by $`w'`$ of $`F_0^{A-w'}`$; this is why the base point $`0`$ in $`m_S`$ corresponds to $`S=A-w'`$.

**(c)** Compactness is used for the set itself; no linear span or convex hull occurs. $`|s|\le1`$ is used only so that $`x-s\in[-1,2]`$.

**(d)** $`\omega(s)`$ is a supremum over all $`f,g`$ in the unit balls, so $`\delta`$ depends on $`c,E,\alpha`$ only. For $`|S|=0`$, (9) correctly gives $`|Z|=0`$, although $`m_S(z,s)`$ may be non-zero for single $`z`$ (example: $`\alpha(y)=y+v`$, $`S=\{v\}`$, $`z=0`$).

**(e)** The passage to almost every $`w'`$ is right. An end point $`p\in B`$ is rational and covered by (i); $`q\notin B`$. Section 4.1 shows that the bound even holds for every $`w'\in B`$.

**(f)** All constants are right. The left side of (11) is $`\omega_0`$; the supremum in $`\theta`$ runs over $`𝒮(J)`$ only, and the norm there is that of $`L^2(ℝ)`$, which is what Lemma 3 bounds.

**(g) Does it prove too much? No.** Of $`\alpha`$ the proof uses only (1), and it proves only an equivalence. Cases (computations own; $`\mathrm{fr}(t)\in[0,1)`$ is the fractional part, $`e(t)=e^{2\pi it}`$):

1. *$`\alpha(y)=y+v`$ on $`E`$.* $`m_S(z,s)=1_S(v)1_S(v+z)\rho(z-s)`$ with $`\rho(t)=|E\cap(E+t)|`$, and $`|\rho(z-s)-\rho(z)|\le|E\triangle(E+s)|\to0`$. For small $`s`$ the exceptional set is empty for every $`S`$: (G) is true. (K) is true: $`T(f,g)=(f(\cdot+v)g)*1_{-E}`$ and $`\|D_sT(f,g)\|_2\le|E\triangle(E+s)|^{1/2}`$.
2. *$`\alpha(y)=ay`$, $`a\ne0,1`$, $`|E|>0`$.* (K) fails: $`e(\xi u)`$, $`e(-a\xi u)`$ give $`|E|e((1-a)\xi x)`$ on $`[0,1]`$. Let $`p=1/N`$, $`S_p=\{u\in[-3-2R,3+2R):\mathrm{fr}(u/p)<\frac12\}\in𝒮(J_0)`$, $`\psi(t)=|\frac12-\mathrm{fr}(t)|`$. By the Riemann-Lebesgue lemma, uniformly on the $`L^1`$-compact family $`1_{E\cap(E+h)}`$,

   $`\displaystyle m_{S_p}(z,s)=|E\cap(E+z-s)|\,\psi\bigl(\tfrac{az-(a-1)s}{p}\bigr)+o(1)\qquad(p\to0).`$

   For $`s=p/(2(a-1))`$, as $`\psi(t-\frac12)=\frac12-\psi(t)`$, the difference $`m_{S_p}(z,s)-m_{S_p}(z,0)`$ is $`|E\cap(E+z)|(\frac12-2\psi(az/p))+o(1)`$. Near $`z=0`$ its modulus is $`\ge|E|/8-o(1)`$ on half of all $`z`$. $`|S_p|`$ is bounded and $`s\to0`$, so (G_fin) fails, as it must.
3. *$`\alpha(y)=y^2`$, $`E=[\frac14,\frac13]`$.* If (K) is true, Proposition 2 excludes an obstacle. Direct check for $`S_p`$: with $`h=z-s`$, $`\beta(y-h)=\beta(y)-2hy+h^2+h`$. The Fourier terms $`(k,l)`$ of $`1_{S_p}\otimes1_{S_p}`$ with $`k+l=0`$, $`k\ne0`$ have a linear phase of slope $`2kh/p`$; those with $`k+l\ne0`$ have second derivative $`2(k+l)/p`$. So $`m_{S_p}(z,s)=\frac14|E\cap(E+z-s)|+O(p^{1/2}+p/|z-s|)`$, and the exceptional set has measure $`O(p/c)`$ for $`p`$ and $`|s|`$ small in terms of $`c`$. In case 2 the terms $`k+l=0`$ have constant phase; this is where the two cases differ, and the criterion sees it.
4. *Extra test, not linear: $`\alpha(y)=\log(1+e^y)`$.* $`e^{x+\alpha(y)}=e^x+e^{x+y}`$, so $`e(\lambda e^u)`$, $`e(-\lambda e^u)`$ give $`|E|e(\lambda e^x)`$ and (K) fails. For $`S=\{u\in J_0:\mathrm{fr}(\lambda e^u)<\frac12\}`$ the two phases in $`m_S`$ differ by $`\lambda(e^z-1)+\lambda(1-e^{-s})e^{z-y}`$, which moves by order 1 when $`s\sim1/\lambda`$. So (G) fails too (confirmed numerically).

**(h)** Remark 2 and Remark 3 are right as they stand.

*Remark 2 in detail (own).* Let $`E_\tau=\{\tau\ne0\}`$. $`C_0`$ in (1) for $`E_\tau`$ gets the factor $`\|\tau\|_\infty`$. $`C_1`$ becomes $`C_1^\tau=(C_0\|\tau\|_\infty\|\tau\|_1)^{1/2}`$, with $`|T(1_A,1_B)|`$ in (4). In Proposition 2, $`\int|m_S(z,\sigma)|dz\le C_0\|\tau\|_\infty\|\tau\|_1|S|`$, and $`|E|`$ in (9) becomes $`\|\tau\|_2^2`$. In (i), $`\Phi(w')\le2c|B|+4c\|\tau\|_2^2|A|`$, so $`C_2`$ becomes $`2+4\|\tau\|_2^2+4(C_1^\tau)^2`$. In (ii) use the level sets of $`\beta`$ on $`E_\tau`$ and domination by $`|\tau|`$. "Real" is needed for (7) and for the sign function, and it is assumed.

*Remark 3 in detail.* $`|z|\le2R+1`$ and the other localisation bounds hold. The union-of-intervals algebra and the finite measure $`|\cdot|+\nu`$ give $`S_n`$. The $`L^1(dz)`$ bound splits as $`(F_z^S-F_z^{S_n})F_0^S+F_z^{S_n}(F_0^S-F_0^{S_n})`$ and (1) gives both terms. If $`|m_S(z,s)-m_S(z,0)|>c`$, then either the difference for $`S_n`$ is $`>c/2`$, or the sum of the two errors is. Correct.

*Remark 1.* $`0\le F_z^S\le1`$ gives the uniform bound; the inequality $`>c`$ is strict, so Fatou applies; rational $`s_n`$ with $`|s_n|\le|s|`$ exist. Correct.

## 4. Second derivations (own)

**4.1 Lemma 3, passage to every $`w'`$, without an exceptional set.** Let $`w_0\in B`$ be arbitrary.

(a) $`A`$ is a finite union of intervals $`[p,q)`$, so $`1_A`$ is right-continuous at every real point. $`B`$ is also such a union, so there are rational $`w_n\in B`$ with $`w_n\ge w_0`$, $`w_n\to w_0`$. Then $`G_{w_n}(y)\to G_{w_0}(y)`$ for *every* $`y\in E`$, atoms or not. By dominated convergence and continuity of translations $`F^A_{w_n}\to F^A_{w_0}`$ in $`L^2`$, so $`\Phi(w_0)=\lim\Phi(w_n)\le2c(|B|+|E||A|)`$.

(b) A proof with sets instead of functions. Let $`S=A-w_0=\bigcup_i[a_i,b_i)`$ and choose rationals $`a_i^k\uparrow a_i`$, $`b_i^k\uparrow b_i`$. For large $`k`$, $`S_k=\bigcup_i[a_i^k,b_i^k)\in𝒮(J_0)`$, because $`a_i\ge-1-R-w_0>-3-2R`$. $`S\triangle S_k\subset\bigcup_i([a_i^k,a_i)\cup[b_i^k,b_i))`$, which decreases to $`\emptyset`$. So $`|S\triangle S_k|+\nu(S\triangle S_k)\to0`$ for the finite measure $`\nu=\beta_*(1_Edy)`$. By the $`L^1(dz)`$ bound of Remark 3 and (G_fin) for $`S_k`$,
```math
\int_{B-w_0}|m_S(z,\sigma)-m_S(z,0)|\,dz\le\limsup_k\bigl(c|B|+c|E||S_k|\bigr)=c|B|+c|E||A|\qquad(\sigma=\pm s).
```
This is the bound of (i) for every real $`w_0\in B`$.

**4.2 Lemma 4 by a continuous layer cake.** Let $`f,g\in𝒟`$ be non-negative with norms $`\le1`$, $`A_t=\{f>t\}`$, $`B_r=\{g>r\}`$. These are empty or in $`𝒮(J)`$. $`D_sT(f,g)=\int_0^\infty\!\int_0^\infty D_sT(1_{A_t},1_{B_r})dt\,dr`$ is a finite sum, so
```math
\|D_sT(f,g)\|_2\le\iint\min\bigl(\theta|A_t|^{1/2}|B_r|^{1/2},\,2C_1|A_t|,\,2C_1|B_r|\bigr)dt\,dr .
```
We have $`\int_0^\infty t|A_t|dt=\frac12\|f\|_2^2\le\frac12`$, and the same for $`g`$. Let $`K\ge1`$. On $`r<t/K`$ use $`2C_1|A_t|`$: contribution $`\le C_1/K`$. On $`t<r/K`$: $`\le C_1/K`$. On the rest put $`r=te^\lambda`$, $`|\lambda|\le\log K`$; for each $`\lambda`$ Cauchy-Schwarz in $`t`$ gives $`\int|A_t|^{1/2}|B_{te^\lambda}|^{1/2}te^\lambda dt\le\frac12`$, so the contribution is $`\le\theta\log K`$. For complex $`f,g`$ the four parts satisfy $`\sum_i\|f_i\|_2\le2\|f\|_2`$. Hence
```math
\omega_0(s)\le4\,\theta(s)\log K+8C_1/K\qquad(K\ge1).
```
With $`K=2^M`$ this implies (11).

**4.3 Proposition 2 by the adjoint.** Let $`U_Sg=T(1_S,g)`$. By (5), (6) and Fubini $`(U_S^*h)(z)=\int F_z^S(x)h(x)dx`$, so $`m_S(\cdot,s)-m_S(\cdot,0)=U_S^*D_sF_0^S=(D_{-s}U_S)^*F_0^S`$. Hence $`\int|m_S(z,s)-m_S(z,0)|^2dz\le\omega(s)^2|S||E|`$, and Chebyshev gives (9). The finiteness of $`|Z|`$ is not needed.

Together, 4.3, Remark 3 with F2, Lemma 3 (i) and (iii) for all real $`w'`$ (now $`S=A-w'`$ is just a Borel set), 4.2 and Lemma 1 form a second complete proof of the Theorem. It avoids the division by $`|Z|`$, the exceptional set in Lemma 3 (ii) and the dyadic sum.

## 5. Findings (none affects validity)

- **F1. Lemma 3 (ii), line 119. Optional.** The exceptional countable set is not needed if $`w_n\ge w_0`$ is chosen. Text: "As $`A`$ and $`B`$ are finite unions of intervals $`[p,q)`$, $`1_A`$ is right-continuous and there are rational $`w_n\in B`$, $`w_n\ge w_0`$, $`w_n\to w_0`$; so $`G_{w_n}\to G_{w_0}`$ everywhere on $`E`$."
- **F2. Remark 3, line 157. Cosmetic.** $`J_1\supset[-3-2R,3+2R)`$ when $`|E|>0`$, so the hypothesis of the remark is formally stronger than (G_fin) of the Theorem. The remark proves the last sentence of the claim for the interval $`J_1`$. One line gives it for $`J_0`$: $`\beta(y)+z=\alpha(y)-y'+s`$, so $`|\beta(y)+z|\le2R+1`$, and $`J_1`$ may be replaced by $`[-3-2R,3+2R)`$. Also, $`S_n`$ may be empty; then the inequality for $`S_n`$ is trivial.
- **F3. Lines 3 and 157. Editorial.** The text quotes a sentence "Moreover ..." that it does not contain. Write "(G_fin) ⟹ (G)".
- **F4. Lines 13, 21, 168. Reading of the claim.** The fixed interval depends on $`(\alpha,E)`$ through $`R`$. The text says so. It cannot be an arbitrary bounded interval: for $`\alpha(y)=2y`$, $`E=[0,\frac12]`$, $`I=[5,6]`$ we have $`m_S\equiv0`$ for all $`S\subset I`$, but (K) fails.
- **F5. Line 37. Cosmetic.** (1) is stated for Borel $`\varphi`$; say "Borel null sets (every null set lies in one)".
- **F6. Line 3. Cosmetic.** The list of textbook facts omits dominated convergence, Fatou and Chebyshev, and the approximation of Borel sets by an algebra.
- **F7. Line 156. Cosmetic.** For $`\tau`$ of variable sign, (4) must be read with $`|T(1_A,1_B)|`$ (see (h)).

## 6. Tests (evidence, not proof)

Scripts are in `checks/criterion-independent-proof-audit/`. No test contradicted the text.

- `testA_discrete.py`, exact, $`ℤ`$ with counting measure, 1500 random instances: (1)-(7), every link of the chain in Proposition 2, the Gram matrix chain of Lemma 3; the overlap number $`3+2R`$ for $`R\le5`$.
- `testB_continuum.py`, exact rational arithmetic, piecewise affine $`\beta`$ with atoms: (5)-(7) in 20000 instances. At 12938 exceptional base points $`a-v`$, $`w'\mapsto F^A_{w'}`$ was continuous from the right and discontinuous from the left each time. So the exceptional set in (ii) is real for two-sided limits, and F1 is right.
- `testC_criterion.py`, `testF_square_case.py`, floating point: largest measure of the exceptional set divided by $`|E|`$, threshold $`0.1|E|`$, over a grid of $`s\in(0,2p]`$.

| Case | $`p=0.01`$ | $`p=0.001`$ | $`p=0.0001`$ |
|---|---|---|---|
| $`\alpha=2y`$, $`S`$ periodic in $`u`$ | 0.96 | 0.96 | 0.96 |
| $`\alpha=\log(1+e^y)`$, $`S`$ periodic in $`e^u`$ | 0.93 | 0.96 | not run |
| $`\alpha=y^2`$ on $`[\frac14,\frac13]`$, $`S`$ periodic in $`u`$ | 0.79 | 0.085 | 0.008 |
| the same, $`S`$ periodic in $`e^u`$ | 1.01 | 0.11 | 0.012 |

- `testD_remarks_lemma4.py`: constant $`\beta`$, the localisation in F2, weights, the $`L^1`$ bound of Remark 3 (exact, 3000 instances each); Lemma 4 on a six-point window with $`\theta`$ over all pairs of subsets (300 instances, floating point).
- `testE_lemma3_chain.py`: the inequality before the case distinction in Lemma 3 (4000 instances) and (10) (3806 instances), exact.
- `testG_layercake.py`: the scalar inequality in 4.2, 4000 random profiles; largest ratio 0.95.

## 7. Not checked

- That (K) holds for $`y^2`$ on $`[\frac14,\frac13]`$ was given to me as a known fact. It is used only in the plausibility test (g), never in the audited proof.
- The statements on independence, on literature and on the author's own 400 test cases (lines 170-174) cannot be checked from the text. They are not part of the proof.
- Whether the criterion is new was not examined.
