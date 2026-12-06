# BLIND1 — blind reconstruction, target `bb-singular`

Project BOURGAIN72 (owner: Paata Ivanisvili). Source of the problem: J. Bourgain and
H. Brezis, J. Eur. Math. Soc. 9 (2007), Section 5.

Protocol note. The section "Independent reconstruction" below was written and saved
*before* any file under `targets/` or `catalog/` was opened, and without any web search
on this claim. Only standard textbook facts are used. The section "Comparison and rating"
was appended afterwards.

---

## Independent reconstruction

### Statement

A family $L^{(1)},\dots,L^{(r)}$ of real $n\times n$ matrices is *admissible* if

* (5.29) for all nonzero $\xi,\eta\in\mathbb R^n$ there is an $s$ with $\langle L^{(s)}\xi,\eta\rangle\neq 0$;
* (5.30) $\det L^{(s)}=0$ for every $s$.

$r(n)$ is the least size of an admissible family. $n\#n$ is the least $k$ for which there is a
bilinear map $B:\mathbb R^n\times\mathbb R^n\to\mathbb R^k$ with $B(\xi,\eta)\ne0$ whenever
$\xi\ne0\ne\eta$ (a *nonsingular* bilinear map).

> **Theorem.** For every $n\ge 2$, $\;r(n)=\max(n\#n,\;n+1)$.

> **Corollary** (using the classical theorem that a nonsingular bilinear map
> $\mathbb R^n\times\mathbb R^n\to\mathbb R^n$ exists iff $n\in\{1,2,4,8\}$: H. Hopf (1940) for
> "$n$ is a power of 2", Bott–Milnor and Kervaire (1958) / J. F. Adams (1960) for the full
> statement). For $n\in\{2,4,8\}$ we have $r(n)=n+1$. For every other $n\ge3$ we have
> $r(n)=n\#n\ \ (\ge n+1)$.

The proof of the Theorem itself does **not** use the classical theorem. It is needed only
for the Corollary, where it gives $n\#n=n\iff n\in\{1,2,4,8\}$.

Plan. §1 proves the lower bound, which is elementary. §2 proves the upper bound. In §2 we
show that some nonsingular map into $\mathbb R^k$, $k=\max(n\#n,n+1)$, has a basis of
*singular* matrices in the linear span of its component matrices. A plain change of basis
in the target fails for natural examples (Remark 2.2). It works after a small explicit
perturbation, and a polynomial-identity argument shows this (Prop. 2.5). §4 adds explicit
examples and sanity checks.

### 0. Notation and dictionary

$\langle\cdot,\cdot\rangle$ and $|\cdot|$ are the standard inner product and norm, and
$e_1,e_2,\dots$ are standard basis vectors.

**Dictionary.** For a family $\mathbf L=(L^{(1)},\dots,L^{(k)})$ put
$$B_{\mathbf L}(\xi,\eta):=\big(\langle L^{(1)}\xi,\eta\rangle,\dots,\langle L^{(k)}\xi,\eta\rangle\big)\in\mathbb R^k .$$
$B_{\mathbf L}$ is bilinear. Conversely, every bilinear $B:\mathbb R^n\times\mathbb R^n\to\mathbb R^k$
equals $B_{\mathbf L}$ for exactly one family, namely $L^{(s)}_{ji}:=B(e_i,e_j)_s$, because
$\langle L^{(s)}\xi,\eta\rangle=\sum_{i,j}\xi_i\eta_jL^{(s)}_{ji}$. We call $L^{(1)},\dots,L^{(k)}$
the *component matrices* of $B$. By definition,

$$\text{(5.29) for }\mathbf L\iff B_{\mathbf L}\text{ is nonsingular};\qquad
\mathbf L\text{ admissible}\iff B_{\mathbf L}\text{ nonsingular and every }L^{(s)}\text{ singular.}$$

For $a\in\mathbb R^k$ put $L_a:=\sum_s a_sL^{(s)}$. Then

$$\langle L_a\xi,\eta\rangle=\langle a,\,B(\xi,\eta)\rangle. \tag{0.1}$$

For $\xi\in\mathbb R^n$ put
$E(\xi):=\{B(\xi,\eta):\eta\in\mathbb R^n\}\subset\mathbb R^k$ and
$K(\xi):=\{a\in\mathbb R^k: L_a\xi=0\}$.

**(0.2)** $K(\xi)=E(\xi)^{\perp}$. By (0.1),
$a\in K(\xi)\iff\langle L_a\xi,\eta\rangle=0\ \forall\eta\iff\langle a,B(\xi,\eta)\rangle=0\ \forall\eta\iff a\perp E(\xi)$.

**(0.3)** If $B$ is nonsingular and $\xi\ne0$, then $\eta\mapsto B(\xi,\eta)$ is injective. So
$B(\xi,e_1),\dots,B(\xi,e_n)$ are linearly independent and $\dim E(\xi)=n$. In particular
$k\ge n$, hence $n\#n\ge n$.

**(0.4) Padding.** If $B:\mathbb R^n\times\mathbb R^n\to\mathbb R^k$ is nonsingular and $k'\ge k$,
then $(B,0,\dots,0):\mathbb R^n\times\mathbb R^n\to\mathbb R^{k'}$ is nonsingular. Hence
nonsingular maps into $\mathbb R^{k'}$ exist for every $k'\ge n\#n$.

**(0.5) Openness.** For bilinear $C$ let $\|C\|:=\max\{|C(\xi,\eta)|:|\xi|=|\eta|=1\}$. If $B$ is
nonsingular, then $m(B):=\min\{|B(\xi,\eta)|:|\xi|=|\eta|=1\}>0$, being the minimum of a
continuous positive function on a compact set. By bilinearity
$|B(\xi,\eta)|\ge m(B)|\xi||\eta|$. Hence if $\|C\|<m(B)$, then
$|(B+C)(\xi,\eta)|\ge(m(B)-\|C\|)|\xi||\eta|$, so $B+C$ is nonsingular.

**(0.6)** $n\#n\le 2n-1$. The coefficient vector of the polynomial product
$(\sum_i\xi_ix^{i-1})(\sum_j\eta_jx^{j-1})$ is a bilinear map into $\mathbb R^{2n-1}$. It is
nonsingular because $\mathbb R[x]$ has no zero divisors. (Not needed for the Theorem. It only
shows that the Theorem recovers the bound $r(n)\le 2n-1$.)

### 1. Lower bound: $r(n)\ge\max(n\#n,\,n+1)$

Let $\mathbf L=(L^{(1)},\dots,L^{(r)})$ be admissible.

**(1.1) $r\ge n\#n$.** $B_{\mathbf L}:\mathbb R^n\times\mathbb R^n\to\mathbb R^r$ is a nonsingular
bilinear map, so $r\ge n\#n$ by the definition of $n\#n$.

**(1.2) $r\ge n+1$.** By (0.3), $r\ge n$. Suppose $r=n$ and fix $\xi\neq0$. The linear map
$\eta\mapsto B_{\mathbf L}(\xi,\eta)$ from $\mathbb R^n$ to $\mathbb R^n$ is injective by (5.29),
hence surjective. If $L^{(s)}\xi=0$ for some $s$, then the $s$-th coordinate
$\langle L^{(s)}\xi,\eta\rangle$ vanishes for every $\eta$. The image would then lie in the
hyperplane $\{y_s=0\}$, contradicting surjectivity. So $L^{(s)}\xi\ne0$ for every $\xi\ne0$ and
every $s$. Every $L^{(s)}$ is therefore injective, so $\det L^{(s)}\neq0$, contradicting (5.30).
Hence $r\ge n+1$.

Since this holds for every admissible family, $r(n)\ge\max(n\#n,n+1)$. $\square$

### 2. Upper bound: $r(n)\le\max(n\#n,\,n+1)$

For bilinear $B:\mathbb R^n\times\mathbb R^n\to\mathbb R^k$ define the **common subspace**
$$F_B:=\bigcap_{\xi\ne0}E(\xi)\subset\mathbb R^k .$$

**Lemma 2.1 (change of basis).** Let $B:\mathbb R^n\times\mathbb R^n\to\mathbb R^k$ be nonsingular with
$F_B=\{0\}$, and let $L^{(1)},\dots,L^{(k)}$ be its component matrices. Then
$Z:=\{a\in\mathbb R^k:\det L_a=0\}$ spans $\mathbb R^k$. If $a^{(1)},\dots,a^{(k)}\in Z$ is a basis
of $\mathbb R^k$, then $M^{(t)}:=L_{a^{(t)}}$ $(t=1,\dots,k)$ is an admissible family. In
particular $r(n)\le k$.

*Proof.* If $\xi\ne0$ and $a\in K(\xi)$, then $L_a$ has the nonzero vector $\xi$ in its kernel,
so $\det L_a=0$. Thus $K(\xi)\subset Z$ for every $\xi\neq0$. Suppose $Z$ does not span
$\mathbb R^k$, and pick $c\neq0$ orthogonal to $\operatorname{span}Z$. Then $c\perp K(\xi)$ for
every $\xi\ne0$, so by (0.2) $c\in K(\xi)^\perp=(E(\xi)^\perp)^\perp=E(\xi)$. Hence
$c\in F_B=\{0\}$, a contradiction. So $Z$ spans $\mathbb R^k$ and contains a basis
$a^{(1)},\dots,a^{(k)}$.

Each $M^{(t)}$ is singular because $a^{(t)}\in Z$, which is (5.30). By (0.1),
$\langle M^{(t)}\xi,\eta\rangle=\langle a^{(t)},B(\xi,\eta)\rangle$. If all of these vanish,
then $B(\xi,\eta)$ is orthogonal to a basis of $\mathbb R^k$, so $B(\xi,\eta)=0$, and
nonsingularity gives $\xi=0$ or $\eta=0$. This is (5.29). $\square$

**Remark 2.2 (the obstruction is genuine).** For nonsingular $B$ the converse also holds: if
$0\ne c\in F_B$, then $Z\subset c^\perp$. Indeed, $\det L_a=0$ gives $L_a\xi=0$ for some
$\xi\ne0$, so $a\in K(\xi)=E(\xi)^\perp\subset c^\perp$. So "$Z$ spans" is *equivalent* to
$F_B=0$, and $F_B\ne0$ does occur.

Example with $n=3$, $k=4$: let $B(\xi,\eta)=\xi\eta$ be the quaternion product of pure
imaginary quaternions $\xi,\eta\in\operatorname{Im}\mathbb H\cong\mathbb R^3$, so that
$B(\xi,\eta)=-\langle\xi,\eta\rangle+\xi\times\eta$. Then
$L_{(a_0,a')}=-a_0I+[a'\times]$ and $\det L_{(a_0,a')}=-a_0(a_0^2+|a'|^2)$. Hence $Z$ is the
hyperplane $\{a_0=0\}$ and $F_B=\mathbb R\cdot 1$. In general $F_{(B,0)}=F_B\times\{0\}$; when
$B$ maps into $\mathbb R^n$ (the case $n\#n=n$), $E(\xi)=\mathbb R^n$ for every $\xi\ne0$, so
the padded map has $F=\mathbb R^n\times\{0\}$. Numerically, restrictions of octonion multiplication to
$\mathbb R^n\times\mathbb R^n$ ($n=5,6,7$) also have $F\neq0$ (§4.4). A change of basis alone
is therefore not enough; we perturb $B$.

**Lemma 2.3 (an auxiliary map).** Let $n\ge2$ and $k\ge n+1$. Define
$B^*:\mathbb R^n\times\mathbb R^n\to\mathbb R^k$ by
$$B^*(\xi,\eta):=\Big(\xi_1\eta_1,\ \xi_2\eta_2,\ \dots,\ \xi_n\eta_n,\ \sum_{i=1}^n\xi_{i+1}\eta_i,\ 0,\dots,0\Big),\qquad \xi_{n+1}:=\xi_1 .$$
Let $G:=\{\xi\in\mathbb R^n:\xi_1\xi_2\cdots\xi_n\ne0\}$ and $E^*(\xi):=B^*(\xi,\mathbb R^n)$. Then:

1. for $\xi\in G$, the map $\eta\mapsto B^*(\xi,\eta)$ is injective;
2. $\bigcap_{\xi\in G}E^*(\xi)=\{0\}$;
3. $\|B^*\|\le\sqrt2$.

*Proof.* (i) If $B^*(\xi,\eta)=0$, then $\xi_i\eta_i=0$ for all $i$, so $\eta=0$ when $\xi\in G$.

(ii) For $\xi\in G$, substituting $z_i=\xi_i\eta_i$ gives
$E^*(\xi)=\{(z,\ \sum_i(\xi_{i+1}/\xi_i)z_i,\ 0,\dots,0):z\in\mathbb R^n\}$. Let $c$ lie in every
$E^*(\xi)$ with $\xi\in G$. Then $c_{n+2}=\dots=c_k=0$, and
$c_{n+1}=\sum_i c_i\,\xi_{i+1}/\xi_i$ for all $\xi\in G$. Multiplying by $\xi_1\cdots\xi_n$:
$$c_{n+1}\,\xi_1\cdots\xi_n=\sum_{i=1}^n c_i\,m_i(\xi),\qquad m_i(\xi):=\xi_{i+1}^2\prod_{j\notin\{i,i+1\}}\xi_j\quad(\xi\in G).$$
Both sides are polynomials and $G$ is dense, being the complement of $n$ hyperplanes, so this
is an identity of polynomials. Because $n\ge2$, we have $i+1\not\equiv i\pmod n$. So $m_i$ has
exponent $0$ in $\xi_i$ and exponent $2$ in $\xi_{i+1}$. The monomials $m_1,\dots,m_n$ are
therefore pairwise distinct ($m_i$ is the only one free of $\xi_i$), and each differs from
$\xi_1\cdots\xi_n$, in which every exponent is 1. Comparing coefficients gives
$c_1=\dots=c_{n+1}=0$, so $c=0$. (For $n=2$: $m_1=\xi_2^2$, $m_2=\xi_1^2$.)

(iii) For unit $\xi,\eta$: $\sum_i\xi_i^2\eta_i^2\le\max_i\eta_i^2\le1$, and by Cauchy–Schwarz
$(\sum_i\xi_{i+1}\eta_i)^2\le(\sum_i\xi_{i+1}^2)(\sum_i\eta_i^2)=1$. $\square$

For $n\ge3$, $B^*$ itself is singular (e.g. $B^*(e_1,e_2)=0$). That does not matter: only
(i)–(iii) are used, and (iii) only to make the size of the perturbation explicit.

**Lemma 2.4 (polynomial encoding of $F_B$).** Let $k\ge n+1$. Let $\mathfrak B\cong\mathbb R^{n^2k}$
be the space of bilinear maps $\mathbb R^n\times\mathbb R^n\to\mathbb R^k$, with coordinates
$\beta^s_{ij}:=B(e_i,e_j)_s$. For $B\in\mathfrak B$, $c\in\mathbb R^k$ and an $(n+1)$-element set
$S\subset\{1,\dots,k\}$, let $P_S(B;\xi;c)$ be the determinant of the rows indexed by $S$ of the
$k\times(n+1)$ matrix
$$\big[\,B(\xi,e_1)\ \big|\ B(\xi,e_2)\ \big|\ \cdots\ \big|\ B(\xi,e_n)\ \big|\ c\,\big].$$
Let $\mathcal P:=\bigoplus_S\mathbb R[\xi]_n$, where $\mathbb R[\xi]_n$ denotes the homogeneous
polynomials of degree $n$ in $\xi_1,\dots,\xi_n$. Define $\Phi_B:\mathbb R^k\to\mathcal P$ by
$\Phi_B(c):=(P_S(B;\cdot\,;c))_S$. Then:

* (a) $\Phi_B$ is linear. Its matrix, in the standard basis of $\mathbb R^k$ and the monomial
  basis of $\mathcal P$, has entries that are homogeneous polynomials of degree $n$ in the
  coordinates $\beta$ of $B$.
* (b) $\ker\Phi_B=\{c:\ \operatorname{rank}[B(\xi,e_1)\cdots B(\xi,e_n)\,|\,c]\le n\ \text{for every }\xi\in\mathbb R^n\}$.
* (c) If $B$ is nonsingular, then $\ker\Phi_B=F_B$.
* (d) $\ker\Phi_{B^*}=\{0\}$.

*Proof.* (a) Expanding along the last column,
$P_S=\sum_{s\in S}\pm c_s\,\mu_{S\setminus\{s\}}(B;\xi)$, where $\mu_T$ is the $n\times n$ minor
of $[B(\xi,e_1)\cdots B(\xi,e_n)]$ with row set $T$. The entries
$B(\xi,e_j)_s=\sum_i\beta^s_{ij}\xi_i$ are bilinear in $(\beta,\xi)$, so each $\mu_T$ is
homogeneous of degree $n$ in $\beta$ and of degree $n$ in $\xi$. Hence the coefficient of each
monomial $\xi^\alpha$ ($|\alpha|=n$) in $P_S$ is a linear form in $c$ whose coefficients are
homogeneous of degree $n$ in $\beta$.

(b) A real polynomial is zero iff it vanishes at every point of $\mathbb R^n$. A matrix has
rank $\le n$ iff all of its $(n+1)\times(n+1)$ minors vanish.

(c) At $\xi=0$ the rank condition in (b) holds trivially. For $\xi\ne0$ the first $n$ columns are
independent by (0.3), so rank $\le n$ iff $c\in\operatorname{span}\{B(\xi,e_j)\}=E(\xi)$. Hence
$\ker\Phi_B=\bigcap_{\xi\ne0}E(\xi)=F_B$.

(d) Let $c\in\ker\Phi_{B^*}$ and $\xi\in G$. The first $n$ columns are independent by
Lemma 2.3(i), so (b) gives $c\in E^*(\xi)$. Then $c=0$ by Lemma 2.3(ii). $\square$

**Proposition 2.5 (perturbation).** Let $n\ge2$ and $k\ge n+1$, and let
$B_0:\mathbb R^n\times\mathbb R^n\to\mathbb R^k$ be nonsingular bilinear. Put $B_t:=B_0+tB^*$.
There is a $\delta>0$ such that, for $0<|t|<\delta$, $B_t$ is nonsingular and $F_{B_t}=\{0\}$.

*Proof.* By Lemma 2.4(d), $\Phi_{B^*}$ is injective, so its matrix has rank $k$. Hence some
$k\times k$ minor of the matrix of $\Phi_B$, viewed as a function $\Delta(B)$ on
$\mathfrak B$, satisfies $\Delta(B^*)\ne0$. By Lemma 2.4(a), $\Delta$ is a homogeneous
polynomial of degree $D:=nk$ in $\beta$.

Write $\Delta=\sum_{|\gamma|=D}d_\gamma\beta^\gamma$. Then $p(t):=\Delta(B_0+tB^*)$ is a polynomial
in $t$ of degree $\le D$. Its $t^D$-coefficient is $\sum_\gamma d_\gamma(\beta^*)^\gamma=\Delta(B^*)\ne0$,
since in the expansion of $(\beta_0+t\beta^*)^\gamma$ the power $t^D$ arises only from
$(\beta^*)^\gamma$. So $p\not\equiv0$ has finitely many roots, and there is $\delta_1>0$ with
$p(t)\neq0$ for $0<|t|<\delta_1$. For such $t$, $\Phi_{B_t}$ has rank $k$, i.e.
$\ker\Phi_{B_t}=0$.

By (0.5) and Lemma 2.3(iii), $B_t$ is nonsingular for $|t|<\delta_2:=m(B_0)/\sqrt2$. Let
$\delta:=\min(\delta_1,\delta_2)$. By Lemma 2.4(c), for $0<|t|<\delta$ the map $B_t$ is
nonsingular and $F_{B_t}=\ker\Phi_{B_t}=\{0\}$. $\square$

### 3. Proof of the Theorem

The lower bound is §1. For the upper bound, let $k:=\max(n\#n,\,n+1)$. By (0.4) there is a
nonsingular bilinear $B_0:\mathbb R^n\times\mathbb R^n\to\mathbb R^k$. Since $k\ge n+1$,
Proposition 2.5 gives a nonsingular $B$ with $F_B=\{0\}$. Lemma 2.1 then produces an admissible
family of $k$ matrices, so $r(n)\le k$. Together, $r(n)=\max(n\#n,\,n+1)$. $\blacksquare$

**Effective form.** Take any nonsingular $B_0$ into $\mathbb R^k$ and $B=B_0+tB^*$ with small
$t\ne0$. Pick points $\xi_1,\xi_2,\dots$ and vectors $a^{(j)}\in K(\xi_j)=E(\xi_j)^\perp$
(left null vectors of the $k\times n$ matrix $[B(\xi_j,e_1)\cdots B(\xi_j,e_n)]$) until $k$ of them
are independent. Then $M^{(j)}=L_{a^{(j)}}$ satisfies $M^{(j)}\xi_j=0$, and the $M^{(j)}$ form the
admissible family. When $k=n+1$, $K(\xi)$ is the line spanned by the generalized cross product
$N(\xi)$ of the columns $B(\xi,e_1),\dots,B(\xi,e_n)$. The singular combinations are then exactly
the multiples of the vectors $N(\xi)$. The condition $F_B=0$ then says that the image of the
degree-$n$ polynomial map $\xi\mapsto N(\xi)$ is not contained in a hyperplane.

### 4. Remarks, explicit examples, consistency checks

**4.1 An elementary alternative when $n\#n=n$ (rank-one trick).** Let $L^{(1)},\dots,L^{(k)}$
be the component matrices of *any* nonsingular $B$. Choose $u,v\in\mathbb R^n$ with
$v^{T}(L^{(s)})^{-1}u\ne0$ for every invertible $L^{(s)}$. This is possible: each condition is
a nonzero polynomial in $(u,v)$, and their product is a nonzero polynomial, so it is nonzero
somewhere. Put $N:=uv^{T}$. Set $\lambda_s:=-1/(v^{T}(L^{(s)})^{-1}u)$ if $L^{(s)}$ is invertible
and $\lambda_s:=0$ otherwise. The matrix determinant lemma gives
$\det(L^{(s)}+\lambda_sN)=\det L^{(s)}\,(1+\lambda_sv^{T}(L^{(s)})^{-1}u)=0$, and $\det N=0$
since $n\ge2$. The family $(N,\ L^{(s)}+\lambda_sN)_{s\le k}$ is admissible: if all its forms
vanish at $(\xi,\eta)$, then $\langle N\xi,\eta\rangle=0$, hence every
$\langle L^{(s)}\xi,\eta\rangle=0$, hence $B(\xi,\eta)=0$. So $r(n)\le n\#n+1$ always, which is
the sharp value $n+1$ when $n\#n=n$.

Explicitly for $n\in\{2,4,8\}$: let $\mathbb R^n=\mathbb C,\mathbb H,\mathbb O$ (Cayley–Dickson,
$e_1=1$) and $\langle L^{(s)}\xi,\eta\rangle:=(\xi\eta)_s$. Each $L^{(s)}$ is orthogonal, by
the composition-algebra identity $\langle xy,z\rangle=\langle y,\bar xz\rangle$. With $u=e_1$
and $v=(1,\dots,1)$ we get $v^{T}(L^{(s)})^{-1}u=\langle L^{(s)}v,e_1\rangle=(v\cdot1)_s=1$. So
the $n+1$ forms
$$\eta_1(\xi_1+\dots+\xi_n),\qquad (\xi\eta)_s-\eta_1(\xi_1+\dots+\xi_n)\quad(s=1,\dots,n)$$
have singular matrices and form an admissible family. For $n=2$ they are
$\eta_1(\xi_1+\xi_2)$, $-\xi_2(\eta_1+\eta_2)$, $\xi_1(\eta_2-\eta_1)$, all of rank one. One
checks directly that they cannot vanish simultaneously for $\xi,\eta\ne0$. This was also
verified numerically for $n=2,4,8$.

**4.2 An explicit admissible family for $n=3$ with $4$ matrices** (so $r(3)=4<5=2n-1$). Write
$\xi=(a,b,x)$ and $\eta=(c,d,y)$, and put $z=a+ib$, $w=c+id$. Define
$$B(\xi,\eta):=(ac-bd,\ ad+bc+xy,\ ay+cx,\ dx-by),$$
which in complex form is $(zw+i\,xy,\ \bar z y+xw)\in\mathbb C^2$.

*Nonsingular:* suppose $B(\xi,\eta)=0$ with $\xi\neq0$. If $x=0$, then $z\ne0$, and
$\bar zy=0$ and $zw=0$ give $y=0$ and $w=0$. If $x\neq0$, then $w=-\bar zy/x$, and
$0=zw+ixy=(y/x)(ix^2-|z|^2)$ with $ix^2-|z|^2\neq0$, so $y=0$ and then $w=0$. Either way
$\eta=0$.

Here $E(\xi)$ has normal vector
$N(\xi)\propto\big(-x^3,\,-(a^2+b^2)x,\,x^2a+(a^2+b^2)b,\,(a^2+b^2)a-x^2b\big)$. These four
cubics are linearly independent, so $F_B=0$. Choosing $\xi=(0,0,1),(1,0,0),(0,1,0),(1,0,1)$
gives the four forms ($G$ = coefficient matrix with rows $a,b,x$ and columns $c,d,y$; the
problem's matrix is $L=G^{T}$):

| form | $G$ | kernel vector of $G$ |
|---|---|---|
| $Q_1=ac-bd$ | $\begin{pmatrix}1&0&0\\0&-1&0\\0&0&0\end{pmatrix}$ | $(0,0,1)$ |
| $Q_2=dx-by$ | $\begin{pmatrix}0&0&0\\0&0&-1\\0&1&0\end{pmatrix}$ | $(1,0,0)$ |
| $Q_3=ay+cx$ | $\begin{pmatrix}0&0&1\\0&0&0\\1&0&0\end{pmatrix}$ | $(0,1,0)$ |
| $Q_4=Q_3+Q_2-Q_1-(ad+bc+xy)$ | $\begin{pmatrix}-1&-1&1\\-1&1&-1\\1&1&-1\end{pmatrix}$ | $(1,0,1)$ |

All four determinants vanish. Because $B$ is recovered from the $Q$'s via
$B=(Q_1,\ Q_3+Q_2-Q_1-Q_4,\ Q_3,\ Q_2)$, the $Q$'s vanish simultaneously only where $B$ does,
so (5.29) holds. The unperturbed quaternion examples of Remark 2.2 have $F\ne0$ for *every*
pair of embeddings $\mathbb R^3\hookrightarrow\mathbb H$, since $F=\mathbb R\,(vu)$ where
$u,v$ are the unit normals of the two images. So the twist $i\,xy$, replacing $-xy$, is
essential here.

**4.3 Small values (aside, not part of the claim).** Using the classical theorem,
$n\#n=n$ only for $n\in\{2,4,8\}$ (among $n\ge2$), while $3\#3=4$ and $7\#7=8$ (quaternion and
octonion restriction give the upper bounds). Hopf–Stiefel's binomial criterion (a nonsingular bilinear map
$\mathbb R^n\times\mathbb R^n\to\mathbb R^k$ forces $\binom ki$ even for $k-n<i<n$) gives
$5\#5,\,6\#6\ge8$, and octonion restriction gives $\le 8$. So $r(2..8)=3,4,5,8,8,8,9$. Compare
the Bourgain–Brezis window $[n+1,2n-1]$: $[3,3],[4,5],[5,7],[6,9],[7,11],[8,13],[9,15]$. In
particular the lower bound $n+1$ is not attained for $n=5,6$, and the upper bound $2n-1$ is not
attained for $3\le n\le 8$.

**4.4 Consistency checks performed** (sanity checks only; the proof above does not depend on
them).

* (i) Exact rational arithmetic. For $n=2,\dots,8$ take $B_0$ = multiplication in $\mathbb C$,
  $\mathbb H$ or $\mathbb O$ restricted to $\mathbb R^n$ (padded with zeros to
  $k=\max(n\#n,n+1)$, i.e. $k=3,4,5,8,8,8,9$), and $t=1/2$. $B_t=B_0+tB^*$ is provably
  nonsingular because $|B_0(\xi,\eta)|=|\xi||\eta|$ and $\|B^*\|\le\sqrt2$. The left null
  spaces $K(\xi)$ at a few integer points $\xi$ span $\mathbb R^k$ exactly. The resulting $k$
  matrices $L_a$ have determinant exactly $0$ and the coefficient matrix $A$ is invertible.
  This gives explicit exact admissible families of size $\max(n\#n,n+1)$ for all $n\le8$.
* (ii) Floating point. For the unperturbed $B_0$ one finds $\dim F_{B_0}=2,1,4,1,2,1,8$ for
  $n=2,\dots,8$, so the naive change of basis fails. After perturbation ($t=1/2$ and $t=1/10$)
  $\dim F=0$. For the new singular family, sampled estimates of
  $\min_{|\xi|=|\eta|=1}|(\langle M^{(s)}\xi,\eta\rangle)_s|$ stay clearly positive.
* (iii) The explicit $n=3$ family of 4.2: exact determinants $0$. A sampled estimate of
  $\min_{|\xi|=|\eta|=1}|(Q_1,\dots,Q_4)(\xi,\eta)|$ (Euclidean norm) is $\approx0.32$; the
  rigorous proof of (5.29) is the algebraic one given in 4.2.

**4.5 Where the hypotheses enter.** $n\ge2$ is used in Lemma 2.3(ii) (distinct monomials) and
in 4.1 ($\det uv^T=0$). The condition $k\ge n+1$ is needed so that $B^*$ exists, i.e. so that
$E(\xi)$ can be a proper subspace. For $k=n$, $F_B=\mathbb R^n\ne0$ always, which is the
mechanism behind (1.2).

---

## Comparison and rating

(Appended after the section above had been saved. Written after reading `ALT.md` and
`CONSTRUCTOR.md` in this directory.)

### C.1 Do they prove the same statement?

Yes. ALT (Theorem 10) and CONSTRUCTOR (Theorem A = Cor. 4.2) both prove
$r(n)=\max(n\#n,n+1)$ for every $n\ge2$, with the same (5.29), (5.30) and $n\#n$. Both work
in subspace language: (N) is (5.29) for the span, and (S) says the span is generated by its
singular elements. Their dictionaries (ALT Lemma 1, CONSTRUCTOR Lemma 2.1) are my §0 plus
"a spanning set of singular matrices contains a basis". Like me, both use the classical
$\{1,2,4,8\}$ theorem only to restate the result in the "$n\in\{2,4,8\}$ versus other $n$" form.

### C.2 Lower bound

All three use the same argument. (N) gives $\dim\ge n\#n$. An $n$-dimensional (N)-space has
bijective evaluation maps, so it has no nonzero singular element. (ALT Lemma 2;
CONSTRUCTOR Lemma 2.4 and Cor. 2.5; §1 here.) No issue.

### C.3 Upper bound: three routes

* **This file.** A change of basis works iff the common subspace
  $F_B=\bigcap_\xi B(\xi,\mathbb R^n)$ is zero (Lemma 2.1, Remark 2.2). $F_B$ is the kernel of a
  linear map $\Phi_B$ whose matrix entries are homogeneous of degree $n$ in $B$ (Lemma 2.4). An
  explicit auxiliary map $B^*$ has $\ker\Phi_{B^*}=0$. The leading coefficient along
  $B_0+tB^*$ then gives $F=0$ for small $t\neq0$ (Prop. 2.5).
* **CONSTRUCTOR §3–4.** Found independently, but the same architecture:
  * generalized cross products $\nu(\xi)$ of $(n+1)$-subtuples (Lemma 3.1, valid *without* (N));
  * an explicit bidiagonal auxiliary tuple with $\nu_s=\pm\xi_1^{s-1}\xi_2^{n+1-s}$ (Lemma 3.2);
  * a homogeneous polynomial $q$ with $q(\mathbf E)=\pm1$;
  * genericity (Thm 4.1) and the explicit line $\mathbf A+\varepsilon\mathbf B$ (Cor. 4.3),
    which is the exact analogue of my Prop. 2.5.

  Its criterion is a little more economical: it works subtuple by subtuple and needs no (N),
  whereas mine needs (N) to identify $\ker\Phi_B$ with $F_B$. Appendix A gives a second complete
  proof: transversality, irreducibility of $\det|_V$ via an explicit smooth plane curve and a
  resultant, and an implicit-function argument.
* **ALT §3–5.** A genuinely different, local route. The smooth-point criterion (Lemmas 4–5)
  says: if a rank-$(n-1)$ element $M$ has an invertible matrix in its tangent hyperplane
  $T_M=\{\eta^TX\xi=0\}$, then $V$ is spanned. Two explicit one-vector perturbations (rank
  raising, Lemma 7; repair, Lemma 8) then produce this configuration. No polynomial identity in
  $B$ is needed.
* **Shared conclusion: a perturbation is unavoidable.** Restrictions of quaternion and octonion
  multiplication are minimal-dimensional (N)-spaces that are not spanned (Remark 2.2 here; ALT
  6.6(e) and FAILED-2; CONSTRUCTOR Remark 3.5). The mechanism is the same everywhere: $1$ lies in
  every $B(\xi,\mathbb R^n)$. CONSTRUCTOR Lemma 6.1 identifies "$F_B=0$" with Van Schaftingen's
  cancellation condition, which matches my $F_B$ exactly.

### C.4 What I checked, step by step

**ALT.md**

* **Lemma 3** ($r\le n\#n+1$ by adding a rank-one matrix): correct. It uses the matrix
  determinant lemma as a polynomial identity, and the fact that a nonempty open set spans.
* **Lemma 4:** constants checked. With $\sigma=2Ct^2$ and $0<|t|\le1/(4C)$, $g(t,\pm\sigma)$ has
  sign $\pm$, because $Ct^2(1-4C^2t^2)>0$. Since $s(t)=O(t^2)$, $T\subset\operatorname{span}Z$.
  Step 3 uses homogeneity correctly: the $t^d$-coefficient is $f(y)$. Correct.
* **Lemma 5:** $\operatorname{adj}M=c\,\xi\eta^T$ with $c\ne0$, and $df(M)=c\,\eta^T(\cdot)\xi$
  is nonzero by (N). Correct.
* **Lemma 7:** $M_0+\tau N=P\,\mathrm{diag}(1^r,\tau^{n-1-r},0)\,Q$ has rank $n-1$. Correct.
* **Lemma 8:** correct.
  * (i) The rank-$(n-1)$ locus is dense in $T$ (since $T\subset\mathrm{Sing}$ and $M\in T$), and
    $\eta'\perp A_1\xi$ gives the contradiction with (N).
  * (ii) $E$ exists because $\eta\xi^T$ and $\eta_Z\xi_Z^T$ are independent ($\xi_Z\notin\mathbb R\xi$).
  * (iv) $\eta^TY_\varepsilon\xi=0$ exactly, and $\det Y_\varepsilon=c_Z\varepsilon+O(\varepsilon^2)$.
* **Theorem 10 (assembly):** correct; $k-n\#n\in\{0,1\}$.
* **Explicit witnesses:**
  * 6.6(c), checked by hand. The four integer matrices are singular (L1, L2, L3 each have a zero
    row; row 2 of L4 is minus row 1). They span $V_3(1)$, since $L_4=I+2L_1+2L_3+L_2$.
  * 6.6(d), checked numerically: $\operatorname{rank}M=5$ with kernel = cokernel
    $\mathbb R(0,1,1,0,0,1)$, $\det Y=49$, $v^TYv=0$, and $M,Y\in V_6(1/2)$ (using an
    independently coded Cayley–Dickson cross product).
  * 6.6(a): $\det(L_x+tE_{11})=|x|^n+t|x|^{n-2}\mathrm{Re}\,x$ gives the singular elements
    $I-E_{11}$ and $L_{1+e_i}-2E_{11}$.
  * 6.6(b): (N) holds for $|\varepsilon|<2$, and $Y=C_{e_2}+\varepsilon(I-E_{11})$ is invertible.
* **Wording nit (not an error):** §0 says "no genericity argument", but Lemma 3 and Lemma 8(i) do
  use "a proper algebraic subset has empty interior" (F7).

**CONSTRUCTOR.md**

* **Lemma 3.1:** (a) Laplace expansion along a duplicated column with sign $(-1)^{s+m+1}$, and
  (b). Correct; (a) checked numerically.
* **Lemma 3.2:** $G(\xi)_{\hat s}$ is block-diagonal, with a lower-bidiagonal $\xi_1$-block of size
  $s-1$ and an upper-bidiagonal $\xi_2$-block of size $m+1-s$. Correct; checked numerically for
  $(m,n)\in\{(2,2),(3,3),(5,4),(6,6),(4,7)\}$.
* **$q$, Prop. 3.3, Thm 4.1, Cor. 4.3:** $q$ is homogeneous of degree $m(m+1)$ with
  $q(\mathbf E)=\pm1$. Correct; this is the same leading-coefficient trick as here.
* **Thm 5.4** (a rank-$(n-1)$ matrix for even $n$, rank $n-2$ for odd $n$): Lemma 5.1 (top
  coefficient), Lemma 5.2 (compression keeps (N)), and Lemma 5.3 (case analysis showing that 2×2
  (N)-spaces contain an invertible matrix) are all correct. Numerically, adding a random
  rank-$(n-2)$ matrix to the octonion-restricted (N)-space lowers the codimension of
  span(singular) from 1 to 0, for $n=3,5,7$.
* **Appendix A:** correct as written, relying on standard cited theorems (Guillemin–Pollack
  transversality, the multivariate resultant, intersection of plane curves).
  * A.2: transversality to the stratum $\{0\}$ also forces linear independence.
  * A.3: the submersion gives a rank-$(n-1)$ element.
  * A.5: the smooth curve $\det(xI+yP-zC)=\prod(x-c_iz)+(-1)^{n-1}y^n$.
  * A.7: the implicit-function argument.
* **Beyond the claim, not verified:** the T4 values for $n\ge11$, Cor. 8.1 for $n\equiv1\ (8)$,
  Cor. 8.2, Cor. 8.3, Thm B(v)–(vi) and O2(iii) rest on literature that I did not check; the
  author tags them CITED. The internal KO-theory logic of Cor. 8.3 is consistent. None of this
  is needed for the claim.

### C.5 Discrepancies

None of substance. All three files give the same theorem, the same lower-bound argument and the
same obstruction. They also agree that $r(2),\dots,r(8)=3,4,5,8,8,8,9$; the values $r(5)$ and
$r(6)$ use Hopf–Stiefel. All three note that $r(n)=n+1$ also at $n=3$ and $n=7$, not only at
$2,4,8$. Minor differences:

* ALT's wording "no genericity argument" (see C.4).
* Each file has a different explicit $n=3$ witness: mine,
  $B=(zw+ixy,\ \bar zy+xw)$; ALT's $V_3(1)$; CONSTRUCTOR's $\varepsilon$-perturbation. All of
  them give $r(3)=4$.
* CONSTRUCTOR §0.2 also states results beyond the claim ($r(n)\le2n-2$, the asymptotics, and
  $r(n)=n+1$ exactly for $n\in\{2,3,4,7,8\}$). These depend on citations.

### C.6 Ratings

| item | rating |
|---|---|
| **Claim** $r(n)=\max(n\#n,n+1)$, $n\ge2$ | **VALID** |
| BLIND1 (this file, §§0–3) | VALID (self-assessment; exact certificates for $n\le8$) |
| ALT.md, proof of T1 | **VALID** |
| CONSTRUCTOR.md, proof of Theorem A (§§2–4) | **VALID** |
| CONSTRUCTOR.md, Appendix A (second proof) | VALID (relies on standard cited theorems) |
| CONSTRUCTOR.md, side results beyond the claim (§8 values for $n\ge11$, Cor. 8.1–8.3) | UNSURE (not audited; citation-dependent) |

The claim is confirmed by three complete proofs, two of them found independently with the
same architecture (BLIND1 and CONSTRUCTOR §3–4) and one by a different route (ALT).
