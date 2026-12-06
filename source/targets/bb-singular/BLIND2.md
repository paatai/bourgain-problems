# bb-singular — BLIND2: blind reconstruction of T2 and T3

Protocol. This file was written by a blind reconstructor. Before the section
"Independent reconstruction" below was saved, no file under `targets/` or
`catalog/` was opened and no web search on these claims was made. The only
source consulted was J. Van Schaftingen, *Limiting Sobolev inequalities for
vector fields and canceling linear differential operators*, JEMS 15 (2013),
arXiv:1104.0192 (cited as [VS]: Def. 1.2, Props. 6.7, 6.9, 6.10 and the bound
(6.1)). Beyond that, the proofs use only standard facts: the spectral theorem,
the Hopf–Stiefel theorem (allowed by the task), and the fact that a real
polynomial that vanishes on a nonempty open set is identically zero.

## Independent reconstruction

### 0. Conventions

* A first-order homogeneous operator on $\mathbb R^n$ from $\mathbb R^m$ to
  $\mathbb R^l$ is $A(D)=\sum_j A_j\partial_j$ with $A_j\in\mathbb R^{l\times m}$.
  Its symbol is $A(\xi)=\sum_j\xi_jA_j$. We identify $A$ with the bilinear map
  $(\xi,v)\mapsto A(\xi)v$, so the space of such operators is
  $\mathcal A(n,m,l)\cong\mathbb R^{nml}$.
* $A$ is *elliptic* if $A(\xi)$ is injective for every $\xi\ne0$, that is, if
  the bilinear map $(\xi,v)\mapsto A(\xi)v$ is nonsingular.
* $A$ is *canceling* if $W(A):=\bigcap_{\xi\ne0}A(\xi)[\mathbb R^m]=\{0\}$.
  Since $A(\xi)[\mathbb R^m]^\perp=\ker A(\xi)^T$, we have
  $W(A)^\perp=\operatorname{span}\bigcup_{\xi\ne0}\ker A(\xi)^T$. So $A$ is
  canceling iff the left kernels $\ker A(\xi)^T$ ($\xi\ne0$) span
  $\mathbb R^l$. This gives a one-sided certificate: if the left kernels at
  finitely many points span $\mathbb R^l$, then $A$ is canceling.

### 1. T2: $l^*(n,m)=\max(n\#m,\,m+1)$ for all $n\ge2$, $m\ge1$

**Verdict: TRUE.** The particular cases also hold: $l^*(4,6)=8$, and
$l^*(n,m)=n\#m$ when $m<n$.

#### 1.1 Lower bound

(a) If $A$ is elliptic with values in $\mathbb R^l$, then $(\xi,v)\mapsto A(\xi)v$
is a nonsingular bilinear map $\mathbb R^n\times\mathbb R^m\to\mathbb R^l$, so
$l\ge n\#m$.

(b) If $A$ is elliptic, each $A(\xi)$ with $\xi\ne0$ is injective, so $l\ge m$.
If $l=m$, every $A(\xi)$ with $\xi\ne0$ is bijective, so
$W(A)=\mathbb R^m\neq\{0\}$ (because $m\ge1$) and $A$ is not canceling. Hence a
canceling elliptic operator needs $l\ge m+1$.

