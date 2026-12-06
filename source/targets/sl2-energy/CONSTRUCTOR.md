# sl2-energy — CONSTRUCTOR report (pass 1)

Role: CONSTRUCTOR. First pass, written **without reading any KILLER\*/ALT\* file**.
Problem source: J. Bourgain, A. Kontorovich, *Beyond Expansion IV: Traces of thin semigroups*, Discrete Analysis
2018:6, arXiv:1310.7190 ("BK"). Line numbers `l.NNNN` refer to the TeX source `/agent/work/arxiv/txt/1310.7190v3.txt`.
Published numbering: the excised energy theorem is Theorem 1.22 (TeX label `theorem1.32`), the conjecture is
Conjecture 6.3 (TeX `conj:addEn`), the discussion of $M=0$ and rank-one $M$ is Remark 6.1.
Equation labels (6.19)–(6.25) and (6.9) below are the TeX labels.

Tags. **PROVED** = complete proof in this file (a constructor claim: under PROTOCOL it counts as PROVED only after
audit and blind reconstruction). **CITED** = published theorem, quoted exactly, with its hypotheses checked.
**NUMERICAL** = evidence only. **OPEN** = not proved. **FAILED** = refuted.

---------------------------------------------------------------------------------------------------------------------

## 0. Results, ledger, what was re-proved and what was cited

### 0.1 Statements

**Theorem C1.** For every $\varepsilon>0$ there is $C_\varepsilon$ with
$$E(\mathcal S_N)\le C_\varepsilon N^{13/3+\varepsilon}\qquad(N\ge 1),$$
where $\mathcal S_N=\{\gamma\in SL_2(\mathbb Z):\|\gamma\|<N\}$ is the **full** Frobenius ball. The same holds, with
another constant, for every norm on $M_2(\mathbb R)$. Trivially $E(\mathcal S_N)\ge|\mathcal S_N|^2\gg N^4$.

**Theorem C2.** Let $B$ be a quaternion **division** algebra over $\mathbb Q$ with $B\otimes\mathbb R\cong M_2(\mathbb R)$,
let $\iota:B\hookrightarrow M_2(\mathbb R)$ be the induced embedding, $\mathcal O\subset B$ an order, and
$\Gamma=\mathcal O^1=\{x\in\mathcal O:\mathrm{nrd}\,x=1\}$. Then
$$N^4\ll_\Gamma E(\iota(\Gamma)\cap B_N)\ll_{\Gamma,\varepsilon}N^{4+\varepsilon}.$$
The same two-sided bound holds for every subgroup of $SL_2(\mathbb R)$ commensurable, up to conjugation, with
$\iota_1(\mathcal O^1)$, where $\mathcal O$ is an order in a quaternion algebra over a totally real field that is split
at exactly one real place and is not $M_2(\mathbb Q)$. This class is exactly the cocompact arithmetic Fuchsian groups,
lifted to $SL_2(\mathbb R)$.

**Theorem C3.** Write $D=\det M$ and $X_M=\{g\in SL_2(\mathbb Z):M-g\in SL_2(\mathbb Z)\}$.
(a) If the real quadric surface $X_M(\mathbb R)$ contains a line through two rational points, then $D\in\{0,4\}$. In
particular, if $D\notin\{0,4\}$, no three points of $X_M$ are collinear.
(b) $N^3\ll\sum_{M\ne0,\ \det M\in\{0,4\}}r(M)^2\ll_\varepsilon N^{3+\varepsilon}$, and
$\sum_{M\ne 0,\ \det M\in\{0,4\}}r(M)\ll N^2\log^2N$.
(c) $E(\mathcal S_N)=|\mathcal S_N|^2+O_\varepsilon(N^{3+\varepsilon})+E_{\rm gen}(N)$, where
$E_{\rm gen}=\sum_{\det M\notin\{0,4\}}r(M)^2$. Conjecture 6.3 is therefore equivalent to $E_{\rm gen}\ll N^{4+\varepsilon}$.

### 0.2 Claim ledger

| id | statement | tag | where |
|---|---|---|---|
| C1 | $E(\mathcal S_N)\ll_\varepsilon N^{13/3+\varepsilon}$, full ball, any norm | PROVED, modulo CITED [GO, Thm 1.2] | §6 |
| F1 | $\#X(\kappa)\le C N^{2-\kappa}(1+\log N)^2$ for **every** $\kappa\in[0,1]$ (BK Lemma (6.23), BK's set) | PROVED (new proof, no divisor bound) | Lemma 3.2 |
| F1* | $\#X''(\kappa)\le CN^{2-\kappa}(1+\log N)$ for the intrinsic set $X''(\kappa)=\{\sigma(A)<N^{1-\kappa}\}$ | PROVED | Lemma 3.3 |
| F2 | $A\in\mathcal S'(\kappa)$, $B\in SL_2(\mathbb Z)$, $B\ne A$, $\det(B-A)=0$ $\Rightarrow$ $\|B-A\|\ge N^{1-\kappa}$ (BK spacing claim; (6.21) corrected) | PROVED | Lemma 3.5 |
| F3 | $E(P)\le C_\varepsilon N^{2+\varepsilon}\sum_\beta E(P\cap\beta)$ for **every** $P$ in a dyadic shell, with a fixed slab family of bounded overlap; also for subsets of any lattice | PROVED from CITED [GO, Thm 1.2] + hypothesis check (Lemma 4.2) | Prop. 4.7 |
| F4 | $\max_{M\ne0}r(M)\le C_\varepsilon N^{1+\varepsilon}$ | PROVED | Lemma 5.1 |
| F5 | $E(A_1\cup\dots\cup A_k)\le k^3\sum E(A_i)$ | PROVED | Lemma 2.1 |
| slab | points of $SL_2(\mathbb Z)$ in one slab are collinear; at most $1+2N^{\kappa}$ of them in $\mathcal S'(\kappa)$ | PROVED (BK asserts collinearity, l.2170) | Lemma 2.3, Cor. 4.8 |
| BK-all-κ | BK Thm 1.22 holds for **every** $\kappa\in(0,1)$ | PROVED (mod CITED) | Cor. 6.3 |
| C2 | $N^4\ll E(\mathcal O^1\cap B_N)\ll N^{4+\varepsilon}$, plus extensions | PROVED, modulo CITED [GO] and CITED classical facts on arithmetic groups | §7 |
| C3 | (a), (b), (c) above | PROVED (elementary) | §8 |
| C4 | improve 13/3 | OPEN. Missing lemma isolated in §9; NOTE's formulation corrected | §9 |

Nothing targeted was FAILED. §0.4 lists BK proof slips; all are harmless.

### 0.3 BK lemmas: re-proved versus cited

* **Re-proved here:**
  * the determinant formula and the "line" lemma (l.1984–2044);
  * the slab lemma `lem:slab`, with an explicit admissible constant: any $c<1/2$ works (Lemma 4.5);
  * the claim that slab points "snap to a single affine line" (l.2170), which BK assert without proof
    (Lemma 2.3(b) with Prop. 4.7(ii); Cor. 4.8(a));
  * (6.19)–(6.21), with corrected signs (Lemma 3.5);
  * Lemma (6.23) for every $\kappa$, by a new proof with $\log^2$ loss instead of $N^\varepsilon$ (Lemma 3.2). I also
    checked that BK's own proof works for every $\kappa_1\in(0,1)$ (Remark 3.6);
  * the spacing claim (l.2332–2349), which needs only $A\in\mathcal S'$ and arbitrary $B$ (Lemma 3.5);
  * Corollary (6.25), sharpened to $|\mathcal S'\cap\text{slab}|\le 1+2N^{\kappa}$ with no $\varepsilon$ (Cor. 4.8);
  * the reduction of Theorem `thm:L2` (6.9) to the cone decoupling theorem, now valid for **every subset of a shell**
    (Prop. 4.7).
* **Cited:**
  * [GO] S. Guo, C. Oh, *Remarks on Wolff's inequality for hypersurfaces*, Math. Proc. Cambridge Philos. Soc. 168
    (2020) 249–259, arXiv:1602.05861v3, **Theorem 1.2**. This is the same statement as C. Oh, arXiv:1602.05861v2,
    Theorem 1.1, which BK cite as `[Oh16, Theorem 1.1]`. Its proof rests on Bourgain–Demeter, *Decouplings for curves
    and hypersurfaces with nonzero Gaussian curvature*, J. Anal. Math. 133 (2017), Theorem 1.1, and its Assumption (A)
    is taken from [LP] I. Łaba, M. Pramanik, *Wolff's inequality for hypersurfaces*, Collect. Math. 2006, Vol. Extra,
    293–326.
  * For C2 only: classical facts on arithmetic groups (Borel–Harish-Chandra; Godement's compactness criterion; see
    S. Katok, *Fuchsian Groups*, Univ. Chicago Press 1992, Ch. 5), and K. Takeuchi, *A characterization of arithmetic
    Fuchsian groups*, J. Math. Soc. Japan 27 (1975) 600–612. Takeuchi is used only for the final "every cocompact
    arithmetic group" sentence.

### 0.4 Corrections (none affects a BK theorem)

1. **(6.20)→(6.21) signs.** l.2196 says "using $ad=1-bc$"; it should be $ad=1+bc$. The factor $(cv_1+av_2)$ in (6.21)
   should be $(av_2-cv_1)$. The correct identity is $rv_1=(br-as)(av_2-cv_1)$; see Lemma 3.5 and identity I4 in
   `code/constructor/identities.py`, which also exhibits an instance where the printed version fails. In the spacing
   claim the vector applied to the column $(a,c)$ must be $(v_2,-v_1)$, not $(v_2,v_1)$. Definition (6.22) quantifies
   over all $k$, so it is unaffected.
2. **Typo** at l.2317: $N^{1-\kappa-1}$ should be $N^{1-\kappa_1}$.
3. **Proof of (6.9).** Lemma 6.4 requires $\|\xi\|\asymp1$, but it is applied to the whole ball $\mathcal S_N'$. A
   dyadic decomposition plus (F5) is needed, at a cost of $\log^3N$; see §6.
4. **Caps versus slabs (l.2479–2508).** "$\mathcal S_N'\cap N\tau_\alpha$ corresponds to $\mathcal S_N'\cap\mathcal S_{N,\alpha}$"
   holds only up to bounded unions. A cap $N\tau_\alpha$ has radial extent $\asymp N$, while a slab has a $t$-window of
   length $c$. Each cap is covered by $O(c^{-3})$ slabs, which is harmless by (F5). Prop. 4.7 avoids the KAK
   correspondence altogether by using sub-plates directly.
5. **Remark 6.1** says rank-one $M$ give "a net contribution of around $N^4$". The true size is $N^{3+o(1)}$
   (Thm C3(b)).
6. **NOTE C4 / STATUS l.370.** "Any $E(X(1/3))\ll N^{11/3-\eta}$ improves the exponent" contains a slip:
   $5-2\cdot\frac13=\frac{13}3$. More importantly, **no** bound at exactly $\kappa=1/3$ helps, because the layers just
   below $1/3$ already cost $N^{13/3}$. The correct missing lemma is stated in §9.

---------------------------------------------------------------------------------------------------------------------

## 1. Notation and conventions

