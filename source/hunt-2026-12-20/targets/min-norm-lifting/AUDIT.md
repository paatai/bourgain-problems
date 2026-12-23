# P026, minimum-norm lifting: hostile audit of CONSTRUCTOR.md

AI-generated audit, unrefereed, 22 December 2026.

- **Audited file:** `targets/min-norm-lifting/CONSTRUCTOR.md` (631 lines, 42,017 bytes), SHA-256
  `fe051de383304d0b68cb3e08baef342fc3cad0e1ef6b84404fd061ebc83e10ed`, with its scripts in `scripts/`.
- **Question:** `problems/p026-min-norm-lifting-l1-h10-preserve-rademacher-mean/problem.tex`.
- **My files:** this file and the folder `audit/` (scripts `a1` to `a11` with their outputs; downloads in `audit/refs/`,
  which git ignores). I changed nothing else, ran no git command, posted nothing, and did not open `BLIND.md`.

**Notation** (as in the claim). $T$ is the unit circle and $\int$ is the integral for normalized Lebesgue measure on $T$.
$H^1_0=\{f\in L^1(T):\hat f(k)=0\text{ for }k\le 0\}$, $q:L^1\to L^1/H^1_0$ is the quotient map, and $\sigma(x)$ is the
representative of $x\in L^1/H^1_0$ with the smallest $L^1$ norm. $\mathbb E$ is the average over independent uniform signs
$\varepsilon_k=\pm1$. $|\cdot|$ is the Euclidean norm on $\mathbb C^n$, and $\operatorname{dist}(z,\mathbb R_+^n)$ is the
Euclidean distance from $z$ to the cone of vectors with nonnegative coordinates. (*) is the inequality of Section 1 of the
claim:

$$\int|w|\ \le\ 8001\int|w+h|\qquad\text{for } w_j\ge0,\ w_j\in L^1,\ h_j\in H^1_0,\ j=1,\dots,n. \tag{*}$$

---------------------------------------------------------------------------------------------------------------

## 0. Result

**The proof is correct, and it answers Bourgain's question: yes, up to an absolute constant.** I read all proofs several
times, derived every formula of Section 2 again (by hand and in exact arithmetic), and tested the statements with programs
that do not use the constructor's formulas. I found no gap and no error in any statement or proof. One side remark outside
the proofs is false, and the literature section is incomplete (Section 7 below).

| Statement | Verdict | Was it known? |
|---|---|---|
| **Theorem 2**: $\int\lvert h\rvert\le 8000\int\operatorname{dist}(h,\mathbb R_+^n)$ for $h\in H^1_0(T;\mathbb C^n)$, constant independent of $n$ | **VALID** | not found in the literature |
| **Corollary 3**: minimal lifts have, up to the factor 8001, the smallest square function among all lifts | **VALID** | not found |
| **Theorem 4**: every finite sequence in $L^1/H^1_0$ has lifts whose square function is controlled by the Rademacher mean | **VALID** | **known**: Bourgain 1984 (p. 40, the same remark as the question); other proofs exist (Section 6.2) |
| **Theorem 1**: $\mathbb E\lVert\sum\varepsilon_k\sigma(x_k)\rVert_1\le C\,\mathbb E\lVert\sum\varepsilon_kx_k\rVert$ with an absolute constant $C$ | **VALID** | not found |

**The three most serious issues** (none of them touches a proof)

1. **Novelty is "not found", not "new".** The proof of Theorem 2 is short, and the theorem has an equivalent form in a
   well-studied language: if $e_k\ge0$ and $\sum_ke_k^2=1$ on $T$, then the Toeplitz operators satisfy
   $\sum_kT_{e_k}^2\ge c\,I$ on $H^2$ with $c>0$ independent of the number of functions (Section 5.2). I found neither form in
   the literature. But of one relevant paper of Bourgain (Israel J. Math. 77, 1992) I could read only the abstract, and the
   constructor's list misses the closest older inequality at its source (Bourgain 1983) and a shorter published proof of
   Theorem 4 (Bourgain and Davis 1986). Experts on Hardy spaces and on Toeplitz and Hankel operators should be asked before
   anybody writes "new" in public.
2. **Scope, and the place of the question.** The answer is for the average over signs and up to a constant. The constant 1
   is false (Section 0.4 of the claim). The version with the maximum over signs, as in Theorem 0.2 of the Acta paper, stays
   open for $\sigma$; the claim says so. The sheet gives a wrong location: the question is Remark (2) after Corollary 4.4,
   at the end of Section 4, p. 40, not at the end of Section 3.
3. **A false remark on the constant, and what the numerics can show.** Section 7 of the claim says that the constant in
   Theorem 2 seems to be below 2. It is at least 2 for every $n$, by the claim's own example 8.1. Moreover, for
   $n\le1.6\cdot10^7$ the inequality with the constant 8000 is trivially true, because $2\sqrt n$ also works. So all
   numerical tests, the constructor's and mine, only show whether the best constant grows with $n$ (it does not seem to).
   The bound for all $n$ rests on the proof alone. That proof is elementary, and I checked it exactly.

---------------------------------------------------------------------------------------------------------------

## 1. Claim as stated

**Theorem 1.** "There is an absolute constant $C$ such that for all $n$ and all $x_1,\dots,x_n$ in $L^1/H^1_0$
$$\mathbb E\Big\|\sum_k\varepsilon_k\sigma(x_k)\Big\|_{L^1}\le C\,\mathbb E\Big\|\sum_k\varepsilon_kx_k\Big\|_{L^1/H^1_0}."$$

**Theorem 2 (one-sided inequality).** For $n\ge1$ and $h=(h_1,\dots,h_n)$ with $h_j\in H^1_0$:
$\int|h|\,dt\le8000\int\operatorname{dist}(h(t),\mathbb R_+^n)\,dt$.

**Corollary 3.** Let $f_k=\sigma(x_k)$, and let $g_k\in L^1$ be any functions with $q(g_k)=x_k$. Then
$\int(\sum_k|f_k|^2)^{1/2}\le8001\int(\sum_k|g_k|^2)^{1/2}$.