Therefore $l^*(n,m)\ge\max(n\#m,m+1)$. This sharpens [VS, Prop. 6.9]
($\dim E>\dim V$ and $\dim E\ge n$), because $n\#m\ge\max(n,m)$.

#### 1.2 Upper bound (genericity argument)

Fix $K\ge\max(n\#m,m+1)$ and write $\mathcal A:=\mathcal A(n,m,K)$. We show
that canceling elliptic operators into $\mathbb R^K$ exist. In fact they form
an open dense subset of the elliptic ones.

**Step 1: the cancellation defect is cut out by polynomial equations in $A$.**
For $A\in\mathcal A$, $e\in\mathbb R^K$ and $I\subset\{1,\dots,K\}$ with
$|I|=m+1$, put
$$p_{A,e,I}(\xi):=\det\big([A(\xi)\,|\,e]_I\big),$$
the determinant of the rows indexed by $I$ of the $K\times(m+1)$ matrix
$[A(\xi)\,|\,e]$. Expanding along the last column gives
$$p_{A,e,I}(\xi)=\sum_{r\in I}\varepsilon_{I,r}\,e_r\,\det A(\xi)_{I\setminus\{r\}},\qquad\varepsilon_{I,r}\in\{\pm1\}.$$
So $p_{A,e,I}$ is a homogeneous polynomial of degree $m$ in $\xi$. Its
coefficients are linear in $e$ and are homogeneous polynomials of degree $m$ in
the entries of $A$. Let $\Lambda_A:\mathbb R^K\to\mathbb R^N$ send $e$ to the
list of all coefficients of all the $p_{A,e,I}$. Then $\Lambda_A$ is linear,
and its matrix $M(A)$ has entries that are homogeneous of degree $m$ in $A$.

**Lemma 1.** If $A$ is elliptic, then $\ker\Lambda_A=W(A)$.

*Proof.* Fix $\xi\ne0$. Then $A(\xi)$ has rank $m$, so
$e\in A(\xi)[\mathbb R^m]$ iff $\operatorname{rank}[A(\xi)|e]\le m$, iff all
$(m+1)$-minors of $[A(\xi)|e]$ vanish, iff $p_{A,e,I}(\xi)=0$ for all $I$.
Hence $e\in W(A)$ iff every $p_{A,e,I}$ vanishes on the dense set
$\mathbb R^n\setminus\{0\}$, iff every $p_{A,e,I}$ is the zero polynomial, iff
$\Lambda_Ae=0$. $\square$

**Lemma 2.** There is an $A_0\in\mathcal A$, not necessarily elliptic, such that
$\Lambda_{A_0}$ is injective.

*Proof.* Identify $\mathbb R^m$ with the real polynomials in one variable $z$
of degree $\le m-1$, identify $\mathbb R^{m+1}$ with those of degree $\le m$, and
write $\mathbb R^K=\mathbb R^{m+1}\times\mathbb R^{K-m-1}$. Set
$$A_0(\xi)v:=\big((\xi_1+\xi_2z)\,v(z),\,0\big).$$
This is where $n\ge2$ is used. Let $e=(p,w)\ne0$.

* If $w\ne0$, take $\xi=e_1$. Then $A_0(e_1)v=(v,0)$ has rank $m$, and its image
  lies in $\mathbb R^{m+1}\times\{0\}$, which does not contain $e$. So
  $\operatorname{rank}[A_0(e_1)|e]=m+1$.
* If $w=0$, then $p\ne0$ has at most $m$ real roots. Choose $a$ with
  $p(a)\ne0$ and take $\xi=-a e_1+e_2$. Then $A_0(\xi)v=((z-a)v,0)$ has rank $m$,
  and its image is the set of polynomials of degree $\le m$ that vanish at $a$,
  which does not contain $p$. So $\operatorname{rank}[A_0(\xi)|e]=m+1$.

In both cases some $(m+1)$-minor of $[A_0(\xi)|e]$ is nonzero at some point
$\xi$, so some $p_{A_0,e,I}$ is a nonzero polynomial, and $\Lambda_{A_0}e\ne0$.
$\square$

**Lemma 3.** The set $\mathcal U\subset\mathcal A$ of elliptic operators is
open, and it is nonempty iff $K\ge n\#m$.

*Proof.* $A\in\mathcal U$ iff
$\mu(A):=\min\{|A(\xi)v|:|\xi|=|v|=1\}>0$, and
$|\mu(A)-\mu(A')|\le\|A-A'\|:=\max_{|\xi|=|v|=1}|(A-A')(\xi)v|$, so
$\mathcal U$ is open. Every element of $\mathcal U$ is a nonsingular bilinear
map into $\mathbb R^K$. Conversely, if $B$ is a nonsingular bilinear map into
$\mathbb R^{n\#m}$ and $K\ge n\#m$, then composing $B$ with an inclusion
$\mathbb R^{n\#m}\hookrightarrow\mathbb R^K$ gives an element of $\mathcal U$.
$\square$

**Conclusion.** By Lemma 2, $M(A_0)$ has rank $K$, so some $K\times K$ minor
$P(A)$ of $M(A)$ satisfies $P(A_0)\ne0$. Then $P$ is a nonzero polynomial on
$\mathcal A\cong\mathbb R^{nmK}$, so its zero set has empty interior. Because
$K\ge n\#m$, Lemma 3 says $\mathcal U$ is a nonempty open set, so there is an
$A\in\mathcal U$ with $P(A)\ne0$. For this $A$, $\Lambda_A$ is injective, and
Lemma 1 gives $W(A)=\ker\Lambda_A=\{0\}$. So $A$ is elliptic and canceling,
with values in $\mathbb R^K$. Taking $K=\max(n\#m,m+1)$ gives
$l^*(n,m)\le\max(n\#m,m+1)$, which together with 1.1 proves T2. $\blacksquare$

**Refinements.**

* *Open and dense.* The elliptic operators that are not canceling form the set
  $\mathcal U\cap\{\operatorname{rank}M(A)<K\}$. This set is relatively closed
  in $\mathcal U$ and is contained in $\{P=0\}$. So for every
  $K\ge\max(n\#m,m+1)$, the canceling operators are open and dense in
  $\mathcal U$.
* *Constructive version.* $P$ is homogeneous of degree $mK$. So for any
  nonsingular bilinear $B$ into $\mathbb R^K$, $\varepsilon\mapsto
  P(B+\varepsilon A_0)$ is a polynomial whose $\varepsilon^{mK}$-coefficient is
  $P(A_0)\ne0$, and it has only finitely many roots. Also
  $\mu(B+\varepsilon A_0)\ge\mu(B)-|\varepsilon|\|A_0\|$. Hence
  $B+\varepsilon A_0$ is elliptic and canceling for every sufficiently small
  $\varepsilon\ne0$.

#### 1.3 Consequences

(i) **If $m<n$, then $l^*(n,m)=n\#m$.** For $v_0\ne0$ the map
$\xi\mapsto B(\xi,v_0)$ is injective, so $n\#m\ge n\ge m+1$.

(ii) **$l^*(4,6)=8$.**

* *Upper bound $4\#6\le8$:* for $\xi\in\mathbb H$ and $a,b\in\operatorname{Im}\mathbb H$,
  the map $(\xi,(a,b))\mapsto(\xi a,\xi b)\in\mathbb H^2$ is nonsingular
  because $|\xi a|=|\xi||a|$.
* *Lower bound $4\#6\ge8$:* $n\#m\ge\max(n,m)=6$. By Hopf–Stiefel, a
  nonsingular bilinear map $\mathbb R^4\times\mathbb R^6\to\mathbb R^k$ forces
  $\binom ki$ to be even for $k-6<i<4$. For $k=6$ this fails at $i=2$
  ($\binom62=15$), and for $k=7$ it fails at $i=2$ ($\binom72=21$). For $k=8$
  the only index is $i=3$, and $\binom83=56$ is even.

So $4\#6=8$ and $l^*(4,6)=\max(8,7)=8$. This improves the lower bound in
$7\le l^*(4,6)\le8$ [VS, (6.1) and the discussion after Prop. 6.9] to equality.

An explicit extremal operator is $A(\xi)(a,b)=(\xi a,\xi b)$ with
$a,b\in\operatorname{Im}\mathbb H$, which is two copies of [VS, Prop. 6.10].

* *Elliptic:* $|A(\xi)(a,b)|=|\xi|\,|(a,b)|$.
* *Canceling:* $\operatorname{Re}(\bar\xi\,\xi a)=|\xi|^2\operatorname{Re}a=0$,
  so $\xi\operatorname{Im}\mathbb H\subset\xi^\perp$, with equality by
  dimension count. Hence $A(\xi)[\mathbb R^6]=\xi^\perp\times\xi^\perp$, and
  $\bigcap_{\xi\ne0}\xi^\perp=\{0\}$.

(iii) **$n=2$.** $l^*(2,m)=m+1$ for all $m$, since $2\#m\in\{m,m+1\}$. The
operator $A(\xi)v=(\xi_1+\xi_2z)v(z)$ attains it.

* *Elliptic:* $\mathbb R[z]$ has no zero divisors.
* *Canceling:* a polynomial of degree $\le m$ that is divisible by $z-a$ for
  every $a$ is $0$.

This is consistent with [VS], where Prop. 6.7 is noted to be optimal for $n=2$.

#### 1.4 Remark: appending rows to an optimal nonsingular map does not suffice

Take $(n,m)=(2,4)$ and let $B(\xi)=\xi_1I+\xi_2J$, where $J$ is the complex
structure on $\mathbb C^2=\mathbb R^4$. This map is optimal, since $2\#4=4$.
Every operator $A(\xi)v=(B(\xi)v,\lambda(\xi,v))$ into $\mathbb R^5$, with
$\lambda$ bilinear, is elliptic but **not** canceling.

Indeed, $A(\xi)[\mathbb R^4]$ is the graph of
$\varphi_\xi:=\lambda(\xi,\cdot)\circ B(\xi)^{-1}$. Write
$\lambda(\xi,\cdot)=\xi_1\alpha+\xi_2\beta$ and $\xi=(\cos\theta,\sin\theta)$.
Then
$$\varphi_\xi=\tfrac12(\alpha-\beta J)+\tfrac12\cos2\theta\,(\alpha+\beta J)+\tfrac12\sin2\theta\,(\beta-\alpha J).$$
So $(u,\varphi_0(u))\in W(A)$ for every $u\in\ker(\alpha+\beta J)\cap\ker(\beta-\alpha J)$,
and $\dim W(A)\ge2$. Exact computation gives $\dim W(A)^\perp=3$ for random
integer $\alpha,\beta$.

So a correct upper-bound proof must be allowed to modify the nonsingular map
itself, which 1.2 does by a generic perturbation.

#### 1.5 Computational sanity checks

These use exact rational arithmetic; the scripts are kept outside the
repository. The canceling certificate is the one from Section 0: exact left
kernels at integer points spanning $\mathbb Q^K$.

* **The $(4,6)\to\mathbb R^8$ operator of 1.3(ii):** the minimal singular
  value on the unit sphere is $1$, and the left kernels at 8 random integer
  points span $\mathbb Q^8$. So it is canceling.
* **The operator $(\xi a,\xi b)$ with $a\in\mathbb H$ and $b\in\operatorname{span}\{1,i\}$:**
  it is elliptic, but its left kernels span only 4 dimensions. So
  $W=\mathbb H\times\{0\}$, as predicted.
  * Random rational perturbations of size about $0.06$ become canceling.
  * So does $B+\varepsilon A_0$ for $\varepsilon=10^{-1},10^{-2},10^{-3}$.
* **The $(2,4)\to\mathbb R^5$ example:** for $B$ = complex multiplication plus
  a zero row, $B+\varepsilon A_0$ has exact $\dim W^\perp=5$ for
  $\varepsilon=10^{-1},10^{-2}$. So it is canceling.
* **Polynomial multiplication $(2,m)\to\mathbb R^{m+1}$, $m=1,\dots,6$:**
  exact $\dim W^\perp=m+1$, so it is canceling.
* **Remark 1.4:** exact $\dim W^\perp=3$ for five random choices of
  $(\alpha,\beta)$.
* **Hopf–Stiefel for $(4,6)$:** the only admissible $k\in[6,8]$ is $k=8$.

### 2. T3: spaces of matrices generated by their singular elements

Notation and terms used throughout this section:

* $V\subset\mathbb R^{n\times n}$ is a linear subspace, and
  $S(V):=\{A\in V:\det A=0\}$.
* "$V$ is generated" means $\operatorname{span}S(V)=V$.
* An *affine hyperplane of $V$* is a set $a+H$, where $a\in V$ and $H\subset V$
  is a linear subspace of codimension one in $V$.
* "A linear space $L$ of matrices with no nonzero real eigenvalue" means that
  $L$ is a linear subspace of $\mathbb R^{n\times n}$ and no $X\in L$ has a real
  eigenvalue $\lambda\ne0$.

#### 2.1 (O1)

**Verdict: TRUE.**

**Claim.** The following are equivalent:

* (a) $V$ is not generated.
* (b) $V$ contains an affine hyperplane of $V$, not through $0$, that consists
  of invertible matrices.
* (c) $V=\mathbb RA_0+H$, where $A_0$ is invertible and $A_0^{-1}H$ is a linear
  space with no nonzero real eigenvalue.

**(a)⇒(b).** Since $\operatorname{span}S(V)\ne V$, we have $V\ne\{0\}$, and
$\operatorname{span}S(V)$ lies in some linear hyperplane $H$ of $V$. Pick
$A_0\in V\setminus H$. Then $A_0+H\subset V\setminus H\subset V\setminus S(V)$,
so $A_0+H$ consists of invertible matrices. It avoids $0$ because $A_0\notin H$.

**(b)⇒(c).** Write the hyperplane as $a+H$, with $H$ a linear hyperplane of $V$
and $a\notin H$. Set $A_0:=a$; it is invertible, and $V=\mathbb RA_0\oplus H$.
Let $L:=A_0^{-1}H$, which is linear. Suppose some $X=A_0^{-1}h\in L$ had a real
eigenvalue $\lambda\ne0$, say $Xv=\lambda v$ with $v\ne0$. Then
$A_0-\lambda^{-1}h=A_0(I-\lambda^{-1}X)$ kills $v$. So the element
$A_0+(-\lambda^{-1}h)$ of $a+H$ is singular, a contradiction.

**(c)⇒(a).** $I$ has eigenvalue $1$, so $I\notin A_0^{-1}H$, that is,
$A_0\notin H$. Hence $H$ is linear and $V=\mathbb RA_0\oplus H$. For $t\ne0$
and $h\in H$, write $tA_0+h=tA_0(I+X)$ with $X:=t^{-1}A_0^{-1}h\in L$. Then
$I+X$ is invertible, because $-1$ is not an eigenvalue of $X$. So $S(V)\subset H$,
a proper subspace, and $V$ is not generated. $\square$

**Remarks.**

* If $V$ is not generated, then $S(V)\subset H$ and every translate
  $tA_0+H$ with $t\ne0$ lies in $GL_n$. Equivalently, there is a nonzero linear
  functional $\phi$ on $V$ with $\det A\ne0$ whenever $\phi(A)\ne0$.
* Edge cases: $V=\{0\}$ is generated and has no hyperplanes. $V=\mathbb RA_0$
  with $A_0$ invertible is not generated; there $H=\{0\}$ and $L=\{0\}$.
* "Affine hyperplane" must mean a hyperplane of $V$. For $n\ge2$, the singular
  matrices span $\mathbb R^{n\times n}$, so no affine hyperplane of
  $\mathbb R^{n\times n}$ avoiding $0$ consists of invertible matrices.

#### 2.2 (O2)

**Verdict: TRUE, including sharpness.**

**Key lemma.** If $L\subset\mathbb R^{n\times n}$ is a linear subspace with no
nonzero real eigenvalue, then $\dim L\le\binom n2$.

*Proof.* A nonzero symmetric matrix has a nonzero real eigenvalue, by the
spectral theorem. So $L\cap\mathrm{Sym}_n=\{0\}$, and
$\dim L\le n^2-\frac{n(n+1)}2=\frac{n(n-1)}2$. $\square$

**Proof of O2.** If $V$ is not generated, then by O1 we have
$V=\mathbb RA_0\oplus H$, where $L=A_0^{-1}H$ satisfies the key lemma. So
$\dim V=1+\dim L\le\binom n2+1$. Contrapositively, $\dim V\ge\binom n2+2$
implies that $V$ is generated. $\square$

**Sharpness.** Take $V=\mathbb RI\oplus\mathrm{Skew}_n$, which has dimension
$\binom n2+1$. For $t\ne0$ and $K$ skew, the eigenvalues of $K$ are purely
imaginary, so
$\det(tI+K)=t^{\,n-2r}\prod_j(t^2+\mu_j^2)\ne0$. Hence
$S(V)\subset\mathrm{Skew}_n$, and $V$ is not generated.

* An alternative example: $V=\{tI+N:\ N\text{ strictly upper triangular}\}$,
  where $\det(tI+N)=t^n$.
* For $n=1$ the statement is vacuous, and $V=\mathbb R$ is the sharp example.

#### 2.3 (O3)

**Verdict: TRUE.**

**Claim.** Let $n$ be odd and suppose $V$ contains an invertible matrix. Then
$V$ is not generated iff $S(V)$ is exactly a linear hyperplane of $V$.

**(⇐)** If $S(V)=H$ is a linear hyperplane, then
$\operatorname{span}S(V)=H\ne V$. This direction holds for every $n$.

**(⇒)** By O1, $V=\mathbb RA_0\oplus H$ with $S(V)\subset H$, where
$L=A_0^{-1}H$ has no nonzero real eigenvalue. Let $h\in H$. The characteristic
polynomial of $X=A_0^{-1}h\in L$ has odd degree $n$, so it has a real root,
and that root must be $0$. So $X$ is singular, and so is $h=A_0X$. Thus
$H\subset S(V)$, and $S(V)=H$. $\square$

* The hypothesis "$V$ contains an invertible matrix" is implied by either side
  of the equivalence.
* *Oddness is necessary.* For even $n=2k$, let $J$ satisfy $J^2=-I$ and take
  $V=\mathbb RI\oplus\mathbb RJ$. Then $\det(sI+tJ)=(s^2+t^2)^k$, so
  $S(V)=\{0\}$. This $V$ is not generated, yet $\{0\}$ is not a hyperplane of
  the 2-dimensional $V$.

#### 2.4 (O6)

**Verdict: TRUE.**

For $n=2$, $\det$ is a quadratic form on $\mathbb R^{2\times2}$, of signature
$(2,2)$. Let $q:=\det|_V$, with polar form $b$. Then $S(V)=\{q=0\}$. There are
three exhaustive cases.

* **$q\equiv0$.** Then $S(V)=V$, so $V$ is generated.
* **$q$ indefinite.** Diagonalize
  $q=\sum_{i\le p}x_i^2-\sum_{j\le r}y_j^2$ in a $b$-orthogonal basis
  $(e_i,f_j,g_k)$ of $V$, where the $g_k$ span the radical and $p,r\ge1$. The
  vectors $e_i\pm f_1$, $f_j\pm e_1$ and $g_k$ are isotropic. They span $V$,
  since $e_i=\frac12[(e_i+f_1)+(e_i-f_1)]$ and
  $f_j=\frac12[(f_j+e_1)+(f_j-e_1)]$. So $V$ is generated.
* **$q$ semidefinite and $q\not\equiv0$**, say $q\ge0$. Cauchy–Schwarz,
  $b(x,y)^2\le q(x)q(y)$, shows that $q(x)=0$ implies $b(x,\cdot)=0$. So
  $S(V)=\operatorname{rad}q$, a linear subspace that is proper because
  $q\not\equiv0$. So $V$ is not generated.

Hence $V$ is generated iff $q\equiv0$ or $q$ is indefinite. $\square$

**Consistency with O1–O3.** Because $\det$ has signature $(2,2)$, a semidefinite
subspace has dimension $\le2=\binom22+1$. There are two non-generated types:

* $\mathbb RI\oplus\mathbb RJ$, where $q$ is definite. This case shows that O3
  fails for $n=2$.
* $\mathbb RI\oplus\mathbb R\begin{psmallmatrix}0&1\\0&0\end{psmallmatrix}$,
  where $q=s^2$ and $S(V)$ is a hyperplane.

### 3. Blind verdicts (before reading the constructor's file)

| Claim | Verdict | Method |
|---|---|---|
| T2: $l^*=\max(n\#m,m+1)$ | TRUE | lower bound by nonsingularity plus $l=m$ never canceling; upper bound by the polynomial (Zariski-open) description of cancellation, using the witness $A_0$ |
| T2: $l^*(4,6)=8$ | TRUE | Hopf–Stiefel gives $4\#6=8$; explicit operator $(\xi a,\xi b)$ |
| T2: $l^*=n\#m$ for $m<n$ | TRUE | $n\#m\ge n\ge m+1$ |
| T3 (O1) | TRUE | linear algebra; $I+X$ is invertible iff $-1\notin\operatorname{spec}X$ |
| T3 (O2) | TRUE, sharp | $L\cap\mathrm{Sym}_n=0$; example $\mathbb RI\oplus\mathrm{Skew}_n$ |
| T3 (O3) | TRUE | an odd-degree characteristic polynomial has a real root |
| T3 (O6) | TRUE | null cone of an indefinite form spans; semidefinite null set is the radical |

## Comparison and rating

This section was written after the section above had been saved. Only then was
`CONSTRUCTOR.md` read: §§0–7, §9, §10 and Appendix A. The relevant parts are
§§2–4 and §6 for T2, and §7 for T3. The constructor's scripts were not opened.

### Ratings

| Item | Claim | Constructor's proof | BLIND2 proof | Note |
|---|---|---|---|---|
| T2: $l^*(n,m)=\max(n\#m,m+1)$, $n\ge2$, $m\ge1$ | **VALID** | **VALID** (Cor. 2.5; Lemmas 3.1, 3.2; Prop. 3.3; Thm 4.1; Lemma 6.1) | **VALID** | same strategy and same witness, in dual language |
| T2: $l^*(4,6)=8$ | **VALID** | **VALID** (minor display gap) | **VALID** | the $k=6$ parity check is only in the script |
| T2: $l^*=n\#m$ for $m<n$ | **VALID** | **VALID** (simpler than BLIND2) | **VALID** | |
| T3 (O1) | **VALID** | **VALID** (stated over any field) | **VALID** | |
| T3 (O2): threshold $\binom n2+2$ over $\mathbb R$, and sharpness | **VALID** | **VALID** | **VALID** | |
| T3 (O2) add-ons: threshold over arbitrary fields; boundary classification at $\dim=\binom n2+1$ | not reconstructed | **UNSURE** (cited; not checked here) | — | the reduction step is correct |
| T3 (O3) | **VALID** | **VALID** (minor edge case in an add-on corollary) | **VALID** | $n=1$ |
| T3 (O6) | **VALID** | **VALID** | **VALID** | |

### Discrepancies

No discrepancy affects the truth of any of the six reconstructed claims. Four
points are worth recording.

1. **T2 with $m<n$: the constructor's argument is simpler.** It is Thm B(ii) and
   is correct. If $m<n$, every $M_c\in\mathbb R^{m\times n}$ has a nonzero
   kernel vector $\xi$. Then $c\perp A(\xi)[\mathbb R^m]$, so the orthogonal
   complements span $\mathbb R^l$. Hence every first-order operator from
   $\mathbb R^m$ is canceling, elliptic or not, and $l^*=n\#m$ follows with no
   genericity argument. BLIND2 got the same result from the general formula
   ($n\#m\ge n\ge m+1$) and missed this shortcut.
2. **$l^*(4,6)=8$: the written justification shows only $k=7$ and $k=8$.** It is
   Thm B(iii), which shows $\binom72=21$ odd and $\binom83=56$ even.
   * $4\circ6$ is the *least* admissible $k$, and $n\#m\ge6$ only rules out
     $k<6$.
   * So $k=6$ must also be excluded ($\binom62=15$ odd). Without that,
     $4\#6=6$ is not excluded, and $\max(n\#m,7)$ would give only $7$.
   * This check appears in the constructor's computation log (§9,
     `symbolic_checks` (1): "$4\circ6=8$"), not in the text.

   This is a display gap, not an error.
3. **O3 add-on corollary: an $n=1$ edge case.** The corollary reads "if
   $\det|_V$ is irreducible over $\mathbb R$ then $V$ is generated", and its
   proof asserts that "an irreducible $\det|_V$ has degree $n\ge3$".
   * This fails for $n=1$: for $V=\mathbb R$, $\det|_V=x$ is irreducible, but $V$
     is not generated.
   * The corollary is correct for odd $n\ge3$, and the O3 equivalence itself is
     correct for $n=1$.
   * Likewise, O4′(b) should read "odd $n\ge3$", since Lemma A.5 assumes
     $n\ge2$.

   This is outside the claims assigned to BLIND2.
4. **Cited-only parts were not re-verified here.** These are:
   * O2 over arbitrary fields (de Seguins Pazzis Thm 1 / Quinlan);
   * the O2 boundary classification (de Seguins Pazzis Cor. 8);
   * B(v) for $\min(n,m)\le9$ (Shapiro's Lemma 9, a secondary source);
   * B(vi) (Adams' vector-field theorem).

   They are marked UNSURE (cited) only because this reconstruction did not
   check the sources. Nothing in them looked wrong.

### How the two T2 proofs relate

* **Lower bound.** The content is identical. The constructor uses Lemma 2.2(b)
  and Lemma 2.4 in the language of subspaces $\mathcal M\subset\mathbb R^{m\times n}$:
  (N) means nonsingular, and $\dim=m$ rules out (S). BLIND2 uses §1.1 in
  operator language.
* **Dictionary.** The constructor sets
  $\mathcal M_A=\{M_c:\ M_c\xi=A(\xi)^Tc\}$. It shows that elliptic ⟺ (N) and
  canceling ⟺ (S) (Lemma 6.1). The argument is checked and correct, including
  the case where $c\mapsto M_c$ is not injective; there, $\ker\pi\subset Z$
  because $0$ is non-injective. BLIND2 works directly with
  $W(A)=\bigcap_\xi A(\xi)[\mathbb R^m]$.
* **Polynomial certificate.**
  * Constructor: maximal minors $\nu_s$ of $(m+1)$-subtuples, with
    $\sum_s\nu_s(\xi)M_s\xi=0$ (Lemma 3.1(a); the sign $(-1)^{s+m+1}$ is
    checked). Independence of the $\nu_s$ gives (S) *without* (N)
    (Lemma 3.1(b)). The polynomial is
    $p_l=\prod_k q(M_1,\dots,M_m,M_k)$.
  * BLIND2: the linear map $\Lambda_A$ built from all $(m+1)$-row minors of
    $[A(\xi)|e]$. It needs ellipticity to get $\ker\Lambda_A=W(A)$ (Lemma 1).
    This costs nothing, because the argument runs inside the elliptic set.
  * For $K=m+1$, the constructor's $\nu(\xi)$ is exactly the cofactor vector
    spanning $\ker A(\xi)^T$ in BLIND2.
* **Witness.** The constructor's bidiagonal tuple
  $E_s\xi=\xi_1e_s+\xi_2e_{s-1}$ (Lemma 3.2; block-triangular minors
  $\pm\xi_1^{s-1}\xi_2^{m+1-s}$, checked) corresponds under the dictionary to
  BLIND2's polynomial-multiplication operator
  $A_0(\xi)v=(\xi_1+\xi_2z)v(z)$, because $u^TE_s\xi=\xi_1u_s+\xi_2u_{s-1}$.
  It is the same object.
* **Genericity and explicit perturbation.** Both proofs use the same ingredients:
  ellipticity/(N) is open with the same Lipschitz modulus, and a nonzero
  polynomial has a zero set with empty interior.
  * Constructor (Cor. 4.3): at most $(l-m)m(m+1)$ bad $\varepsilon$ in
    $0<|\varepsilon|<\mu(\mathbf A)$.
  * BLIND2: $B+\varepsilon A_0$ works for all small $\varepsilon\ne0$, with at
    most $mK$ bad values.

  These are equivalent.
* **Why perturbation is needed.** The constructor gives square cases
  (Remarks 3.5 and 4.4: restrictions of $\mathbb H$ and $\mathbb O$). BLIND2
  gives a rectangular one (Remark 1.4): for $(2,4)$, appending *any* row to
  $\mathbb C^2$-multiplication leaves $\dim W=2$. The two are consistent and
  complementary.
* **$(4,6)$ upper bound.** The constructor cites Van Schaftingen, or restricts
  octonion multiplication. BLIND2 gives the explicit pair $(\xi a,\xi b)$
  (two copies of [VS, Prop. 6.10]) and certifies cancellation in exact
  arithmetic.

### How the two T3 proofs relate

* **O1.** Same proof. The constructor states it over any field, which is
  correct because the scaling step only uses eigenvalues $\lambda\in\mathbb K$.
* **O2.** Same proof over $\mathbb R$ ($L\cap\mathrm{Sym}_n=0$). The constructor
  adds:
  * sharpness over every field with $\mathbb KI\oplus NT_n$ (correct);
  * that $\mathbb RI\oplus\mathrm{Skew}_n$ satisfies (N) (correct:
    $\eta^T(\eta\xi^T-\xi\eta^T)\xi=|\eta|^2|\xi|^2-(\eta\cdot\xi)^2$);
  * the cited add-ons, rated UNSURE above.
* **O3.** Same proof. The constructor uses a real root $t_h$ of
  $\det(h+tA_0)$, which is forced to be $0$; BLIND2 uses a real root of the
  characteristic polynomial of $A_0^{-1}h$, which must be $0$. The add-on
  "$\det|_V$ then has a real linear factor" is correct.
* **O6.** Same proof. The constructor adds "$\dim V\ge3$ ⇒ generated", via
  signature $(2,2)$ (correct; it matches BLIND2's consistency remark).

### Constructor items outside the assigned list (quick check)

| Item | Rating | Why |
|---|---|---|
| B(iv): $l^*=n+m-1$ when $\binom{n+m-2}{n-1}$ is odd | VALID | $(x+y)^{n+m-2}=\binom{n+m-2}{n-1}x^{n-1}y^{m-1}$ in $\mathbb F_2[x,y]/(x^n,y^m)$, $(x+y)^k=0$ is monotone in $k$, plus Hopf–Stiefel and [VS, (6.1)] |
| B(v): $(n,1)$, $(2,m)$, $(4,3)$, $(8,7)$, $(3,4)$ | VALID | |
| B(v): the general $\min(n,m)\le9$ statement | UNSURE | cited from a secondary source |
| B(vi) | VALID modulo Adams | the step from a bilinear map to $n-1$ vector fields is correct |
| O4′(a) | VALID | |
| O4′(b) | VALID for odd $n\ge3$ | relies on the standard resultant and plane-curve intersection facts; the curve $\det(xI+yP-zC)=\prod(x-c_iz)+(-1)^{n-1}y^n$ and its smoothness were checked |
| O4′(c) | VALID | |
| O5 (Prop. 3.4) | VALID | it is the subspace-language twin of BLIND2 Lemma 1 |

### Bottom line

T2 is VALID, including $l^*(4,6)=8$ and $l^*=n\#m$ for $m<n$. T3 (O1), (O2)
with sharpness, (O3) and (O6) are VALID. The constructor's written proofs of
all of these are VALID. The only blemishes are the two minor ones in
discrepancies 2 and 3, and both are outside the core claims or in the display
only.