* $M_2(\mathbb R)\cong\mathbb R^4$ via $\xi=\begin{pmatrix}a&b\\c&d\end{pmatrix}\leftrightarrow(\xi_1,\xi_2,\xi_3,\xi_4)=(a,b,c,d)$.
  Write $\xi\cdot\eta=\mathrm{tr}(\xi^T\eta)$, $\|\xi\|=|\xi|$ (Frobenius = Euclidean), and $e(t)=e^{2\pi i t}$.
* $\mathcal S_N=\{\gamma\in SL_2(\mathbb Z):\|\gamma\|<N\}$ and $\mathrm{Sh}_N=\{\gamma\in SL_2(\mathbb Z):N/2\le\|\gamma\|<N\}$.
  Note $\|\gamma\|^2\ge2|\det\gamma|=2$.
* For finite $A,B$ in an abelian group, $E(A,B)=\#\{a_1+b_1=a_2+b_2\}$, $E(A)=E(A,A)$, and
  $r_A(M)=\#\{(g,g')\in A^2:g+g'=M\}$. Then $E(A)=\sum_Mr_A(M)^2$. Write $r=r_{\mathcal S_N}$.
* $Q(\xi)=\det\xi$, and $\langle X,Y\rangle=x_{11}y_{22}+x_{22}y_{11}-x_{12}y_{21}-x_{21}y_{12}$, so that
  $\det(X+Y)=\det X+\det Y+\langle X,Y\rangle$. Put $B(\xi,\eta)=\frac12\langle\xi,\eta\rangle$, so $Q(\xi)=B(\xi,\xi)$.
  Since $2B(\xi,\eta)=\xi\cdot R\eta$ with $R(\eta)=(\eta_4,-\eta_3,-\eta_2,\eta_1)$ orthogonal,
  $$|B(\xi,\eta)|\le\tfrac12|\xi||\eta|,\qquad|Q(\xi)|\le\tfrac12|\xi|^2.\tag{1.1}$$
  The cone is $\Gamma_0=\{Q=0\}$. At $a\in\Gamma_0\setminus0$ we have $\nabla Q(a)=Ra$, $|Ra|=|a|$; the unit normal is
  $n_a=Ra/|a|$, and $T_a\Gamma_0=(Ra)^\perp=\{v:B(a,v)=0\}\ni a$.
* $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$; for $u\in\mathbb Z^2$, $\bar u=(-u_2,u_1)$. A vector $u$ is *primitive* if
  $\gcd(u_1,u_2)=1$.
* **Unipotent lines.** For primitive $u,w$, set $\ell_{u,w}=\{A\in SL_2(\mathbb Z):Au=w\}$.
  **Spacing function:** $\sigma(A)=\min\{|u|\,|Au|:u\in\mathbb Z^2\text{ primitive}\}$ for $A\in SL_2(\mathbb Z)$.