**Theorem 4 (Bourgain).** There is an absolute constant $C_B$ such that all $x_1,\dots,x_n\in L^1/H^1_0$ have
representatives $g_k$ with $\int(\sum_k|g_k|^2)^{1/2}\le C_B\,\mathbb E\|\sum_k\varepsilon_kx_k\|$.

Structure of the proof: Theorem 2 gives (*); Lemma 1.1 and (*) give Corollary 3; Corollary 3 and Theorem 4 give Theorem 1.
Theorem 2 is proved with an explicit plurisubharmonic function on $\mathbb C^n$.

---------------------------------------------------------------------------------------------------------------

## 2. Does it answer the sheet's question?

**Yes.** I read the page images of pp. 2-6, 20-22, 36, 39 and 40 of the Acta paper.

### 2.1 Side by side

| Sheet | Source, p. 40, Remark (2) | Theorem 1 of the claim |
|---|---|---|
| "Does the minimum-norm lifting from $L^1/H^1_0$ preserve Rademacher means?" Quotation on the sheet: "Unfortunately this procedure does not provide a pointwise lifting, which we need to prove certain results. We don't know if minimum-norm lifting preserves the Rademacher means." | "(2) Assume $x_1,x_2,\dots,x_n$ a sequence in $L^1/H^1_0$. It follows from the results of section 2 that there exist functions $f_m\in L^1(\Pi)$ such that $q(f_m)=x_m$ and $\int\lVert\sum\varepsilon_mf_m\rVert_1d\varepsilon\le C\int\lVert\sum\varepsilon_mx_m\rVert d\varepsilon$. Unfortunately this procedure does not provide a pointwise lifting, which we need to prove certain results. We don't know if minimum-norm lifting preserves the Rademacher means." | $\int\lVert\sum\varepsilon_m\sigma(x_m)\rVert_1d\varepsilon\le C\int\lVert\sum\varepsilon_mx_m\rVert d\varepsilon$ with an absolute constant $C$, for all finite sequences. The reverse inequality holds with constant 1, because $q(\sigma(x_m))=x_m$ and $\lVert q\rVert=1$ |

The quotation on the sheet is exact. The **location on the sheet is wrong**: it says "end of §3". The remark stands after
Corollary 4.4, at the end of Section 4, on p. 40, directly before Section 5.

### 2.2 Definitions at the source

They agree with the claim. On p. 3, $H^1_0$ is the space of integrable $f$ with $\hat f(n)=\int f(\theta)e^{-in\theta}m(d\theta)=0$
for $n\le0$, where $m$ is normalized Haar measure on the circle. The duality $\langle f,\varphi\rangle=\int f\varphi\,dm$
identifies $H^\infty$ with the dual of $L^1/H^1_0$. "To each $x$ in $L^1/H^1_0$ corresponds a unique $f$ in $L^1$ such that
$q(f)=x$ and $\|f\|=\|x\|$. This fact defines the minimum norm lifting $\sigma$." The definition is repeated on p. 36.

### 2.3 What "preserves the Rademacher means" means

The Rademacher mean of a sequence is $\int\|\sum\varepsilon_mx_m\|d\varepsilon$; this is the quantity in the displayed formula
two lines before the question. A "pointwise lifting" is a rule that assigns to each vector its own lift, without regard to
the other vectors of the sequence. Three facts on the same pages fix the meaning "up to an absolute constant".

- The remark states the inequality for general lifts with a constant $C$.
- Corollary 4.4 (p. 39) compares exactly the means of $(\sigma(x_m))$ with those of $(x_m)$ in one special case: if
  $\int\|\sum\varepsilon_mc_m\sigma(x_m)\|_1d\varepsilon\ge\delta\sum|c_m|\|x_m\|$ for all $(c_m)$, then
  $\int\|\sum\varepsilon_mc_mx_m\|d\varepsilon\ge\delta_1\sum|c_m|\|x_m\|$, with some $\delta_1(\delta)>0$. The remark asks
  whether this holds without the special assumption. Theorem 1 contains the corollary, with $\delta_1=\delta/C$.
- With constant 1 the statement is false for a simple reason (Section 0.4 of the claim). For $x_1=q(1)$, $x_2=q(\bar z)$ the two
  means are $4/\pi$ and $5/4$. The value $5/4$ is exact: the function in the claim gives "$\le$", and the function
  $u=\frac{z+1/2}{1+z/2}\in H^\infty$ gives "$\ge$", since $\hat u(0)+\hat u(1)=\frac12+\frac34$. So $C\ge\frac{16}{5\pi}=1.0186$.

### 2.4 Other readings that I tried

1. *Lift the sums instead of the vectors.* Put $F_\varepsilon=\sigma(\sum_k\varepsilon_kx_k)$ and $f_m=\mathbb E[\varepsilon_mF_\varepsilon]$, which is
   a lift of $x_m$, and ask whether $\mathbb E\|\sum\varepsilon_mf_m\|_1\le C\,\mathbb E\|\sum\varepsilon_kx_k\|$. The word "pointwise"
   excludes this reading, but the claim settles it too. Apply Corollary 3 to the $2^n$ classes
   $2^{-n/2}\sum_k\varepsilon_kx_k$, with $2^{-n/2}\sum_k\varepsilon_kg_k$ as competing lifts, $g_k$ from Theorem 4. This gives
   $\int(\sum_m|f_m|^2)^{1/2}\le\int(\mathbb E|F_\varepsilon|^2)^{1/2}\le8001\int(\sum_k|g_k|^2)^{1/2}\le8001\,C_B\,\mathbb E\|\sum\varepsilon_kx_k\|$.
   (Numerical check in `a11`: both ratios stay below 1.25 for $n\le8$.)
2. *Functions with values in $L^1/H^1_0$*, lifted pointwise by $\sigma$. Integrate Theorem 1 over the parameter.
3. *The dual $A^*$ of the disc algebra* instead of $L^1/H^1_0$. This is Remark 6.2 of the claim; correct.
4. *Other moments* $(\mathbb E\|\cdot\|^p)^{1/p}$. Equivalent by Kahane's inequality; correct.
5. *Maximum over signs* instead of the average. This is a different statement (Theorem 0.2, p. 5, gives such lifts, but not
   $\sigma$). Theorem 1 does not answer it, and the claim says so in Section 7. It is not what the remark asks, because the
   remark is about means.

I found no reading of the sentence in the source that Theorem 1 leaves open.