* KAK: $k_\theta=\begin{pmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{pmatrix}$, $a_t=\mathrm{diag}(e^t,e^{-t})$.
  Every $g\in SL_2(\mathbb R)$ can be written $g=k_\theta a_tk_\varphi$ with $t\ge0$, and
  $\|g\|^2=e^{2t}+e^{-2t}$.
* **Norm independence.** If $\|\cdot\|'$ is another norm with $C^{-1}\|\cdot\|\le\|\cdot\|'\le C\|\cdot\|$, then
  $\mathcal S_{N/C}\subset\mathcal S'_N\subset\mathcal S_{CN}$, and $E$ is monotone under inclusion. Every bound below
  therefore transfers to any norm.

**Lemma 2.5 (lattice sums)** [PROVED]. For $X\ge1$:
(a) $\#\{v\in\mathbb Z^2:0<|v|<X\}\le 8X^2$;
(b) $\sum_{0<|v|<X}|v|^{-1}\le 64X$;
(c) $\sum_{0<|v|<X}|v|^{-2}\le 32(1+\log_2X)$;
(d) $c_0N^2\le|\mathcal S_N|\le 136N^2$ for $N\ge 3$, with an absolute $c_0>0$.

*Proof.* (a) Count $[-X,X]^2\setminus\{0\}$: at most $(2X+1)^2-1\le8X^2$.
(b, c) The shell $2^j\le|v|<2^{j+1}$ has at most $32\cdot4^j$ points by (a); sum over $0\le j\le\log_2X$.
(d) Upper bound: a primitive first row $\rho$ has at most $1+2N/|\rho|$ completions, because the second rows form
$(c_0,d_0)+\mathbb Z\rho$. So $|\mathcal S_N|\le\sum_{0<|\rho|<N}(1+2N/|\rho|)\le 8N^2+128N^2$.
Lower bound: for coprime $1\le a,b\le N/3$, the solution of $ad-bc=1$ with $0\le d<b$ has $|c|\le a$, so
$\|\gamma\|^2\le 2(a^2+b^2)<N^2$. There are $\gg N^2$ such pairs. $\square$

---------------------------------------------------------------------------------------------------------------------

## 2. Elementary tools

**Lemma 2.1 (F5, quasi-triangle inequality)** [PROVED]. For finite $A_1,\dots,A_k$ in an abelian group,
$E(A_1\cup\dots\cup A_k)\le k^3\sum_iE(A_i)$.

*Proof.* Set $B_i=A_i\setminus\bigcup_{j<i}A_j$. The $B_i$ are disjoint, $\bigcup B_i=\bigcup A_i=:A$, and
$E(B_i)\le E(A_i)$.
Since $E(X,Y)=\sum_zr_{X-X}(z)r_{Y-Y}(-z)$, Cauchy–Schwarz gives $E(X,Y)\le E(X)^{1/2}E(Y)^{1/2}$.
Now $E(A)^{1/2}=\|1_A*1_A\|_2\le\sum_{i,j}\|1_{B_i}*1_{B_j}\|_2=\sum_{i,j}E(B_i,B_j)^{1/2}\le(\sum_iE(B_i)^{1/4})^2$.
By Hölder this is at most $k^{3/2}(\sum_iE(B_i))^{1/2}$. Square both sides. $\square$

**Lemma 2.2 (determinant identities)** [PROVED; checked symbolically in `code/constructor/identities.py`, I1–I5].
For $X,Y,A,B\in M_2(\mathbb R)$ and $v,w\in\mathbb R^2$:
1. $\det(X+Y)=\det X+\det Y+\langle X,Y\rangle$ and $\langle X,Y\rangle=\mathrm{tr}(\mathrm{adj}(X)Y)$. If
   $A,B\in SL_2(\mathbb R)$, then $\langle A,Y\rangle=\mathrm{tr}(A^{-1}Y)$ and $\det(A-B)=2-\mathrm{tr}(A^{-1}B)$.
2. $\det(tA+(1-t)B)=t\det A+(1-t)\det B-t(1-t)\det(A-B)$. Consequently, for $A\ne B$ in $SL_2(\mathbb R)$, the real
   line through $A$ and $B$ lies in $SL_2(\mathbb R)$ if and only if $\det(A-B)=0$.
3. $\langle X,vw^T\rangle=w^T\mathrm{adj}(X)v$, and $\det(X+vw^T)=\det X+w^T\mathrm{adj}(X)v$.

**Lemma 2.3 (no planes; collinearity)** [PROVED].
(a) $SL_2(\mathbb R)$ contains no affine 2-plane.
(b) If $Y\subset SL_2(\mathbb R)$ and $\det(y-y')=0$ for all $y,y'\in Y$, then $Y$ lies on one affine line.

*Proof.* (a) Suppose $\det(A+sV+tW)\equiv1$ with $V,W$ independent. Comparing coefficients gives
$\det V=\det W=\langle V,W\rangle=\langle A,V\rangle=\langle A,W\rangle=0$. So $V$, $W$ and $V+W$ all have rank one.
Write $V=v_1w_1^T$, $W=v_2w_2^T$. A sum of two rank-one matrices whose $v$'s are independent and whose $w$'s are
independent has rank 2, so $v_1\parallel v_2$ or $w_1\parallel w_2$.
In the first case the plane is $\{vx^T:x\in\mathbb R^2\}$, and $\langle A,vx^T\rangle=x^TA^{-1}v=0$ for all $x$ forces
$v=0$, a contradiction. The second case is symmetric.
(b) Let $y_1,y_2,y_3\in Y$ be non-collinear. By Lemma 2.2(2), the three lines through pairs of them lie in
$SL_2(\mathbb R)$. Then $\phi(s,t)=\det(y_1+s(y_2-y_1)+t(y_3-y_1))-1$ has degree $\le2$ and vanishes on $t=0$, on
$s=0$ and on $s+t=1$. The first gives $\phi=t\psi$ with $\deg\psi\le1$; the second gives $\psi=cs$; the third gives
$cs(1-s)\equiv0$, so $c=0$. Hence $\phi\equiv0$, i.e. a plane lies in $SL_2(\mathbb R)$, contradicting (a). So every
three points of $Y$ are collinear. $\square$

**Lemma 2.4 (integral lines)** [PROVED]. Let $A,B\in SL_2(\mathbb Z)$ with $A\ne B$ and $\det(A-B)=0$. Then:
* $B=A(I+s\,u\bar u^T)$ for a primitive $u\in\mathbb Z^2$ and some $s\in\mathbb Z\setminus0$;
* $\|B-A\|=|s|\,|u|\,|Au|\ge\sigma(A)$;
* $\{A'\in SL_2(\mathbb Z):A'u=Au\}=\{A+k\,(Au)\bar u^T:k\in\mathbb Z\}$, an arithmetic progression with step
  $|u||Au|$ in Frobenius norm.

*Proof.* By Lemma 2.2(1), $\mathrm{tr}(A^{-1}B)=2$. Put $n=A^{-1}B-I\in M_2(\mathbb Z)\setminus0$. Then
$\mathrm{tr}\,n=0$ and $\det n=\det(A^{-1}B)-\mathrm{tr}(A^{-1}B)+1=0$, so $n^2=0$ by Cayley–Hamilton.
Hence $\ker n=\mathrm{im}\,n=\mathbb Ru$ with $u$ primitive, and $n=u z^T$ with $z\perp u$, i.e. $z=s\bar u$. Since the
entries $u_i\bar u_j$ have gcd 1, $s\in\mathbb Z$.
For the progression: the stabiliser of $u$ in $SL_2(\mathbb Z)$ is $\{I+k u\bar u^T\}$. This follows from the same
argument applied to $C-I$ for $Cu=u$, $C\in SL_2(\mathbb Z)$. $\square$

---------------------------------------------------------------------------------------------------------------------

## 3. Excision sets and spacing (F1, F2)

**Definition 3.1.** Fix $N$, $\kappa\in[0,1]$ and $L=N^{1-\kappa}$.
* **BK's set** (6.22), with BK's $\kappa_1$ renamed $\kappa$: $\mathcal S'(\kappa)$ is the set of
  $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\mathcal S_N$ such that $|k|\,|k_1a+k_2b|>L$ **and** $|k|\,|k_1a+k_2c|>L$
  for all $k\in\mathbb Z^2$ with $0<|k|<L$. Put $X(\kappa)=\mathcal S_N\setminus\mathcal S'(\kappa)=Y_{\rm row}\cup Y_{\rm col}$.
* **Intrinsic set:** $X''(\kappa)=\{A\in\mathcal S_N:\sigma(A)<L\}$.

Both families decrease as $\kappa$ increases.

**Lemma 3.2 (F1; BK Lemma (6.23) for every $\kappa$)** [PROVED]. For $1\le L\le N$,
$\#Y_{\rm row}\le 2728\,NL(1+\log_2N)^2$. Hence $\#X(\kappa)\le 5456\,N^{2-\kappa}(1+\log_2N)^2$ for every
$\kappa\in[0,1]$.

*Proof.*
* *Reduction to primitive $k$.* If $k=mk'$ with $k'$ primitive, then $|k'||k'\cdot\rho|=|k||k\cdot\rho|/m^2$ and
  $|k'|\le|k|$, so a witness $k$ can be replaced by $k'$.
* *Reduction to rows.* The row $\rho=(a,b)$ is primitive and has at most $1+2N/|\rho|$ completions (Lemma 2.5(d)).
  So $\#Y_{\rm row}\le\sum_{\rho\in R}(1+2N/|\rho|)$, where $R$ is the set of primitive $\rho$ with $|\rho|<N$ that
  admit a primitive witness $k$, $0<|k|<L$, $|k||k\cdot\rho|\le L$.
* *Short rows* $|\rho|<L$ contribute at most $8L^2+128NL$ by Lemma 2.5.
* *Long rows* $L\le|\rho|<N$. Fix one witness $k$ for each $\rho$ and set $y=k\cdot\rho$, so $|y|\le L/|k|$. Split
  dyadically: $H\le|\rho|<2H$ with $L/2<H<N$, and $K\le|k|<2K$ with $1\le K<L$.
  * For fixed primitive $k$ and fixed $y$, the solutions of $k\cdot\rho=y$ form $\rho_0+\mathbb Z\bar k$, so at most
    $1+4H/K\le 9H/K$ of them have $|\rho|<2H$ (we used $H>K/2$).
  * There are at most $32K^2$ choices of $k$ and at most $3L/K$ choices of $y$.
  * So one class $(H,K)$ contains at most $864\,LH$ rows, each contributing at most $1+2N/H\le3N/H$, for a total of
    at most $2592\,NL$.
  * There are at most $(1+\log_2N)^2$ classes.
* *Columns.* Transposition maps $Y_{\rm col}$ bijectively onto $Y_{\rm row}$. $\square$

**Lemma 3.3 (F1*)** [PROVED]. $\#X''(\kappa)\le 4352\,NL(1+\log_2N)$.

*Proof.* If $\sigma(A)<L$, then $A\in\ell_{u,w}$ with $w=Au$ primitive and $|u||w|<L$. By Lemma 2.4,
$\#(\ell_{u,w}\cap\mathcal S_N)\le1+2N/(|u||w|)$. Lemma 2.5 gives
$\#\{(u,w):|u||w|<L\}\le256L^2(1+\log_2L)$ and $\sum_{|u||w|<L}(|u||w|)^{-1}\le2048L(1+\log_2L)$. $\square$

**Lemma 3.4 (F2*, intrinsic spacing)** [PROVED]. If $A\in SL_2(\mathbb Z)$ has $\sigma(A)\ge L$, then every
$B\in SL_2(\mathbb Z)$ with $B\ne A$ and $\det(B-A)=0$ satisfies $\|B-A\|\ge L$.

*Proof.* Immediate from Lemma 2.4. $\square$

**Lemma 3.5 (F2: BK spacing claim, with corrected (6.21))** [PROVED]. Let $A\in\mathcal S'(\kappa)$, $B\in SL_2(\mathbb Z)$
(any norm), $B\ne A$, $\det(B-A)=0$. Then $\|B-A\|\ge L=N^{1-\kappa}$. Equivalently, $X''(\kappa)\subset X(\kappa)$.

*Proof.* Write $M=B-A=v\,(r,s)$ (rows $v_1(r,s)$ and $v_2(r,s)$) with $v$ primitive, as in (6.19), so that
$\|M\|=|v||(r,s)|$. By Lemma 2.2(1), $\langle A,M\rangle=\det B-\det A-\det M=0$. The exact identity
(`identities.py`, I4)
$$rv_1-(br-as)(av_2-cv_1)=a\langle A,M\rangle-rv_1(\det A-1)$$
then gives
$$rv_1=(br-as)(av_2-cv_1).\tag{3.1}$$
Suppose $\|M\|<L$.
* Then $k=(v_2,-v_1)$ and $k'=(-s,r)$ are non-zero with $|k|,|k'|\le\|M\|<L$.
* Apply the definition of $\mathcal S'(\kappa)$ to $k$ and the **column**: $|k_1a+k_2c|=|av_2-cv_1|>L/|v|$.
* Apply it to $k'$ and the **row**: $|k'_1a+k'_2b|=|br-as|>L/|(r,s)|$.
* By (3.1), $|rv_1|>L^2/\|M\|>\|M\|$. But $|rv_1|\le\|M\|$, a contradiction.

The equivalence follows from Lemma 2.4. $\square$

**Remark 3.6 (BK's own proof of (6.23))** [checked]. BK's three-case argument (l.2240–2331) uses only dyadic ranges
$K<N^{1-\kappa_1}$ and $M\le N$, the completion count $1+N/M$, and divisor bounds. No smallness of $\kappa_1$ is used,
so it is valid for every $\kappa_1\in(0,1)$, with loss $N^\varepsilon$.
Two steps need a word. "We may assume $|a|\ge|b|>0$" is justified because $b=0$ gives $O(N)$ matrices, and because
$A\mapsto AJ$ maps $Y_{\rm row}$ to itself and swaps $|a|$ and $|b|$. The typo at l.2317 is listed in §0.4.

---------------------------------------------------------------------------------------------------------------------

## 4. Slabs and decoupling (F3)

### 4.1 The cited theorem, quoted exactly

**Theorem GO** ([GO, Theorem 1.2], verbatim). *Let $n\ge2$. Let $S$ be a conical surface in $\mathbb R^{n+1}$. Under
Assumption (A), if $\mathrm{supp}(\hat f)\subset\mathcal N_\delta S$, then for $p\ge2+\frac4{n-1}$, we have*
$$\|f\|_{L^p(\mathbb R^{n+1})}\le C_{p,\epsilon}\,\delta^{\frac np-\frac{n-1}2-\epsilon}\Big(\sum_{a\in\mathcal M_\delta}\|\Xi_a*f\|^p_{L^p(\mathbb R^{n+1})}\Big)^{1/p}$$
*for every $\epsilon>0$.*

Definitions in [GO, §1]:
* $L_0\subset\mathbb R^{n+1}$ is an affine $n$-plane not through $0$; $E_0\subset L_0$ is a smooth compact
  $(n-1)$-surface with non-vanishing Gaussian curvature.
* $S=\{tx:x\in E_0,\ t\in[C_1,C_2]\}$ with $0<C_1<C_2$. The 1-plane at $a$ is $\eta(a)=[C_1b,C_2b]$.
* $\mathcal M_\delta$ is a $\delta^{1/2}$-separated subset of $E_0$, and $\mathcal N_\delta S$ is the
  $\delta$-neighbourhood of $S$.
* **Assumption (A):** $\Pi_{a,\delta}$ is a rectangular box centred at $a$ of dimensions
  $C\delta\times C\delta^{1/2}\times\dots\times C\delta^{1/2}\times C$. The short side is normal to $S$ at $a$, the long
  side is parallel to $\eta(a)$, and the middle sides are tangent to $S$ and perpendicular to $\eta(a)$. Then:
  * A1: $C_1\Pi_{a,\delta}\subset\mathcal N_\delta S\cap\{(x-a)\cdot n_a\le\delta\}$ for some small constant $C_1>0$
    (a constant distinct from the $C_1$ in $S$);
  * A2: $\{\Pi_{a,\delta}\}_{a\in\mathcal M_\delta}$ is a finitely overlapping covering of $\mathcal N_\delta S$;
  * A3: each $a$ has $O(1)$ points $b\in\mathcal M_\delta$ with $|n_a-n_b|\le C_2\delta^{1/2}$;
  * A4: if $\delta\le\sigma$ and $\Pi_{a,\delta}\cap\Pi_{b,\sigma}\ne\emptyset$, then $\Pi_{a,\delta}\subset C_3\Pi_{b,\sigma}$.
  * All constants are independent of $\delta$ and of $\mathcal M_\delta$.
* $\Xi_a$ is smooth with $\|\Xi_a\|_{L^1}\sim1$ and $\mathrm{supp}\,\hat\Xi_a\subset\Pi_{a,\delta}$, and
  $\{\hat\Xi_a\}$ is a smooth partition of unity of $\mathcal N_\delta S$.

The same theorem appears as [Oh-v2, Theorem 1.1] (arXiv:1602.05861v2). There the plate centres sit at mid-height,
$\mathcal M_\delta=\frac{C_1+C_2}2\mathcal M_{0,\delta}$, and A2 asks for an overlap bound at every
$x\in\mathbb R^{n+1}$. Oh v2 names the surfaces $\{\tau=-\langle\eta,\mathcal N\eta/\rho\rangle,\ 1\le\rho\le2,\ |\eta|\le\rho\}$,
with $\mathcal N$ nonsingular symmetric, as the *model* conical surfaces. [LP, Introduction] lists
"homogeneous quadrics $\{x:1\le|x|\le2,\ \langle Ax,x\rangle=0\}$, $A$ of full rank, no assumption on the signature"
among its conical surfaces. It states that these satisfy (A) with $\mathcal M_\delta$ a $\delta^{1/2}$-separated subset
of $S\cap\{|x|=C_0\}$, $C_1<C_0<C_2$.

**Our parameters.** We take $n=3$ ($\mathbb R^4=M_2(\mathbb R)$) and $p=4=2+\frac4{n-1}$. This is the endpoint, which
is allowed because the theorem says "$p\ge$". The exponent is $\frac34-1=-\frac14$. With $\delta\asymp N^{-2}$ the
$L^4$ constant is $\asymp N^{1/2+2\epsilon}$, so the loss in energy is $N^{2+8\epsilon}$.

### 4.2 Geometry of the cone and the hypothesis check

**Lemma 4.1 (nearest cone point)** [PROVED; identity I6]. Let $g=k_\theta a_tk_\varphi\in SL_2(\mathbb R)$ with
$\|g\|\ge2$ (so $t>0$), and let $m_g=e^tk_\theta E_{11}k_\varphi$. Then:
* $m_g$ is well defined: it is the top singular value times the outer product of the top singular vectors;
* $\det m_g=0$ and $\|m_g\|=e^t\in[\|g\|/\sqrt2,\|g\|]$;
* $\|g-m_g\|=e^{-t}\le2/\|g\|$;
* $T(m_g)=m_{Tg}$ for $T\in\{\xi\mapsto-\xi,\ \xi\mapsto J\xi,\ \xi\mapsto\xi J\}$.

So for $g\in SL_2(\mathbb R)$ with $N/2\le\|g\|<N$: $m_g/N\in\Gamma_0$, $\frac13\le|m_g/N|\le1$, and
$|g/N-m_g/N|\le4N^{-2}$.

**Charts.** A rank-one $m$ has an entry of modulus at least $|m|/2$, since $m=vw^T$ with
$\max|v_i|\ge|v|/\sqrt2$ and $\max|w_j|\ge|w|/\sqrt2$. This gives 8 charts $\{\sigma m_e\ge|m|/2\}$,
$e\in\{1,2,3,4\}$, $\sigma=\pm$.
The group $G_8$ generated by $\xi\mapsto-\xi$, $J\xi$ and $\xi J$ consists of orthogonal maps that preserve $\det$,
$\mathbb Z^4$ and $SL_2(\mathbb Z)$, and it permutes the charts transitively:
* $J\cdot$ sends chart $(1,+)$ to $(3,+)$;
* $\cdot J$ sends it to $(2,-)$;
* $J\cdot J$ sends it to $(4,-)$;
* composing with $-1$ gives the remaining four.

In chart $(1,+)$ write $e(u)=(1,u_1,u_2,u_1u_2)$. If $m\in\Gamma_0$ with $m_1\ge|m|/2$ and $\frac13\le|m|\le1$, then
$m=s\,e(u)$ with $s=m_1\in[\frac16,1]$ and $|u|\le2$.

**Lemma 4.2 (hypothesis check for Theorem GO)** [CITED framework + routine verification, sketched].
Let $h=30$, $E_0=\{h\,e(u):|u|\le3\}\subset L_0=\{\xi_1=h\}$, and
$$S^\natural=\{tx:x\in E_0,\ t\in[\tfrac{28.5}{30},\tfrac{31.5}{30}]\}=\{s\,e(u):28.5\le s\le31.5,\ |u|\le3\}.$$
1. **Conical surface.** $S^\natural$ is a conical surface in the sense of [GO]. In the coordinates $(\xi_2,\xi_3,\xi_4)$
   of $L_0$, $E_0$ is the graph $y_3=y_1y_2/h$, with nonsingular Hessian $h^{-1}\begin{pmatrix}0&1\\1&0\end{pmatrix}$.
   Its Gaussian curvature is $-h^{-2}(1+|u|^2)^{-2}\ne0$, and it satisfies LP's nondegeneracy condition
   $|(D^2F)v|\ge c_0|v|$. Up to dilation and enlargement of the patch, $S^\natural$ is Oh's model surface with
   $\rho=\xi_1$, $\eta=(\xi_2,\xi_3)$, $\tau=\xi_4$, $\mathcal N=-\begin{pmatrix}0&1/2\\1/2&0\end{pmatrix}$. It is also a
   piece of LP's homogeneous quadric $\{\xi_1\xi_4-\xi_2\xi_3=0\}$.
2. **Plates.** Let $\mathcal M_\delta$ be a maximal $\delta^{1/2}$-separated subset of
   $E_0'=\{h\,e(u):|u|\le3-\delta^{1/2}/40\}\subset E_0$ (mid-height centres, as in Oh v2 and LP). Let $\Pi_{a,\delta}$ be
   the box centred at $a$ with axes $(n_a,f_1,f_2,f_r)$, where $f_r=a/|a|$ and $(f_1,f_2)$ is an orthonormal basis of
   $T_a\Gamma_0\cap a^\perp$, and with side lengths $18\delta,18\delta^{1/2},18\delta^{1/2},18$ ($C=18$). Then A1–A4
   hold, and every point of $\mathbb R^4$ lies in $O(1)$ of the doubled boxes $2\Pi_{a,\delta}$. Partition functions
   $\Xi_a$ exist by the standard construction (normalised smooth bumps adapted to the plates).

*Sketch of 2.* Write $u_a$ for the parameter of $a=h\,e(u_a)$. Three facts are used.
* (i) The Gauss map $u\mapsto n(u)=Re(u)/|Re(u)|$ and $u\mapsto e(u)/|e(u)|$ are bi-Lipschitz on $|u|\le3$
  (nondegeneracy).
* (ii) $e$ is quadratic: $e(u)=e(u_0)+De(u_0)\Delta u+(0,0,0,\Delta u_1\Delta u_2)$ with
  $|De(u_0)\Delta u|\le\sqrt{1+|u_0|^2}\,|\Delta u|$. Also $n(u_0)\perp e(u_0)$ and $n(u_0)\perp De(u_0)$, so
  $|n(u_0)\cdot e(u)|\le|\Delta u|^2/2$.
* (iii) $1\le|e(u)|\le5.5$ for $|u|\le3$.

The checks:
* **A2, covering.** Let $x=s\,e(u)+O(\delta)$, with $s\in[28.5,31.5]$ and $|u|\le3$. Pull $u$ radially into $E_0'$
  (cost $\le\delta^{1/2}/40$), then pick $a\in\mathcal M_\delta$ with $|u-u_a|<\delta^{1/2}(1/40+1/30)<0.06\,\delta^{1/2}$.
  Since $x-a=(s-h)e(u_a)+s(e(u)-e(u_a))+O(\delta)$, its components are:
  * long: $\le1.5\cdot5.5+o(1)<9$;
  * mid: $\le31.5\cdot\sqrt{10}\cdot0.06\,\delta^{1/2}+O(\delta)<9\delta^{1/2}$;
  * normal: $\le\delta+31.5\cdot0.0036\,\delta/2<9\delta$.
* **Overlap of doubled plates.** A point of $2\Pi_{a,\delta}$ has norm $\ge30-18-o(1)$, and its direction is within
  $O(\delta^{1/2})$ of $a/|a|$. So $x\in2\Pi_a\cap2\Pi_b$ forces $|u_a-u_b|=O(\delta^{1/2})$, and only $O(1)$ points of
  a $\delta^{1/2}$-separated set qualify.
* **A3** follows from (i).
* **A1** holds with $C_1=1/200$. Given $x\in C_1\Pi_a$, choose $u$ by the inverse function theorem so that the
  middle components of $y=(1+x_r/|a|)\,h\,e(u)$ match those of $x$, then adjust the radial factor to match the
  $f_r$-component. The projection of $De(u_a)$ onto $f_r^\perp$ has lower bound $\ge1/6.5$, since the image of $De$
  lies in $\{\xi_1=0\}$ while $(f_r)_1\ge1/5.5$. So $|u-u_a|\le0.045\sqrt2\,\delta^{1/2}/(30/6.5)<0.014\,\delta^{1/2}<\delta^{1/2}/40$,
  and hence $|u|\le3$; the radial factor stays within 1%. Thus $y\in S^\natural$. Its normal offset is
  $\le15|u-u_a|^2<0.003\,\delta$, so $\mathrm{dist}(x,S^\natural)\le|x_n|+0.003\delta<\delta$, and
  $(x-a)\cdot n_a=x_n\le\delta$.
* **A4.** A common point gives $|u_a-u_b|=O(\sigma^{1/2})$, so the frames at $a$ and $b$ differ by $O(\sigma^{1/2})$.
  The $n_b$-component of each edge of $\Pi_{a,\delta}$ is then $O(\delta)$, $O(\sigma^{1/2}\delta^{1/2})$ or
  $n_b\cdot f_r(a)\cdot18=O(\sigma)$ (by (ii)). The offset $a-b$ has normal part $O(\sigma)$ and middle part
  $O(\sigma^{1/2})$. Hence $\Pi_{a,\delta}\subset C_3\Pi_{b,\sigma}$. $\square$

**Proposition 4.3 (decoupling at unit scale)** [CITED (Thm GO) via Lemma 4.2 and elementary reductions].
There are $I=8\cdot19$ sets $K_1,\dots,K_I\subset\Gamma_0$ and absolute constants $C_*=18$, $C_\sharp\ge1$ and
$\delta_0>0$ such that, for every $\delta\in(0,\delta_0]$ and every $i$, there are a finite family
$\mathcal P^{(i)}_\delta$ of boxes and Schwartz functions $(\Xi_\Pi)_{\Pi\in\mathcal P^{(i)}_\delta}$ with:
* (a) $\{m\in\Gamma_0:\frac13\le|m|\le1\}\subset\bigcup_iK_i$, and $\mathcal N_\delta(K_i)\subset\bigcup_{\Pi\in\mathcal P^{(i)}_\delta}\Pi$;
* (b) each $\Pi$ is centred at some $a_\Pi\in\Gamma_0$ with $|a_\Pi|\ge1/8$, has axes $(n_{a_\Pi},f_1,f_2,f_r)$, has
  every side of length $\ge\delta$, and has sides at most $C_*\delta$, $C_*\delta^{1/2}$, $C_*\delta^{1/2}$, $C_*$
  respectively;
* (c) $\#\mathcal P^{(i)}_\delta\le C_\sharp\delta^{-1}$, and each point of $\mathbb R^4$ lies in at most $C_\sharp$
  boxes $2\Pi$;
* (d) $\|\Xi_\Pi\|_{L^1}\le C_\sharp$ and $\mathrm{supp}\,\hat\Xi_\Pi\subset\Pi$;
* (e) for each $\epsilon>0$, $\|f\|_{L^4}\le C_\epsilon\delta^{-1/4-\epsilon}\big(\sum_{\Pi\in\mathcal P^{(i)}_\delta}\|\Xi_\Pi*f\|_4^4\big)^{1/4}$
  whenever $\mathrm{supp}\hat f\subset\mathcal N_\delta(K_i)$.

*Proof.* Let $s_j=1.1^j/6$ and $\lambda_j=28.5/s_j\in[28.5,171]$ for $0\le j\le18$. Put
$K_{T,j}=T(\lambda_j^{-1}S^\natural)$ for the 8 chart maps $T\in G_8$.
* (a) Given $m$, pick its chart and the corresponding $T$. Then $T^{-1}m=s\,e(u)$ with $s\in[s_j,1.1s_j]$ for some
  $j$, and $|u|\le2$, so $\lambda_jT^{-1}m\in S^\natural$.
* (e) If $\mathrm{supp}\hat f\subset\mathcal N_\delta(K_{T,j})$, then $g=f\circ(\lambda_jT)$ satisfies
  $\mathrm{supp}\,\hat g=\lambda_jT^{-1}\mathrm{supp}\hat f\subset\mathcal N_{\lambda_j\delta}(S^\natural)$. Apply
  Theorem GO to $g$ at scale $\lambda_j\delta$ and undo the change of variables. Norms scale by $\lambda_j^{-1}$ on
  both sides. The kernels $\lambda_j^{-4}\Xi_a\circ(\lambda_jT)^{-1}$ keep their $L^1$ norms and have Fourier support
  in $\lambda_j^{-1}T\Pi_{a,\lambda_j\delta}$. Finally $(\lambda_j\delta)^{-1/4-\epsilon}\le\delta^{-1/4-\epsilon}$.
* (b) The rescaled boxes have sides $18\delta$, $18(\lambda_j\delta)^{1/2}/\lambda_j\in[1.3,3.4]\,\delta^{1/2}$ and
  $18/\lambda_j\in[0.1,0.64]$. Their centres have norm $\ge30/171>1/8$.
* (a), second half: the covering part of A2 for $S^\natural$ at scale $\lambda_j\delta$, rescaled.
* (c) Follows from Lemma 4.2(2) and the fact that $\#\mathcal M_{\lambda_j\delta}\ll\delta^{-1}$. $\square$

### 4.3 Slab lemmas

**Lemma 4.4 (slab lemma, plate form)** [PROVED]. Let $a\in\Gamma_0\setminus0$ with frame $(n_a,f_1,f_2,f_r)$, and let
$\sigma$ be a box with these axes and sides $\le\ell_n,\ell_m,\ell_m,\ell_r$. Then for $x,y\in\sigma$,
$$|\det(x-y)|\le\ell_m^2+\ell_n(\sqrt2\,\ell_m+\ell_r)+\ell_n^2/2.$$

*Proof.* Write $x-y=u_nn_a+w+u_rf_r$ with $w\in\mathrm{span}(f_1,f_2)$. Since $f_r$ and $w$ lie in $T_a\Gamma_0$,
$B(f_r,\cdot)$ vanishes on them; also $Q(f_r)=0$. So $Q(w+u_rf_r)=Q(w)$ and
$$Q(x-y)=Q(w)+2u_nB(n_a,w+u_rf_r)+u_n^2Q(n_a).$$
Now apply (1.1). $\square$

*Application.* Take $\delta=5N^{-2}$, $\ell_n=2C_*\delta$, $\ell_m=\delta^{1/2}/4$, $\ell_r=1/(40C_*)$. Then
$$N^2|\det(x-y)|\le\tfrac5{16}+\tfrac14+\tfrac{7.91\,C_*}N+\tfrac{50C_*^2}{N^2}\le0.79<1\qquad(N\ge40C_*).\tag{4.1}$$

**Lemma 4.5 (BK's KAK slab lemma `lem:slab`, explicit constant)** [PROVED; identity I6]. Let
$A_j=k_{\theta_j}a_{t_j}k_{\varphi_j}$ with $\|A_j\|<N$, $|\theta_1-\theta_2|,|\varphi_1-\varphi_2|<c/N$ and
$|t_1-t_2|<c\le1$. Then $|\mathrm{tr}(A_1^{-1}A_2)-2|\le4c^2$. So if $c<1/2$ and the $A_j$ are integral, then
$\det(A_1-A_2)=0$.

*Proof.* Put $\theta'=\theta_1-\theta_2$ and $\varphi'=\varphi_1-\varphi_2$. Identity I6 gives
$$\mathrm{tr}(A_1^{-1}A_2)=2\cos\theta'\cos\varphi'\cosh(t_1-t_2)-2\sin\theta'\sin\varphi'\cosh(t_1+t_2).$$
The first term differs from 2 by at most $2c^2$. The second is at most $(c/N)^2(N^2+1)\le2c^2$. $\square$

### 4.4 Energy decoupling for every subset of a shell

**Lemma 4.6 (transference)** [PROVED]. Let $\phi\in C_c^\infty(B(0,\frac12))$ be real, even, nonnegative and not zero,
and put $\psi=|\check\phi|^2$. Then $\psi\ge0$, $\mathrm{supp}\,\hat\psi\subset B(0,1)$, and $\psi\ge\psi(0)/2$ on some
$B(0,r_0)$.
For a lattice $\Lambda\subset\mathbb R^4$ and a finite $P\subset\Lambda$, set
$F_P(x)=\psi(x/N^2)\sum_{\xi\in P}e(x\cdot\xi/N)$. Then
$$c_1N^8E(P)\le\|F_P\|_4^4\le c_2N^8E(P)\qquad(N\ge N_1(\Lambda)),$$
with $c_i=c_i(\psi,\Lambda)>0$, and $\hat F_P$ is supported in $\bigcup_{\xi\in P}B(\xi/N,N^{-2})$.

*Proof.* Substituting $x=Ny$ gives $\|F_P\|_4^4=N^4\int\psi(y/N)^4|g(y)|^4dy$ with $g(y)=\sum_{\xi\in P}e(y\cdot\xi)$.
The function $g$ is $\Lambda^*$-periodic, and $\int_{D^*}|g|^4=\mathrm{vol}(D^*)E(P)$ over a fundamental domain $D^*$.
Lower bound: count the translates of $D^*$ inside $B(0,r_0N)$. Upper bound: sum
$\sup_{\lambda+D^*}\psi(\cdot/N)^4$ over $\lambda\in\Lambda^*$; this is $O(N^4)$ by the Schwartz decay of $\psi$.
$\square$

**Proposition 4.7 (F3)** [PROVED from Prop. 4.3]. Let $N\ge N_0=40C_*$ and $\delta=5N^{-2}$. Cut each doubled box
$2\Pi$ ($\Pi\in\mathcal P_\delta^{(i)}$, $1\le i\le I$) into $K_0=\lceil8C_*\rceil^2\lceil80C_*^2\rceil$ disjoint
half-open congruent boxes: the normal side is not cut, the middle sides are cut into pieces $\le\delta^{1/2}/4$, and the
long side into pieces $\le1/(40C_*)$. Let $\mathfrak B_N$ be the family of sets $N\sigma$, $\sigma$ a sub-box. Then:
* (o) every $g\in SL_2(\mathbb R)$ with $N/2\le\|g\|<N$ lies in some member of $\mathfrak B_N$;
* (i) $\#\mathfrak B_N\le C_0N^2$ with $C_0=5\,I\,C_\sharp K_0$, and each point of $M_2(\mathbb R)$ lies in at most
  $I\,C_\sharp\le C_0$ members of $\mathfrak B_N$;
* (ii) $|\det(x-y)|<1$ whenever $x,y$ lie in a common member. In particular $\det(\gamma-\gamma')=0$ for integer
  matrices $\gamma,\gamma'$ in a common member;
* (iii) for every lattice $\Lambda\subset M_2(\mathbb R)$ and every $\varepsilon>0$ there is $C_{\Lambda,\varepsilon}$
  such that every finite $P\subset\Lambda\cap\{g\in SL_2(\mathbb R):N/2\le\|g\|<N\}$ satisfies
  $$E(P)\le C_{\Lambda,\varepsilon}N^{2+\varepsilon}\sum_{\beta\in\mathfrak B_N}E(P\cap\beta).$$
  For $\Lambda=M_2(\mathbb Z)$ and $P\subset\mathrm{Sh}_N$ the constant depends only on $\varepsilon$.

*Proof.*
* **Step 1 (pieces).** By Lemma 4.1 and Prop. 4.3(a), each $g\in P$ has $m_g/N\in K_{i(g)}$ for some $i(g)$. This
  partitions $P=\bigsqcup_iP_i$, and Lemma 2.1 gives $E(P)\le I^3\sum_iE(P_i)$.
* **Step 2 (decoupling).** Let $F=F_{P_i}$. Since $|g/N-m_g/N|\le4N^{-2}$ and the bump adds $N^{-2}$,
  $\mathrm{supp}\hat F\subset\mathcal N_\delta(K_i)$. Prop. 4.3(e) gives
  $\|F\|_4^4\le C_\epsilon^4\delta^{-1-4\epsilon}\sum_\Pi\|\Xi_\Pi*F\|_4^4$.
* **Step 3 (localisation).** $\widehat{\Xi_\Pi*\psi(\cdot/N^2)e(\cdot\, g/N)}=\hat\Xi_\Pi\cdot N^8\hat\psi(N^2(\cdot-g/N))$
  vanishes unless $B(g/N,N^{-2})$ meets $\Pi$. Hence $\Xi_\Pi*F=\Xi_\Pi*F_\Pi$, where $F_\Pi=F_{P_{i,\Pi}}$ and
  $P_{i,\Pi}=\{g\in P_i:B(g/N,N^{-2})\cap\Pi\ne\emptyset\}$. All half-sides of $\Pi$ are at least
  $\delta/2>N^{-2}$, so $g/N\in2\Pi$ for $g\in P_{i,\Pi}$. By Young, $\|\Xi_\Pi*F_\Pi\|_4\le C_\sharp\|F_\Pi\|_4$.
* **Step 4 (sub-boxes).** Split $P_{i,\Pi}=\bigsqcup_\sigma P_{i,\Pi,\sigma}$ according to the sub-box containing
  $g/N$. Then $F_\Pi=\sum_\sigma F_{P_{i,\Pi,\sigma}}$, and Hölder gives
  $\|F_\Pi\|_4^4\le K_0^3\sum_\sigma\|F_{P_{i,\Pi,\sigma}}\|_4^4$.
* **Step 5 (back to energies).** By Lemma 4.6,
  $E(P_i)\le c_1^{-1}c_2C_\epsilon^4C_\sharp^4K_0^3\,\delta^{-1-4\epsilon}\sum_{\Pi,\sigma}E(P\cap N\sigma)$, and
  $\delta^{-1-4\epsilon}\le N^{2+8\epsilon}$.

Property (o) follows from Lemma 4.1 and Prop. 4.3(a). Property (i) follows from Prop. 4.3(c),
$\delta^{-1}=N^2/5$, and the disjointness of the sub-boxes within one $2\Pi$. Property (ii) is (4.1) together with
$\det(x-y)=N^2\det(x/N-y/N)$. $\square$

**Corollary 4.8 (slab occupancy; sharpened (6.25))** [PROVED]. Let $\beta\in\mathfrak B_N$.
* (a) $SL_2(\mathbb Z)\cap\beta$ lies on one line (Prop. 4.7(ii) and Lemma 2.3(b)).
* (b) If $Y\subset\mathcal S_N$ and $\sigma(A)\ge L$ for all $A\in Y$, then $|Y\cap\beta|\le1+2N/L$.
* (c) The same holds for $Y\subset\mathcal S'(\kappa)$ with $L=N^{1-\kappa}$.

*Proof.* (b) $Y\cap\beta$ lies on a segment of length $<2N$, and any two of its points are at distance $\ge L$ by
Lemma 3.4. (c) The same argument with Lemma 3.5. $\square$

---------------------------------------------------------------------------------------------------------------------

## 5. The divisor bound (F4)

**Lemma 5.1 (F4)** [PROVED; identities I3, I3b–d]. For $N\ge2$ and $M\ne0$,
$$r(M)\le4N\max_{1\le n\le13N^4}\tau(n)+6N\le C_\varepsilon N^{1+\varepsilon}.$$

*Proof.*
* *Normalisation.* If $r(M)>0$ then $\|M\|<2N$. The maps $g\mapsto Jg$, $gJ$ and $JgJ$ are norm-preserving bijections
  of $SL_2(\mathbb Z)$, so $r(JM)=r(MJ)=r(JMJ)=r(M)$. Their $(1,1)$ entries are $-s$, $q$ and $-u$ for
  $M=\begin{pmatrix}p&q\\s&u\end{pmatrix}$, so we may assume $p\ne0$.
* *The quadric equation.* Let $D=\det M$ and $g=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in X_M$. Since $\det g=1$ and
  $\det(M-g)=1$, Lemma 2.2(1) gives $\langle M,g\rangle=pd+ua-qc-sb=D$.
* *The key identity (I3).* $(pb-aq)(pc-as)+(Da^2-pDa+p^2)=-p^2(\det g-1)+pa(\langle M,g\rangle-D)$, so on $X_M$
  $$(pb-aq)(pc-as)=-(Da^2-pDa+p^2)=:R(a).$$
* *Injectivity.* The map $g\mapsto(a,X,Y)=(a,pb-aq,pc-as)$ is injective: $b$ and $c$ are recovered from $X,Y$, and
  then $d=(D-ua+qc+sb)/p$.
* *Case $R(a)\ne0$.* $|R(a)|\le13N^4$, so for each of the $\le2N$ values of $a$ there are at most
  $2\tau(|R(a)|)$ pairs $(X,Y)$.
* *Case $R(a)=0$.* If $D=0$, then $R(a)=-p^2\ne0$, so this cannot happen. If $D\ne0$, then $a$ is rational only if
  $D(D-4)=(D-2)^2-4$ is a square, which forces $D\in\{0,4\}$; hence $D=4$ and $(2a-p)^2=0$, i.e. $a=p/2$. Then $X=0$
  or $Y=0$, i.e. $b=q/2$ or $c=s/2$. The remaining two entries solve a linear equation $\alpha y-\beta x=1$ with
  $\alpha=p/2\ne0$, giving $\le1+2N$ points each. $\square$

**Corollary 5.2.** For every $P\subset\mathcal S_N$,
$E(P)\le r_P(0)^2+\max_{M\ne0}r(M)\sum_{M\ne0}r_P(M)\le(1+C_\varepsilon N^{1+\varepsilon})|P|^2$.

**Remark 5.3 (sharpness).** $r(2I)=\#\{g\in\mathcal S_N:\mathrm{tr}\,g=2\}$, because $2I-g=\mathrm{adj}\,g$. The
elements $g=I+s\,u\bar u^T$ have $\|g\|^2=2+s^2|u|^4$, so $r(2I)\gg N\log N$. Hence (F4) is sharp up to $N^\varepsilon$,
and the deep-part bound in §6 cannot be improved without using the structure of the deep set.

---------------------------------------------------------------------------------------------------------------------

## 6. Theorem C1

**Theorem 6.1 (C1)** [PROVED, modulo CITED Thm GO]. $E(\mathcal S_N)\le C_\varepsilon N^{13/3+\varepsilon}$.

*Proof.* Fix $\varepsilon\in(0,1)$ and an integer $m$ with $1/(3m)\le\varepsilon$. Put $\kappa_j=j/(3m)$ for
$0\le j\le m$, so $\kappa_m=1/3$.

* **Shells.** $\mathcal S_N$ is the disjoint union of at most $1+\log_2N$ non-empty sets $\mathrm{Sh}_{N/2^i}$, since
  $\|\gamma\|\ge\sqrt2$. By Lemma 2.1, $E(\mathcal S_N)\le(1+\log_2N)^3\sum_iE(\mathrm{Sh}_{N/2^i})$. Shells with
  $N/2^i<N_0$ have $O(1)$ energy. So it suffices to show $E(\mathrm{Sh}_N)\le C_\varepsilon N^{13/3+3\varepsilon}$ for
  $N\ge N_0$.
* **Layers.** Let $P=\mathrm{Sh}_N$ and define $X''$ with respect to $\mathcal S_N$. Put
  * $Q_1=P\setminus X''(\kappa_1)$;
  * $Q_j=P\cap(X''(\kappa_{j-1})\setminus X''(\kappa_j))$ for $2\le j\le m$;
  * $Q_\infty=P\cap X''(\kappa_m)$.

  Since $X''$ decreases in $\kappa$, these $m+1$ sets partition $P$, and Lemma 2.1 gives
  $E(P)\le(m+1)^3\big(\sum_jE(Q_j)+E(Q_\infty)\big)$.
* **Layer $j$.** $Q_j\cap X''(\kappa_j)=\emptyset$, so $\sigma\ge N^{1-\kappa_j}$ on $Q_j$, and Cor. 4.8(b) gives
  $|Q_j\cap\beta|\le3N^{\kappa_j}$. By Prop. 4.7(iii),(i) and $E(Y)\le|Y|^3$,
  $$E(Q_j)\le C_\varepsilon N^{2+\varepsilon}\sum_\beta|Q_j\cap\beta|^3\le9C_0C_\varepsilon N^{2+\varepsilon+2\kappa_j}|Q_j|.$$
  Here $|Q_j|\le\#X''(\kappa_{j-1})\le4352N^{2-\kappa_{j-1}}(1+\log_2N)$ (Lemma 3.3), and $|Q_1|\le136N^2$. Since
  $2\kappa_j-\kappa_{j-1}=\kappa_j+\frac1{3m}\le\frac13+\varepsilon$, we get $E(Q_j)\le C'_\varepsilon N^{13/3+2\varepsilon}(1+\log N)$.
* **Deep part.** By Cor. 5.2 and Lemma 3.3,
  $E(Q_\infty)\le(1+C_\varepsilon N^{1+\varepsilon})(4352N^{5/3}(1+\log_2N))^2\le C'_\varepsilon N^{13/3+\varepsilon}(1+\log N)^2$.

Summing gives $E(\mathrm{Sh}_N)\le C''_\varepsilon N^{13/3+3\varepsilon}$. Rename $\varepsilon$. $\square$

*Variant.* Replacing $X''$ by BK's $X$ changes nothing: use Lemma 3.2 instead of 3.3 and Cor. 4.8(c) instead of
4.8(b), at the cost of $\log^2$ in place of $\log$.

### 6.2 Why 1/3 is the balance point

On a layer at level $\kappa$, points have spacing $\ge N^{1-\kappa}$, there are $\lesssim N^{2-\kappa}$ of them, and each
slab holds $\lesssim N^\kappa$. Decoupling therefore costs $N^2\cdot N^{2\kappa}\cdot N^{2-\kappa}=N^{4+\kappa}$.
The deep part beyond $\kappa_*$ has $\lesssim N^{2-\kappa_*}$ points, and (F4) gives $N\cdot N^{4-2\kappa_*}=N^{5-2\kappa_*}$.
The total $\max(N^{4+\kappa_*},N^{5-2\kappa_*})$ is minimised at $\kappa_*=1/3$, giving $N^{13/3}$.

Both inputs are sharp in isolation: the decoupling exponent is sharp for the cone, and $\max_{M\ne0}r\gg N\log N$
(Remark 5.3). The one-step version, BK's single excision with no layers, costs $N^{4+2\kappa}+N^{5-2\kappa}$, which
balances at $\kappa=1/4$ and gives $N^{9/2}$ (Cor. 6.4). Layers help because a layer at level $\kappa$ is a set of size
$N^{2-\kappa}$, not $N^2$.

**Corollary 6.3 (BK Thm 1.22 for every $\kappa\in(0,1)$)** [PROVED mod CITED]. For every $\kappa\in(0,1)$ and
$\varepsilon>0$, the set $\mathcal S_N''=\mathcal S_N\setminus X''(\kappa)$ satisfies
$|\mathcal S_N\setminus\mathcal S_N''|\le CN^{2-\kappa}\log N$ and $E(\mathcal S_N'')\le C_\varepsilon N^{4+2\kappa+\varepsilon}$.
The same holds for BK's $\mathcal S'(\kappa)$ with $\log^2N$.

*Proof.* Use shells and Prop. 4.7 per shell. The occupancy is $\le1+2N_i/N^{1-\kappa}\le3N^\kappa$ for a shell of
radius $N_i\le N$ (Cor. 4.8). Finish with Lemma 2.1. $\square$

**Corollary 6.4.** $E(\mathcal S_N)\le8\big(E(\mathcal S_N'')+E(X''(1/4))\big)\ll_\varepsilon N^{9/2+\varepsilon}$.

---------------------------------------------------------------------------------------------------------------------

## 7. Theorem C2 (cocompact analogue)

### 7.1 Setting and the facts used

Let $B$, $\iota$, $\mathcal O$ and $\Gamma$ be as in Thm C2. Since $\mathrm{nrd}=\det\circ\iota$,
$\iota(\Gamma)\subset SL_2(\mathbb R)$, and $E(\Gamma\cap B_N)$ means $E(\iota(\Gamma)\cap B_N)$, computed in
$\iota(\mathcal O)$.
* **(Q1)** $\Lambda=\iota(\mathcal O)$ is a lattice in $M_2(\mathbb R)$: $\mathcal O$ is free of rank 4, spans $B$,
  and $B\otimes\mathbb R\cong M_2(\mathbb R)$. [PROVED]
* **(Q2)** $\mathrm{nrd}(\mathcal O)\subset\mathbb Z$. [PROVED] Each $x\in\mathcal O$ is integral over $\mathbb Z$,
  because $\mathbb Z[x]\subset\mathcal O$ is finitely generated. For $x\notin\mathbb Q$, the reduced characteristic
  polynomial $X^2-\mathrm{trd}(x)X+\mathrm{nrd}(x)$ is the minimal polynomial of $x$, so its coefficients lie in
  $\mathbb Z$ by Gauss's lemma. For $x\in\mathbb Q\cap\mathcal O=\mathbb Z$, $\mathrm{nrd}(x)=x^2$.
* **(Q3)** $\mathrm{nrd}(x)=0\Rightarrow x=0$, because $B$ is a division algebra and $x\bar x=\mathrm{nrd}(x)$.
  [PROVED]
* **(Q4)** $\iota(\Gamma)$ is a cocompact lattice in $SL_2(\mathbb R)$. [CITED: Borel–Harish-Chandra and the Godement
  criterion; Katok, *Fuchsian Groups*, Ch. 5]

**Lemma 7.1 (one point per slab)** [PROVED]. If $\gamma,\gamma'\in\Gamma$ and $\iota\gamma,\iota\gamma'$ lie in a
common $\beta\in\mathfrak B_N$, then $\gamma=\gamma'$.

*Proof.* $\det(\iota\gamma-\iota\gamma')=\mathrm{nrd}(\gamma-\gamma')\in\mathbb Z$ by (Q2), and it has modulus $<1$ by
Prop. 4.7(ii). So it vanishes, and $\gamma=\gamma'$ by (Q3). $\square$

**Lemma 7.2 (counting)** [PROVED from (Q4)]. $c_\Gamma N^2\le\#(\iota\Gamma\cap B_N)\le C_\Gamma N^2$ for $N\ge N_\Gamma$.

*Proof.* Upper bound: by Prop. 4.7(o),(i) and Lemma 7.1, $\#(\iota\Gamma\cap\{N/2\le\|g\|<N\})\le\#\mathfrak B_N\le C_0N^2$; sum over
dyadic shells. Lower bound: by (Q4), $SL_2(\mathbb R)=\iota(\Gamma)F$ with $F$ compact. Then
$B_N\cap SL_2(\mathbb R)\subset\bigcup\{\gamma F:\gamma\in\iota\Gamma\cap B_{C_FN}\}$, and the Haar measure of
$B_N\cap SL_2(\mathbb R)$ is $\asymp N^2$ (KAK density $\sinh2t$). $\square$

**Theorem 7.3 (C2, core case)** [PROVED mod CITED]. $N^4\ll E(\iota\Gamma\cap B_N)\ll_\varepsilon N^{4+\varepsilon}$.

*Proof.* The lower bound is $E\ge\#^2$ together with Lemma 7.2. Upper bound: there are at most $1+\log_2N$ shells
($\|g\|\ge\sqrt2$), combined by Lemma 2.1. For one shell $P$, apply Prop. 4.7(iii) with $\Lambda=\iota(\mathcal O)$.
Each $P\cap\beta$ has at most one element (Lemma 7.1), so
$E(P)\le C_{\Lambda,\varepsilon}N^{2+\varepsilon}\#\mathfrak B_N\le C N^{4+\varepsilon}$. $\square$

The decoupling inequality is used here for a $\Lambda^*$-periodic sum over the lattice $\iota(\mathcal O)$. For a coset
$\xi_0+\Lambda$, the factor $e(x\cdot\xi_0)$ does not change $|g|^4$, so Lemma 4.6 applies verbatim.

### 7.2 Extensions

**Proposition 7.4 (commensurable groups, conjugates, any norm)** [PROVED].
* Let $\Gamma'\subset SL_2(\mathbb R)$ with $\Gamma'\cap\iota\Gamma$ of finite index $k$ in $\Gamma'$ and $k'$ in
  $\iota\Gamma$. Write $\Gamma'=\bigsqcup_{i\le k}g_i(\Gamma'\cap\iota\Gamma)$. Then
  $\Gamma'\cap B_N\subset\bigcup_ig_i(\iota\Gamma\cap B_{CN})$ with $C=\max\|g_i^{-1}\|_{op}$, and left multiplication
  is linear. So Lemma 2.1 gives $E(\Gamma'\cap B_N)\le k^4E(\iota\Gamma\cap B_{CN})$. The lower bound comes from
  $\#(\Gamma'\cap\iota\Gamma\cap B_N)\gg N^2$, using the cosets of $\Gamma'\cap\iota\Gamma$ in $\iota\Gamma$.
* Conjugation $X\mapsto hXh^{-1}$ is linear and distorts norms by a bounded factor.

**Proposition 7.5 (totally real fields)** [PROVED, mod the same citations]. Let $F$ be totally real of degree $n\ge2$,
and let $B/F$ be split at $\sigma_1$ and ramified at $\sigma_2,\dots,\sigma_n$, with embeddings
$\iota_1:B\to M_2(\mathbb R)$ and $\iota_j:B\to\mathbb H$. Let $\mathcal O$ be an order and $\Gamma=\mathcal O^1$. Then
$N^4\ll E(\iota_1\Gamma\cap B_N)\ll N^{4+\varepsilon}$.

*Proof.*
* *Integrality.* For $x\in\mathcal O$, the eigenvalues of $x$ are algebraic integers, so $\mathrm{nrd}(x)\in\mathcal O_F$
  and $N_{F/\mathbb Q}(\mathrm{nrd}\,x)=\det\iota_1(x)\prod_{j\ge2}|\iota_j(x)|^2\in\mathbb Z$. For
  $\gamma,\gamma'\in\Gamma$, $|\iota_j(\gamma-\gamma')|^2\le4$.
* *One point per sub-box.* Shrink the sub-box parameters in (4.1) by a factor $4^{-n}$, so that
  $|\det(\iota_1\gamma-\iota_1\gamma')|<4^{1-n}$ on each sub-box. Then $|N(\mathrm{nrd}(\gamma-\gamma'))|<1$, which
  forces $\gamma=\gamma'$.
* *Decoupling.* The map $x\mapsto(\iota_1x,\iota_2x,\dots,\iota_nx)$ sends $\mathcal O$ onto a lattice
  $\Lambda\subset\mathbb R^{4n}$; write $\iota'=(\iota_2,\dots,\iota_n)$. Put
  $F(x,y)=\psi(x/N^2)\psi'(y/N^2)\sum_{p\in P}e\big((x\cdot\iota_1p+y\cdot\iota'p)/N\big)$, where $\psi'$ is the
  analogue of $\psi$ on $\mathbb R^{4n-4}$. For each fixed $y$, run Steps 2–4 of Prop. 4.7 in $x$ for
  $\psi(x/N^2)\sum_pc_p(y)e(x\cdot\iota_1p/N)$ with $c_p(y)=e(y\cdot\iota'p/N)$, $|c_p(y)|=1$. The Fourier
  support in $x$ and the sub-box sets do not depend on $y$. Multiply by $\psi'(y/N^2)^4$ and integrate in $y$. The
  proof of Lemma 4.6 works verbatim in $\mathbb R^{4n}$ for $\Lambda^*$-periodic sums, with $N^{8n}$ in place of
  $N^8$. It gives $E(P)\le CN^{2+\varepsilon}\sum_\beta E(P\cap\beta)$.
* Finish as in Thm 7.3, using cocompactness of $\iota_1\Gamma$ (CITED, classical). $\square$

**Corollary 7.6.** By Takeuchi's characterization [CITED], every cocompact arithmetic Fuchsian group (lifted to
$SL_2(\mathbb R)$) is commensurable, up to conjugation, with a group of Thm 7.3 or Prop. 7.5. Hence all of them satisfy
$E(\Gamma\cap B_N)=N^{4+o(1)}$. The non-cocompact arithmetic groups are commensurable with $SL_2(\mathbb Z)$ up to
conjugation, so they get $N^{13/3+o(1)}$ from Thm 6.1 and Prop. 7.4.

---------------------------------------------------------------------------------------------------------------------

## 8. Theorem C3 (configuration facts)

**Proposition 8.1 (C3a)** [PROVED]. If $X_M(\mathbb R)=\{\det g=1,\ \det(M-g)=1\}$ contains a line through rational
points $g_1\ne g_2$, then $D=\det M\in\{0,4\}$.

*Proof.* Put $W=g_2-g_1$. Since the line lies in $X_M(\mathbb R)$: $\det W=0$, $\langle g_1,W\rangle=0$ and
$\langle M-g_1,W\rangle=0$. Write $W=vw^T$ with $v,w$ rational. Lemma 2.2(3) gives $w^Tg_1^{-1}v=0=w^T(M-g_1)^{-1}v$.
So $x=g_1^{-1}v$ and $y=(M-g_1)^{-1}v$ both lie in the line $w^\perp$, i.e. $y=\lambda x$ with $\lambda\in\mathbb Q^\times$.
Let $h=g_1^{-1}(M-g_1)\in SL_2(\mathbb Q)$. Then $hy=x=\lambda^{-1}y$, so the eigenvalues of $h$ are
$\lambda^{\pm1}$. By Lemma 2.2(1), $D=2+\mathrm{tr}\,h=2+\lambda+\lambda^{-1}$. Thus $\lambda$ is a rational root of
the monic polynomial $X^2-(D-2)X+1$, so $\lambda\in\mathbb Z$ and $\lambda^{-1}\in\mathbb Z$, i.e. $\lambda=\pm1$ and
$D\in\{4,0\}$.
If three points of $X_M$ are collinear, the line meets both quadrics in three points. Restricted to the line, each
determinant is a polynomial of degree $\le2$ taking the value 1 three times, so the whole line lies in $X_M(\mathbb R)$.
$\square$

**Proposition 8.2 (C3b)** [PROVED].
$\sum_{M\ne0,\ D\in\{0,4\}}r(M)\le|\mathcal S_N|+32N^2\big(32(2+\log_2N)\big)^2$ and
$\frac{8}{3}(2N-4)^3\le\sum_{M\ne0,\ D\in\{0,4\}}r(M)^2\le C_\varepsilon N^{3+\varepsilon}$.

*Proof.*
* *Structure of the pairs.* $\det(g+g')=2+\mathrm{tr}(g^{-1}g')$. For $D\in\{4,0\}$, $\pm g^{-1}g'$ has trace 2, so
  $\pm g^{-1}g'=I+n$ with $n^2=0$.
  * If $n=0$: $g'=g$ (so $M=2g$) or $M=0$, which is excluded.
  * If $n\ne0$: $n=s\,u\bar u^T$ (Lemma 2.4), and $g$ and $\pm g'$ are distinct points of the line $\ell_{u,gu}$, whose
    step is $|u||gu|<2N$.
* *First moment.* By Lemma 2.4, $\#(\ell_{u,w}\cap\mathcal S_N)\le4N/(|u||w|)$ when the step is $<2N$. So the pairs
  number at most $2\sum_{|u||w|<2N}16N^2/(|u||w|)^2$, which Lemma 2.5(c) bounds as stated.
* *Second moment, upper bound.* Use Lemma 5.1.
* *Second moment, lower bound.* Take $M=mE_{11}$ with $0<|m|\le2N-4$. The pairs
  $\Big(\begin{pmatrix}a&\pm1\\\mp1&0\end{pmatrix},\begin{pmatrix}m-a&\mp1\\\pm1&0\end{pmatrix}\Big)$ with
  $|a|,|m-a|\le N-2$ show that $r(mE_{11})\ge2(2N-3-|m|)$. $\square$

**Corollary 8.3 (C3c).** $E(\mathcal S_N)=r(0)^2+\sum_{M\ne0,\ D\in\{0,4\}}r(M)^2+E_{\rm gen}$ with
$r(0)=|\mathcal S_N|$. So $E(\mathcal S_N)=|\mathcal S_N|^2+O(N^{3+\varepsilon})+E_{\rm gen}$, and
Conjecture 6.3 $\iff E_{\rm gen}\ll N^{4+\varepsilon}$. In the generic class every $X_M$ has no three collinear points,
and $r(M)\ll N^{1+\varepsilon}$.

**Remark 8.4 (BK Remark 6.1).** $r(M)\asymp N$ only when $M$ is an integer multiple of a rank-one matrix of bounded
norm. On average over the $\asymp N^2\log N$ rank-one $M$ with $\|M\|<2N$, $r(M)=O(\log N)$. The rank-one class
contributes $N^{3+o(1)}$, not "around $N^4$".

---------------------------------------------------------------------------------------------------------------------

## 9. C4 (stretch): what is missing

**Corrected target.** Running the layers of §6 only up to $\kappa_*$ gives the following.

> **Missing Lemma ML($\kappa_*$)** [OPEN]. There are $\kappa_*<1/3$ and $C$ such that
> $E(X''(\kappa_*)\cap\mathrm{Sh}_N)\le C N^{4+\kappa_*+\varepsilon}$ for every $\varepsilon>0$.
> ML($\kappa_*$) implies $E(\mathcal S_N)\ll N^{4+\kappa_*+2\varepsilon}$. The proof is §6 with the layers
> $\kappa_j=j\kappa_*/m$, stopped at $\kappa_m=\kappa_*$, and ML in place of (F4) for the deep part. Equivalently,
> $E(X''(\kappa))\ll N^{5-2\kappa-\eta}$ at $\kappa=(1-\eta)/3$ yields the exponent $4+(1-\eta)/3$, because
> $5-2\kappa-\eta=4+\kappa$ there. The same statements hold with BK's $X$.

A bound at exactly $\kappa=1/3$, however strong, does **not** improve 13/3 with this method: the layers with $\kappa$
just below $1/3$ cost $N^{4+\kappa}\to N^{13/3}$ by decoupling. NOTE C4 ("$E(X(1/3))\ll N^{11/3-\eta}$") and STATUS
l.370 should be read in the "near $1/3$" form above. Note also that $5-2\cdot\frac13=\frac{13}{3}$.

**Structure of the deep set** (facts proved here that an attack can use):
* $X''(\kappa)=\bigcup_{|u||w|<N^{1-\kappa}}\ell_{u,w}\cap\mathcal S_N$ (union over primitive $u,w$) is a union of
  $\ll N^{2-2\kappa}\log N$ rational unipotent lines. Each meets $\mathcal S_N$ in at most $4N/(|u||w|)$ points, and
  in $\asymp N/(|u||w|)\ge N^\kappa$ points when it passes within $N/2$ of the origin (Lemmas 2.4, 3.3).
* For $D\notin\{0,4\}$, each line $\ell_{u,w}$ meets $X_M$ in at most one point. On the line, $\det(M-g)=D-\langle M,g\rangle+1$
  and $\langle M,\cdot\rangle$ is affine, and the line is not contained in $X_M$ by Prop. 8.1. Hence
  $r_{X''}(M)\le\#\{(u,w):|u||w|<N^{1-\kappa},\ \ell_{u,w}\cap X_M\cap B_N\ne\emptyset\}$.
* The classes $D\in\{0,4\}$ contribute $\le N^{3+\varepsilon}$ for every subset (Prop. 8.2).
* So ML reduces to bounding $\sum_{D\notin\{0,4\}}r_{X''(\kappa_*)}(M)^2$ by $N^{4+\kappa_*}$. The trivial bound is
  $N^{5-2\kappa_*}$.

Heuristically, if the lines are additively independent, $E(X''(\kappa))\approx|X''|^2+N^3=N^{4-2\kappa+o(1)}+N^3$, far
below what ML needs. No proof was found.

Routes tried and abandoned, at the level of a sketch only (FAILED as methods, not as claims):
1. Decoupling on the deep set gives $N^{17/3}$, because whole lines sit in single slabs.
2. Counting line quadruples directly: $(N^{2-2\kappa})^4$ quadruples, with too little control on how many have
   solutions.
3. A uniform lattice-point bound $r(M)\le N^\theta(1+N/\|M_0\|)$ in the generic class would suffice, but it is a uniform
   point count on quadric surfaces in a skewed box, well beyond the divisor bound. OPEN.

---------------------------------------------------------------------------------------------------------------------

## 10. Numerics (NUMERICAL; evidence only)

Code is in `code/constructor/`. Compile with `gcc -O2 -o X X.c -lm`. Raw outputs are in
`/agent/work/sl2energy/constructor/*_run1.txt`.

* `identities.py` (sympy, exact) checks every polynomial identity used, I1–I9: polarisation, line identity, the divisor
  identity I3, $D(D-4)$ a square only for $D\in\{0,4\}$ (verified for $|D|\le10^6$), corrected (6.21) (and an instance
  where the printed sign fails), matrix determinant lemma, KAK trace formula, unipotent pairs, quaternion norm form.
  Prints `ALL IDENTITIES OK`.
* `xcount.c N kappa` computes $\#X(\kappa)$ (BK) and $\#X''(\kappa)$, and checks $X''\subset X$. For
  $N\in\{30,60,100\}$ and $\kappa\in\{0.1,0.2,1/3,0.5,0.7\}$ there were **0 violations** of $X''\subset X$ (Lemma 3.5).
  $\#X/(N^{2-\kappa}\log^2N)\le4.07$ and $\#X''/(N^{2-\kappa}\log N)\le7.9$ throughout. At these $N$, $X(1/3)$ is still
  almost all of $\mathcal S_N$ (60000 of 60260 at $N=100$), so this is only a sanity check.
* `rcheck.c N [1]` computes the exact $r(M)$ table.

| $N$ | $E$ | $E/\lvert\mathcal S_N\rvert^2$ | $\max_{M\ne0}r$ | $\sum_{D=0,M\ne0}r^2/N^3$ | $\sum_{D=4}r^2/N^3$ | collinear triples, $D\notin\{0,4\}$ |
|---|---|---|---|---|---|---|
| 10 | 2,435,844 | 7.24 | 63 | 185.8 | 287.5 | 0 / 1,895,824 |
| 14 | 10,337,412 | 7.74 | 109 | 214.9 | 359.2 | 0 / 11,275,984 |
| 20 | 45,261,972 | 8.15 | 161 | 231.3 | 404.6 | 0 / 69,906,944 |
| 28 | 193,276,980 | 8.54 | 257 | 252.3 | 469.3 | — |
| 36 | 516,551,508 | 8.71 | 353 | 254.3 | 476.6 | — |

  * The maximum of $r$ over $M\ne0$ is attained at $M=-2I$ (trace family, $\asymp N\log N$, Remark 5.3), except at
    $N=10$, where it is at another matrix of determinant 4.
  * $\sum_{D\in\{0,4\},M\ne0}r/(N^2\log^2N)$ falls from 32 to 27 (Prop. 8.2).
  * No collinear triple appears in the generic class (Prop. 8.1).
* `qenergy.c N m` computes the energy for $\mathcal O=\mathbb Z\langle1,i,j,ij\rangle\subset(-1,m)_{\mathbb Q}$ for
  $m=3$ (division algebra, discriminant 6) and $m=7$ (discriminant 14), with norm form
  $x_0^2+x_1^2-mx_2^2-mx_3^2$ and $\|\iota x\|^2=2(x_0^2+x_1^2+mx_2^2+mx_3^2)$:

| $N$ | 10 | 20 | 40 | 60 | 80 | 100 |
|---|---|---|---|---|---|---|
| $m=3$: $\#\Gamma_N/N^2$ | 1.32 | 0.93 | 0.89 | 1.00 | 1.00 | 1.00 |
| $m=3$: $E/\#^2$ | 6.13 | 7.77 | 7.75 | 8.34 | 8.58 | 8.60 |
| $m=7$: $\#\Gamma_N/N^2$ | 0.20 | 0.25 | 0.33 | 0.35 | 0.33 | 0.36 |
| $m=7$: $E/\#^2$ | 4.29 | 4.62 | 5.05 | 5.41 | 5.42 | 5.63 |

  Both are consistent with $E\asymp\#^2\asymp N^4$ (Thm 7.3). $\max_{M\ne0}r$ grows linearly ($504$ at $N=100$ for
  $m=3$), coming from the trace families $M=mI$; this is consistent with (F4).

---------------------------------------------------------------------------------------------------------------------

## 11. Novelty check (read-only web)

* **General web search**, including arXiv full text, with the query families:
  * "additive energy" "SL_2(Z)" norm ball;
  * "Beyond Expansion IV" "additive energy" full set / without excision;
  * integer matrices of determinant one, additive energy, decoupling;
  * exponents "13/3", "9/2", "N^5" with SL2 energy;
  * additive energy of Fuchsian or arithmetic lattices / quaternion orders;
  * 2024–2026 work on signature-(2,2) cone decoupling with lattice points;
  * representations of a matrix as a sum of two $SL_2(\mathbb Z)$ elements.

  Nothing gives a full-ball bound below the trivial $N^{5+\varepsilon}$, or any energy bound for cocompact arithmetic
  groups. The closest hits are unrelated: energies on spheres; sums of determinants over finite fields; counting
  matrices of given determinant; $L^2$-norms of $SL_2(\mathbb Z)$ matrices (arXiv:2609.21460); lattice-ball energies in
  high dimension (arXiv:2608.16444); quaternion sum-product.
* **Citations of arXiv:1310.7190**, from two open citation indexes with 13 and 10 records. The union agrees with
  STATUS.md, plus one new 2026 record, arXiv:2610.16530 (bounded continued fractions in $\mathbb Q(\sqrt{127})$). Its
  source was grepped: it cites BK only for trace results and contains no energy content.