---------------------------------------------------------------------------------------------------------------

## 3. Step-by-step check

"OK" means: I derived the step again and it is correct as written.

### Section 0 and Section 1: minimal lifts

1. **OK.** Duality $(L^1/H^1_0)^*=H^\infty$, homogeneity of $\sigma$, reverse inequality with constant 1.
2. **OK.** Lemma 1.1, existence of $u\in H^\infty$, $\|u\|_\infty\le1$, with $\int fu=\|f\|_1$: Hahn-Banach. Then
   $\operatorname{Re}(fu)\le|f|$ with equal integrals gives $fu=|f|$ a.e.
3. **OK.** $|f+k|\ge|u||f+k|=\big||f|+uk\big|$, and $uk\in H^1_0$ because $u\in H^\infty$ and $k\in H^1_0$. Only the existence of
   a minimal representative is used, not uniqueness.

### Section 2: the plurisubharmonic function

Here $z_j=r_je^{i\theta_j}$, $c_j=\cos\theta_j$, $m=\sum r_j^2$, $A=\sum r_j^2(1-c_j)$, $R=\operatorname{Re}\sum z_j^2$, $E=R+8A^2/m$,
$P_\delta=4000(A+\delta)^{1/2}-E^{1/2}$. $L_f(z;v)$ is the Levi form, $V=|v|^2$, $D=L_A(z;v)$, $\alpha=\partial A(v)$, $\beta=\partial m(v)$.

4. **OK.** Rules (2.1), (2.2), (2.3).
5. **OK.** (2.4): $\cos2\theta\ge1-4(1-\cos\theta)$, the difference being $2(1-\cos\theta)^2$. So $R\ge m-4A$ and
   $E-\frac m2\ge\frac8m(A-\frac m4)^2$. (The best constant in $E\ge cm$ is $3/5$, for equal angles with $\cos\theta=4/5$.
   The proof uses $1/2$.)
6. **OK.** Step 1: $\varphi_\zeta=r[e^{-i\theta}(1-\frac c2)-\frac12]$, $|\varphi_\zeta|^2=\frac{r^2}4(1-c)(5-3c)$,
   $\varphi_{\zeta\bar\zeta}=\frac{4-3c}4$.
7. **OK.** (2.6): $D=\sum a_j|v_j|^2$ with $\frac14\le a_j\le\frac74$, so $V\le4D$.
8. **OK, the decisive step.** (2.7): $|\alpha|^2\le D\sum|\varphi_\zeta(z_j)|^2/a_j$ (Cauchy-Schwarz with weights $a_j$);
   $\frac{5-3c}{4-3c}=2-\frac{3(1-c)}{4-3c}\le2-\frac37(1-c)$; and $A^2\le m\sum r_j^2(1-c_j)^2$ (Cauchy-Schwarz). Together
   $|\alpha|^2\le2AD(1-\frac{3A}{14m})$. All three inequalities go in the right direction. For one variable on the negative half axis
   there is equality, so the gain is real and not an artefact of rounding.
9. **OK.** (2.8): $L_{(A+\delta)^{1/2}}\ge\frac{3}{28}\frac{AD}{m(A+\delta)^{1/2}}\ge\frac{\sqrt3}{28}ADm^{-3/2}$. It uses $A\le2m$ and
   $\delta\le m$.
10. **OK.** Step 4: $L_{A^2/m}=\frac{2A}mD+\frac2m|\alpha-\frac Am\beta|^2-\frac{A^2}{m^2}V$. I checked this formula against exact
    second derivatives at 105 random rational points for $N=1,2,3$. The bound $42\,AD/m$ follows with $|\beta|^2\le mV$, $A\le2m$, $V\le4D$.
    The dropped term is $\le0$, which is the correct sign for an upper bound.
11. **OK.** (2.9): $L_{E^{1/2}}\le168\sqrt2\,ADm^{-3/2}$. The argument is also valid where $L_E<0$, because $L_E$ is first replaced by a
    nonnegative upper bound. $L_R=0$ because $R$ is the real part of a holomorphic function.
12. **OK.** Step 5: $4000\sqrt3/28=247.43\ldots>168\sqrt2=237.58\ldots$; exactly, $3000000/49>56448$. Every constant $\ge3840.8$ in place of
    4000 closes the same chain.
13. **OK, dimension.** No constant depends on $N$. Sums over $j$ occur only in the two Cauchy-Schwarz inequalities of item 8, in
    $|\beta|^2\le mV$, and in bounds that hold for each coordinate separately ($0\le1-c_j\le2$, $\frac14\le a_j\le\frac74$).
14. **OK.** Regularity: $\varphi$ is smooth off 0 and continuous at 0; $m>0$, $E\ge m/2>0$ and $A+\delta>0$ off the origin. On the cone
    itself $A=0$, and (2.8), (2.9) read $L_{(A+\delta)^{1/2}}\ge0$ and $L_{E^{1/2}}\le0$. Nothing is divided by $A$.
15. **OK.** The comments in 2.4, including the mean-zero vectors which show that no convex function can work (`a7`, part e).

### Section 3: proof of Theorem 2

16. **OK.** (3.1): $\varphi(\zeta)\le\operatorname{dist}(\zeta,\mathbb R_+)^2$ if $\cos\theta>0$, and $\varphi(\zeta)\le2|\zeta|^2=2\operatorname{dist}(\zeta,\mathbb R_+)^2$
    otherwise. Summation over $j$ gives $A^{1/2}\le\sqrt2\operatorname{dist}(z,\mathbb R_+^n)$.
17. **OK.** Components $h_j\equiv0$ contribute nothing to either side and are dropped. The case $h\equiv0$ is trivial.
18. **OK, auxiliary coordinate $s$.** $H=(h_1(r\cdot),\dots,h_n(r\cdot),s)$ has $m(H)\ge s^2\ge\delta$, so the hypothesis $\delta\le m$ of
    Proposition 2.1(b) holds at every point, and $H$ avoids the origin. The coordinate $s>0$ never vanishes and has $\varphi(s)=0$.
19. **OK, zeros.** For $1<r_1<1/r$ the functions $h_j(r\zeta)$ are holomorphic near the closed disc of radius $r_1$ and not
    identically 0. So the set $Z$ of all their zeros there is finite. Multiplicity plays no role, and zeros on $|\zeta|=1$ are included
    because $r_1>1$. At a point of $Z$ the comparison with $U-\eta\log(|\zeta-\zeta_0|/\rho)$ and the continuity of $u$ give the mean
    value inequality for every small circle. This is the standard removability argument, applied correctly.
20. **OK.** $u(0)=4000\sqrt\delta-s$, since $h_j(0)=0$ and at $(0,\dots,0,s)$ one has $A=0$, $m=R=E=s^2$.
21. **OK, order of limits.** For fixed $r$ the function $h_r$ is bounded. First $\delta\to0$ with $s$ fixed (allowed, since only
    $\delta\le s^2$ is needed), then $s\to0$. This gives $\int|h_r|\le4000\sqrt2\int A(h_r)^{1/2}\le8000\int\operatorname{dist}(h_r,\mathbb R_+^n)$.
    Then $r\to1$: $h_r\to h$ in $L^1$, because $h_j\in H^1$, and both functions of $h$ are 1-Lipschitz.

### Section 4: from Theorem 2 to minimal lifts

22. **OK.** (*): Theorem 2 for $-h$, with $\operatorname{dist}(-h,\mathbb R_+^n)\le|-h-w|=|w+h|$.
23. **OK, different multipliers.** Lemma 1.1 gives a separate $u_j$ for each coordinate. This is allowed because
    $|g_j|\ge|w_j+u_jk_j|$ holds for each $j$, each $u_jk_j$ is in $H^1_0$, and the Euclidean norm is increasing in the moduli of the
    coordinates. No common multiplier is needed anywhere.
24. **OK.** Measurability and integrability: all functions are finite sums, products and continuous functions of $L^1$ and
    $H^\infty$ functions, and $(\sum|g_k|^2)^{1/2}\le\sum|g_k|\in L^1$.

### Section 5: Theorem 4

25. **OK, the statement is in the source.** It is Remark (2) itself (quoted in 2.1), with $\int(\sum|g_k|^2)^{1/2}\le K\,\mathbb E\|\sum\varepsilon_kg_k\|_1$
    by Khinchin's inequality. So **Theorem 1 also follows with a citation only**, and the new part of the proof is Sections 1 to 4.
26. **OK, 5.1(ii).** I read Corollary 2.7 (p. 20), Proposition 2.9 with its proof (p. 21), Proposition 2.10(ii) and Corollary 2.11 (p. 22).
    The derivation in 5.1(ii) is correct, and it is a second route from the same paper.
27. **OK, 5.1(iii).** Pisier, arXiv math/9201228, Corollary with formula (4), for $p=4/3$, $\theta=1/2$.
28. **OK.** (5.1): duality between $L^1(\ell^2_n)/H^1_0(\ell^2_n)$ and $H^\infty(\ell^2_n)$.
29. **OK.** Lemma 5.1: the Gaussian averaging for exponents $(6/5,2)$, interpolation with $(6,6)$ to $(2,3)$, and duality to $(2,3/2)$.
    The arithmetic of the exponents is right, and the constant does not depend on the dimension $2^n$.
30. **OK.** Lemma 5.2: $\log L\in L^1$; $|g_dk_d|=|v_d|$; $\|g(t)\|_2^2=L$, $\|k(t)\|_3^3=L^{3/2}$; the truncation at
    $\lambda=\rho\tau^{-3/2}$; $P_+g=g$ because $g\in H^2$; products in the Smirnov class.
31. **OK.** Lemma 5.3: the splitting of $O_d^{1/2}$ is measurable (where $a_d=b_d=0$ also $h_d=0$). $I_d(0)=0$ keeps both parts in
    $H^1_0$. The constants $1+2R_0^2$ and $3R_0^2$ are right.
32. **OK.** Lemma 5.4: $K\le4\|\xi\|_{(1)}$, and $6+8R_0^2\le C_1$, $2+12R_0^2\le C_1$.
33. **OK.** Section 5.5: $\frac56=\frac12\cdot1+\frac12\cdot\frac23$, so $\|F\|_{1,6/5}\le C_1(MN)^{1/2}$. The functions $g_k=\mathbb E[\varepsilon_kF]$
    are lifts of $x_k$. $N$ is finite, so one may divide by $N^{1/2}$. If $M>0$ then $N\ge M>0$, and lifts within a factor 2 of $N$ exist.
34. **OK, complex scalars.** Khinchin's inequality for $p=6$ holds for complex coefficients with the real constant (apply it to real and
    imaginary parts, and Minkowski's inequality in $L^3$). For the lower bound in 5.1(i) any absolute constant is enough.

### Section 6 and later sections

35. **OK.** Proof of Theorem 1: $\mathbb E|\sum\varepsilon_kf_k(t)|\le(\sum|f_k(t)|^2)^{1/2}$ for every $t$, Fubini, Corollary 3 with the
    infimum over all lifts, Theorem 4. No inequality for vector-valued means is needed here.
36. **OK.** Corollary 6.1: Kahane's theorem (almost sure convergence is the same as convergence in mean) and Theorem 1 on blocks.
37. **OK.** Remark 6.2: in $A^*=L^1/H^1_0\oplus_1M_s$ the means are sums of the means of the two parts.
38. **ERROR in a side remark (not used).** Section 7: "Section 9 suggests that the constant in Theorem 2 is below 2". See Section 7, item 1.
39. **OK.** 8.1 (failure for signed $w$), 8.2 (failure for the $\ell^\infty$ norm, by a factor $\log n$), 8.3 (disjoint supports, from
    Theorem 4.1, p. 36). For 8.3 I found $\operatorname{Re}g_m\ge0.75$ on the $m$-th arc for all tested $n$ from 11 to 1024 (the claim says $\ge0.4$).

---------------------------------------------------------------------------------------------------------------

## 4. Computations rerun

### 4.1 The constructor's scripts

I ran all five scripts again from a copy (`/tmp/rerun`), with the same arguments. Every number in the recorded outputs came out
the same, with one exception: the best ratio in the $\ell^\infty$ control of `maximize_ratio.py` for $n=64$ is 3.400 instead of 3.396
in both seeds, which does not matter. With 40 digits `check_levi_highprec.py` gives meaningless finite differences; the claim says so.