* **Decoupling side.** Bourgain–Demeter's $l^2$ paper (arXiv:1403.5335, Thm 1.2) covers only the light cone (elliptic
  cross-section). For the signature-(2,2) cone the correct tool is $l^p$ decoupling, [GO]/[Oh-v2] building on
  Bourgain–Demeter J. Anal. Math. 2017, as BK used.
* **Conclusion.** No prior full-ball bound below $N^5$ was found in print. Folklore risk remains: C1 is a short
  combination of BK's own lemmas, together with (F4) and the layering.

---------------------------------------------------------------------------------------------------------------------

## 12. For the auditor

### 12.1 The five steps to check first
1. **Hypotheses of Theorem GO (Lemma 4.2, Prop. 4.3).**
   * $S^\natural$ is a conical surface, i.e. a cone over a hyperbolic paraboloid patch: Oh's model surface with
     $\mathcal N=-\begin{pmatrix}0&\frac12\\\frac12&0\end{pmatrix}$, and LP's full-rank homogeneous quadric of
     signature (2,2).
   * The explicit plates ($h=30$, $C=18$, centres at mid-height in $E_0'$) satisfy A1–A4, and the doubled plates
     overlap boundedly. Note that $2\Pi$ stays at distance $\ge11$ from the origin.
   * The dilation and isometry reductions, and the endpoint $p=4=2+4/(n-1)$ with $n=3$.
2. **The transference in Prop. 4.7.**
   * $\mathrm{supp}\hat F\subset\mathcal N_\delta$ with $\delta=5N^{-2}$, which uses $|g/N-m_g/N|\le4N^{-2}$.
   * $\Xi_\Pi*F=\Xi_\Pi*F_\Pi$ with $P_{i,\Pi}\subset N\cdot2\Pi$, which uses half-sides $\ge\delta/2>N^{-2}$.
   * Young and Hölder; the two-sided comparison $\|F_P\|_4^4\asymp N^8E(P)$ (Lemma 4.6).
3. **The slab lemma (Lemma 4.4) and the numeric bound (4.1),** $N^2|\det(x-y)|\le0.79$. Then collinearity
   (Lemma 2.3(b)) plus spacing (Lemma 3.4 or 3.5) give $|Y\cap\beta|\le1+2N^\kappa$ (Cor. 4.8).
4. **The counting lemmas.**
   * Lemma 3.3: $\#X''(\kappa)\ll N^{2-\kappa}\log N$. For BK's set, Lemma 3.2: primitive witnesses, the completion
     bound, the condition $H>K/2$.
   * Lemma 5.1: the J-trick when $p=0$; the case $R(a)=0$, which happens only for $D=4$, $a=p/2$.
5. **The bookkeeping in Thm 6.1.**
   * Layer $j$ uses spacing at $\kappa_j$ but size at $\kappa_{j-1}$, and $2\kappa_j-\kappa_{j-1}\le\frac13+\frac1{3m}$.
   * The family is decreasing, so the layers partition the shell.
   * The factors $(m+1)^3$ and $(1+\log_2N)^3$ from (F5).

### 12.2 Missing lemmas and risks
* **Lemma 4.2, part 2** is sketched rather than written out in full. It is the only routine but unwritten piece, and the
  constants may need adjusting. The literal form of A1 in [GO] is delicate at $\partial E_0$; this is avoided by
  choosing centres in $E_0'$.
* **C2** relies on classical citations (Q4, Takeuchi). The counting in Lemma 7.2 uses (Q4) only for the lower bound.
* **C4: ML($\kappa_*$)** (§9) is open.

*Process note:* no git operations were performed by this worker.