### 4.2 My own checks of the proof

| Script | What it does | Result |
|---|---|---|
| `a1` | Exact symbolic check of Section 2, starting from the definitions in real coordinates | all identities hold; 105 exact rational points for the Levi form of $A^2/m$ and for (2.2), (2.3), no failure; the comparison of constants holds exactly |
| `a2` | Levi form of the complete $P_\delta$ by automatic differentiation of its definition, 60 digits, $v$ = lowest eigenvector; 3 seeds, 9 kinds of points, 150 points each | no violation (table below) |
| `a4` | The same for large $N$: positivity in all directions $v$ decided by an inertia test, $N\le1000$; direct minimisation for $N=1,2,3,5$ | no violation; agrees with `a2` to $10^{-8}$ |
| `a5` | Section 3 on 900 random analytic maps with prescribed zeros (multiple, common, on the unit circle, some $h_j\equiv0$); 92,491 comparisons of circle means | $u(0)$ exact; no mean decreased beyond rounding ($10^{-16}$ of the scale) |
| `a7` | Sections 0.4, 8.1, 8.2, 8.3, 2.4 | all confirmed |

The kinds of points in `a2` are: generic; near the cone; near the cone with equal angles; near coordinate planes; one small coordinate
with a bad angle; $A$ near $m/4$, where $E$ is smallest; near the negative cone; part on the cone and part negative; near the imaginary axis.

| Quantity (`a2`, minimum or maximum over all points and all $v$) | Found | Needed in the proof |
|---|---|---|
| $L_{P_\delta}/(ADm^{-3/2})$ | $\ge302.8$ | $\ge9.8$ |
| $L_{(A+\delta)^{1/2}}/(ADm^{-3/2})$ | $\ge0.0757$ | $\ge0.0618$ |
| $L_{E^{1/2}}/(ADm^{-3/2})$ | $\le24.0$ | $\le237.6$ |
| $E/m$ | $\ge0.600$ | $\ge0.5$ |
| smallest eigenvalue of the Levi form times $\lvert z\rvert$ | $\ge4.7\cdot10^{-4}$ | $\ge0$ |

In `a4` the first quantity is 302.86 near the negative cone, for $N=30$, 200 and 1000 alike, and at least 555 for all other kinds of
points. Direct minimisation also ends at 302.86, at a point of the negative half axis. So the smallest value does not decrease with $N$.

---------------------------------------------------------------------------------------------------------------

## 5. Attempts to break Theorem 2, Corollary 3 and Theorem 1

### 5.1 Numerical search

**What such a search can show.** For $n=1$ one has $\int|h|\le2\int\operatorname{dist}(h,\mathbb R_+)$. Applied to each coordinate this gives
Theorem 2 with the constant $2\sqrt n$; in the same way (*) holds with $\sqrt n$. A counterexample to a uniform bound must
therefore show growth in $n$. I looked for growth and found none.

| Lower bound found for the best constant in (*) | $n=1$ | 2 | 3 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|---|
| `a6`, on the circle | 1.000 | 1.288 | 1.358 | 1.410 | 1.467 | 1.491 | 1.492 | 1.503 |
| `a6`, scales in ratios up to $e^{20}$ | 1.000 | 1.414 | 1.458 | 1.502 | 1.536 | 1.550 | 1.559 | 1.556 |
| `a6`, scales in ratios up to $e^{80}$ | 1.000 | 1.400 | 1.456 | 1.487 | 1.516 | 1.525 | 1.528 | 1.533 |
| `a8`, direct ascent on (*) | 1.000 | 1.269 | | 1.398 | 1.475 | 1.499 | 1.517 | |

| Largest ratio $\int\lvert h\rvert/\int\operatorname{dist}(h,\mathbb R_+^n)$ found (Theorem 2) | $n=1$ | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|
| `a9`, polynomials of degree 64 | 1.569 | 1.609 | 1.636 | 1.654 | 1.662 | 1.664 |
| `a9`, polynomials of degree 512 | | | 1.781 | | 1.808 | |
| `a3`, scale-invariant model | 2.000 | 2.000 | 2.000 | 2.000 | 1.999 | 2.000 |

| Largest ratio of the two means in Theorem 1 found (`a10`) | $n=2$ | 3 | 4 | 6 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|---|
| computed from the definitions, nothing of the proof is used | 1.381 | 1.506 | 1.565 | 1.622 | 1.651 | 1.580 | 1.494 |

- `a9` starts from lacunary, nested, tree-like and clustered sets, from outer functions with prescribed modulus over several orders of
  magnitude, and from near-extremal functions of `a6`; then it climbs with a quasi-Newton method.
- `a8` also tests the reduction of Section 4: for minimal lifts $f_k=w_k\bar B_k$ ($B_k$ finite Blaschke products) the ratio was at most
  the ratio for $w_k$ in all 32 cases, as Lemma 1.1 requires.
- Controls with false statements. For the $\ell^\infty$ norm the ratio grows as it should (1.46, 1.90, 2.58, 3.34 for $n=4,16,64,256$ in `a7`,
  against 1.18, 1.30, 1.31, 1.31 for the $\ell^2$ norm and the same functions). For signed $w$ and $n=1$ `a6` finds 1.635 instead of 1.000; the
  true value is infinite, but the divergence is logarithmic (8.1) and the grid is small.
- *A mistake of mine, corrected.* The first versions of `a6` and `a8` multiplied analytic functions on a discrete circle, where high frequencies
  alias. They gave false "lower bounds" $\sqrt2,\sqrt3,1.80,\dots,2.22$ that grew with $n$. The disagreement between the primal and
  the dual program exposed this. Both were rewritten; the numbers above are true lower bounds up to rounding.

### 5.2 An equivalent form, and why `a6` is a complete test

For measurable $e:T\to\mathbb R_+^n$ with $|e|=1$ and $f$ in the scalar space $H^2$ let $T_ef=(P_+(e_kf))_k$ and $H_ef=(P_-(e_kf))_k$. Here $P_+$ is
the projection onto the frequencies $\ge0$ and $P_-=I-P_+$. Then $\|T_ef\|^2+\|H_ef\|^2=\|f\|^2$ and $\|T_ef\|^2=\langle\sum_kT_{e_k}^2f,f\rangle$.

- **If (*) holds with constant $K$, then $\|T_ef\|\ge K^{-1}\|f\|$ for all $e$ and $f$.** Take $w=|f|^2e$. By duality there is
  $u\in H^\infty(\ell^2_n)$, $|u|\le1$, with $\inf_h\int|w+h|=|\sum_k\int e_k\bar f\,fu_k|=|\sum_k\langle fu_k,P_+(e_kf)\rangle|\le\|f\|\,\|T_ef\|$,
  because $fu_k\in H^2$. The left side is at least $K^{-1}\int|w|=K^{-1}\|f\|^2$.
- **If $\|H_e\|\le\theta<1$ for all $e$, then (*) holds with $K=\frac{1+\theta}{1-\theta}$.** By the matrix Nehari theorem there is
  $v\in H^\infty(\ell^2_n)$ with $|e-v|\le\theta$ a.e. Write $w=|w|e$. Then $\int|w|=\int(w+h)\cdot v+\int w\cdot(e-v)\le(1+\theta)\int|w+h|+\theta\int|w|$.

Theorem 2 and (*) are equivalent up to constants: Theorem 2 implies (*) by Section 4 of the claim, and conversely, if $w(t)$ is the point of
the cone nearest to $h(t)$, then (*) for $w$ and $-h$ gives $\int|h|\le\int|w|+\int|h-w|\le(K+1)\int\operatorname{dist}(h,\mathbb R_+^n)$.

So, up to the value of the constant, Theorem 2 says: **if $e_k\ge0$ and $\sum_ke_k^2=1$ on $T$, then $\sum_kT_{e_k}^2\ge c\,I$ on $H^2$, with $c>0$
independent of the number of functions.** Equivalently, unit vector fields in the positive cone of $\ell^2$ have distance at most $\theta<1$ to
$H^\infty(\ell^2)$, uniformly. For $n=2$, taking for $e_1$ the indicator of an arc and $e_2=1-e_1$ gives the best constant $K=\sqrt2$ in (*).
I add this form only because experts may recognise it, and because it shows that a failure of (*) would be visible in `a6`.

A consequence in real terms, for the same reason. For $w_k\ge0$ let $\tilde w_k$ be the conjugate function. With
$h=-(w+i\tilde w-\int w)$ in (*) one gets
$$\int\Big(\sum_kw_k^2\Big)^{1/2}\le8001\Big[\Big(\sum_k\big(\textstyle\int w_k\big)^2\Big)^{1/2}+\int\Big(\sum_k\tilde w_k^2\Big)^{1/2}\Big].$$

### 5.3 Consistency with known negative results

| Known fact | Is there a conflict? |
|---|---|
| Real martingales: the analogue of Theorem 2 is false (2.4 of the claim) | No. The proof uses analyticity in (2.1) |
| Signed $w$: (*) is false already for $n=1$ (8.1) | No. If $\varphi(\zeta)$ is replaced by $(\operatorname{Im}\zeta)^2$, then $\lvert\alpha\rvert^2=2AD$ for $v=\operatorname{Im}z$, so the gain in (2.7) disappears exactly as it must |
| $\ell^\infty$ norm: (*) fails by a factor $\log n$ (8.2) | No. The proof uses the $\ell^2$ structure in both Cauchy-Schwarz inequalities |
| There is no bounded linear lifting: $H^1_0$ is not complemented in $L^1$ | No. $\sigma$ is not additive, and Theorem 1 gives no linear map |
| Best approximation in a translation-invariant subspace of $L^1(T)$ is continuous where it exists (Kahane 1974, (3.6)), but in a finite-dimensional model it is not even uniformly continuous (Kahane, (5.2)(iii)) | No. For $n=2$ Theorem 1 is trivial with constant 2, so it says nothing about $\lVert\sigma(x)-\sigma(y)\rVert$ for close $x$, $y$ |
| $L^1/H^1_0$ has no equivalent uniformly PL-convex norm (Davis, Garling and Tomczak-Jaegermann with a result of Pisier, as reported by Bourgain and Davis 1986, Section 3): good analytic martingales in $L^1/H^1_0$ cannot in general be lifted | No. Theorem 1 is about sums $\sum\varepsilon_kx_k$ with fixed vectors $x_k$, not about martingales whose increments depend on earlier variables |
| $L^1/H^1_0$ has cotype 2 (Bourgain) | Consistent: Theorem 1 implies it, since $L^1$ has cotype 2 |

---------------------------------------------------------------------------------------------------------------

## 6. Literature check

### 6.1 What I read, and how

- **Read at the place cited.** Bourgain, Acta Math. 152 (1984) (page images of the pages listed in Section 2).
  Bourgain, *Embedding $L^1$ in $L^1/H^1$*, Trans. AMS 278 (1983) 689-702, doi 10.1090/S0002-9947-1983-0701518-9.
  Bourgain and Davis, *Martingale transforms and complex uniform convexity*, Trans. AMS 294 (1986) 501-515.
  Pisier, Michigan Math. J. 39 (1992), arXiv math/9201228.
  Kislyakov, *Absolutely summing operators on the disc algebra*, Algebra i Analiz 3 (1991) no. 4, 1-77 (in Russian, scan with my OCR,
  https://www.mathnet.ru/eng/aa265), Section 4.2.
  Xu, *Some properties of the quotient space $L^1(T^d)/H^1(D^d)$*, Illinois J. Math. 1993, doi 10.1215/ijm/1255987060.
  Hollenbeck, Kalton and Verbitsky, Studia Math. 157 (2003), doi 10.4064/sm157-3-2, Theorem 2.3.
  Kahane, *Best approximation in $L^1(T)$*, Bull. AMS (1974), doi 10.1090/s0002-9904-1974-13518-4.
  Müller, arXiv 1209.3964, (1.35)-(1.37).
  Treil, *Lower bounds in the matrix corona theorem and the codimension one conjecture* (author's web page, 2002), Lemma 2.8.
  Baratchart, Nazarov and Peller, arXiv 0805.4366, distance formula for matrix functions.
  Osękowski and Yaroslavtsev, IMRN 2018 (*The Hilbert transform and orthogonal martingales in Banach spaces*), Section 3.
- **The two Handbook chapters that the constructor could not get** are available as preprints of the Erwin Schrödinger Institute: Gamelin and
  Kislyakov, *Uniform algebras as Banach spaces* (https://www.esi.ac.at/preprints/esi710.pdf), and Kislyakov, *Banach spaces and classical
  harmonic analysis* (https://www.esi.ac.at/preprints/esi711.pdf). I searched both texts and read the parts on $L^1/H^1_0$. They treat
  Bourgain's theorem and cotype 2. They contain nothing on $\sigma$, on lifts of Rademacher sums by $\sigma$, or on nonnegative functions.
- **Text search only, nothing relevant found.** Kislyakov and Xu (Trans. AMS 1994); Kislyakov (Studia Math. 159, 2003); Rutsky (arXiv 1811.10128);
  Haagerup and Pisier (Canad. J. Math. 1989); Pisier (arXiv math/9201229); Müller (arXiv 1009.3629, 1611.02653, and a preview of his book
  on Hardy martingales); Edgar, *Complex martingale convergence*; Osękowski's papers on sharp weak-type and one-sided bounds for the
  Hilbert transform; Kalaj et al. (arXiv 1912.08944); *Monotonicity and complex convexity in Banach lattices* (JMAA 2005); Kwapień and Pełczyński
  (Compositio Math. 33, 1976); Randrianantoanina (arXiv math/9501214); arXiv 2612.01294; arXiv 2609.31542 (AI-generated proofs by its own statement);
  Ghoussoub and Maurey, *Plurisubharmonic martingales and barriers* (Ann. Inst. Fourier 39, 1989).
- **Only abstracts or reviews.** Davis, Garling and Tomczak-Jaegermann (J. Funct. Anal. 1984; abstract and zbMATH review); Garling (Math. Proc. Cambridge Philos. Soc. 1988);
  Müller (Indiana 2012).
- **Full text not accessible.** Bourgain, *Some consequences of Pisier's approach to interpolation*, Israel J. Math. 77 (1992) 165-185, doi
  10.1007/BF02808016. I read only the abstract and the list of references. The abstract speaks of K-functionals, Hardy spaces on the ball and
  Grothendieck's theorem for $L^1(S)/H^1(B)$. It mentions neither minimal lifts nor Rademacher means.
- **Citation lists** (OpenAlex, titles and abstracts): 135 works citing the Acta paper, 58 citing Bourgain's Studia Math. 75 paper, 33 citing
  Bourgain and Davis. None answers the question.

### 6.2 The closest known results, and why none of them gives Theorem 2

| Source | What it gives | What is missing |
|---|---|---|
| Bourgain 1984, Theorem 4.1 and Corollary 4.4 (pp. 36, 39) | (*), even with the $\ell^\infty$ norm, when the functions $\lvert f_k\rvert$ have a fixed part of their mass on disjoint sets; Theorem 1 for Rademacher $\ell^1$-sequences | the constant depends on the degree of disjointness, and overlapping functions are not covered. **This is the closest result on $\sigma$** |
| Bourgain 1983, Proposition 10 and Corollary 11 | $\lVert h-\mathbb E_{\mathfrak G}h\rVert_1\ge c\lVert h\rVert_1$ for scalar Hardy martingales $h$, where $\mathfrak G$ is generated by signs; hence $\inf_h\lVert f-h\rVert_1\ge c'\lVert f\rVert_1$ for $\mathfrak G$-measurable $f$ | scalar; distance to a linear space of special functions; no positivity and no $\ell^2$. **Closest inequality in spirit.** Müller's (1.37), quoted by the constructor, is this inequality |
| Hollenbeck, Kalton and Verbitsky 2003, Theorem 2.3 | an integral inequality for all analytic polynomials holds if and only if there is a plurisubharmonic minorant | it explains the method but does not produce the function $P_\delta$, which is the new point |
| Bourgain and Davis 1986, proof of Theorem 2.1; Pisier 1992; Xu 1993 (polydiscs); Kislyakov 1991, Theorems 4.2.3 and 4.2.7 (for lacunary exponentials in place of signs) | Theorem 4, or a close variant | the lifts depend on the whole sequence; nothing on $\sigma$ |
| Treil 2002, Lemma 2.8; Baratchart, Nazarov and Peller | $\lVert H_e\rVert^2=1-\inf_{\lVert f\rVert=1}\lVert T_ef\rVert^2$, and $\lVert H_e\rVert$ is the distance of $e$ to $H^\infty$ | no estimate for nonnegative symbols |
| Osękowski and Yaroslavtsev 2018 | $\int\Psi(H f)\le c\int\Phi(f)$ for the Hilbert transform in Banach spaces, for nonnegative $\Phi,\Psi$ | the one-sided inequality of Theorem 2 is not of this form |
| Neuwirth and Newman 1967 (seen only as quoted, with proof, in L. De Castro's thesis, Univ. of South Florida 2013, Theorem 5.1) | a function in $H^{1/2}$ with nonnegative boundary values is constant | qualitative and scalar; Theorem 2 is a quantitative, dimension-free statement of the same kind for $H^1$ |

**Theorem 4 has a shorter published proof.** Bourgain and Davis, proof of Theorem 2.1: take $F_\varepsilon$ almost minimal for each sign vector $\varepsilon$,
$h=\mathbb E|F_\varepsilon|$, $\Phi$ outer with $|\Phi|=h+\lambda$, and lift by $\Phi^{1/2}P_{\le0}[\Phi^{-1/2}F_\varepsilon]$, where $P_{\le0}$ is the projection onto the
frequencies $\le0$. The only tool is the boundedness of the Riesz projection from $L^2(L^1)$ to $L^2(L^{1/2})$ (their Corollary 1.4). The proof gives
the estimate of Theorem 4 for the square function of these lifts.

**Conclusion.** None of these results states or implies Theorem 2, Corollary 3 or Theorem 1. I also searched for the two
other forms in Section 5.2 and found nothing. The correct wording is "we did not find it in the literature".

---------------------------------------------------------------------------------------------------------------

## 7. Corrections to the text of the claim

None of these concerns a statement or a proof.

1. **Section 7, second point of "Not settled": false remark.** Replace "(Section 9 suggests that the constant in Theorem 2 is below 2; the
   proof gives 8000)" by: "the best constant in Theorem 2 is at least 2 for every $n$, and equal to 2 for $n=1$; the proof gives 8000".
   Reason: for $h=i(P-1)-Q$ from 8.1 one has $\int|h|\ge\int|Q|$ and $\int\operatorname{dist}(h,\mathbb R_+)\le\int|P-1|+\int Q^+\le2+\frac12\int|Q|$,
   and $\int|Q|\to\infty$ as $\rho\to1$. The convergence is logarithmic: the ratio is 1.29 for $1-\rho=10^{-1}$, 1.73 for $10^{-8}$ and 1.98 for
   $10^{-128}$ (`a3`). This is why polynomials of moderate degree in 9.2 show only 1.57 to 1.75.
2. **Section 9: say what the tables are.** They contain values for examples, not estimates of best constants. The best constant in (*) is
   $\sqrt2$ for $n=2$, while 9.3 shows at most 1.106. Add that for $n\le64$ the inequalities with the constants 8000 and 8001 are trivially
   true ($2\sqrt n$ and $\sqrt n$ suffice), so the tables only speak about growth in $n$.
3. **Section 10: complete the sources.** (a) The two Handbook chapters are available as ESI preprints 710 and 711 and contain no overlap; the
   sentence "Not accessible to me" can go. (b) Credit Bourgain 1983, Proposition 10 and Corollary 11, directly. (c) Cite Hollenbeck, Kalton and
   Verbitsky, Theorem 2.3, directly. (d) Add Bourgain and Davis 1986, Section 2, to 5.1 (and Xu 1993, Kislyakov 1991 as related). (e) Add
   Kahane 1974 for the best approximation in $H^1_0$. (f) Say that Theorem 4.1 of the Acta paper contains the case of disjoint supports of (*).
4. **Presentation (optional).** Theorem 4 can be cited, so a paper needs only Sections 1 to 4 and 6. That is about two pages.

---------------------------------------------------------------------------------------------------------------

## 8. Suggested sheet text

> **Location.** Remark (2) after Corollary 4.4, end of Section 4, p. 40 (not "end of §3").
>
> **Exact question.** Let $q:L^1(\mathbb T)\to L^1/H^1_0$ be the quotient map, $H^1_0=\{f\in L^1:\hat f(n)=0\text{ for }n\le0\}$. For $x\in L^1/H^1_0$
> let $\sigma(x)$ be the unique $f\in L^1$ with $q(f)=x$ and $\|f\|_1=\|x\|$. Is there an absolute constant $C$ such that
> $$\int\Big\|\sum_m\varepsilon_m\sigma(x_m)\Big\|_1d\varepsilon\le C\int\Big\|\sum_m\varepsilon_mx_m\Big\|d\varepsilon\qquad(1)$$
> for all finite sequences $(x_m)$ in $L^1/H^1_0$?
> This is the meaning in the source: the sentence before the question states (1) for lifts that may depend on the whole
> sequence, and asks for a lifting that treats each $x_m$ separately. The reverse inequality holds with constant 1. A constant is
> needed: for $x_1=q(1)$, $x_2=q(\bar z)$ the two sides without $C$ are $4/\pi$ and $5/4$.
>
> **Status.** Candidate solution, answer **yes** (22 December 2026). The proof was found by an AI agent and checked line by line by a second
> AI agent. It has not been refereed.
>
> **Theorem.** (1) holds with an absolute constant $C$. More precisely, if $f_m=\sigma(x_m)$ and $q(g_m)=x_m$, then
> $\int(\sum|f_m|^2)^{1/2}\le8001\int(\sum|g_m|^2)^{1/2}$: up to a constant, minimal lifts have the smallest square function among all lifts.
>
> **Idea of the proof.** For a minimal lift $f_m$ there is $u_m\in H^\infty$, $|u_m|\le1$, with $u_mf_m=|f_m|$. This reduces the theorem to the inequality
> $\int|h|\le8000\int\operatorname{dist}(h,\mathbb R_+^n)$ for $h\in H^1_0(\mathbb T;\mathbb C^n)$, with a constant independent of $n$. It is proved with an
> explicit plurisubharmonic function on $\mathbb C^n$. Lifts $g_m$ with $\int(\sum|g_m|^2)^{1/2}\le C\int\|\sum\varepsilon_mx_m\|d\varepsilon$ exist by the
> theorem of Bourgain that is stated in the same remark.
>
> **Credit.** The existence of good lifts that depend on the whole sequence: Bourgain (Acta Math. 1984); other proofs by Bourgain and Davis (1986) and
> Pisier (1992). The case of Rademacher $\ell^1$-sequences for $\sigma$: Bourgain, Corollary 4.4 of the same paper. Inequalities for analytic functions
> through plurisubharmonic minorants: Hollenbeck, Kalton and Verbitsky (2003). A related scalar inequality for Hardy martingales: Bourgain (1983).
>
> **What seems to be new** (not found in the literature up to December 2026; experts have not been asked): the inequality for
> $\operatorname{dist}(h,\mathbb R_+^n)$ with a constant independent of $n$, the comparison of square functions, and therefore the answer to the question.
>
> **What remains.** A check by experts, of the proof and of its novelty. The analogue of (1) with the maximum over signs in place of the average (for general
> lifts this is Theorem 0.2 of the paper) is not settled for $\sigma$. The best constants were not studied.

On the sheet, the sentence "The minimum-norm question itself was never revisited" should become "We found no later work on the minimum-norm question
itself".

---------------------------------------------------------------------------------------------------------------

## 9. Verdict

- **Theorem 2: VALID.**
- **Corollary 3: VALID.**
- **Theorem 4: VALID** (known result of Bourgain; the new write-up is correct).
- **Theorem 1: VALID.** It answers the question of Remark (2), p. 40, in its natural reading: yes, up to an absolute constant.
- **The document as a whole: VALID WITH MINOR FIXES**, namely items 1 to 3 of Section 7. They concern one false side remark, the description
  of the numerical tables, and the list of sources.

**What I did not check.** Of Bourgain's paper of 1992 I could read only the abstract and the references. For the works listed under "text search only" I did not read the
full texts. I did not run a proof assistant; the exact check of Section 2 was done with a computer algebra system and by hand.
