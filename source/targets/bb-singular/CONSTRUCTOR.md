# bb-singular: CONSTRUCTOR (first complete version)

Role: CONSTRUCTOR for target bb-singular (Bourgain–Brezis Open Problems 3 and 4). Written 2026-12-05.

Inputs read: PROTOCOL.md, prompts/ROLES.md, the locked NOTE.md, STATUS.md (§§1, 2, 4, 5, plus the rest for citations), and the primary sources listed in Appendix B. KILLER\*, ALT\* and NUMERICS\* files were **not** read.

Code: `targets/bb-singular/code/constructor/`. Two scripts with saved outputs, both in exact arithmetic; both print `ALL VALID` (§9).

**Tags.**
- **PROVED**: a complete proof is written in this file. It is unaudited in the sense of PROTOCOL.
- **CITED**: taken from the literature, with an exact reference. The statement was checked against the source text unless marked *(secondary)*.
- **NUMERICAL**: machine verification. Here this always means exact rational or symbolic arithmetic, never floating point.
- **FAILED**: a route that was tried and abandoned.

---

## 0. Summary

### 0.1 Notation used in the statements

$\mathbb R^{m\times n}$ is the space of real $m\times n$ matrices, viewed as linear maps $\mathbb R^n\to\mathbb R^m$. For a linear subspace $\mathcal M\subseteq\mathbb R^{m\times n}$, define two conditions:

- **(N)** For all $\xi\in\mathbb R^n\setminus\{0\}$ and $u\in\mathbb R^m\setminus\{0\}$ there is $M\in\mathcal M$ with $u^TM\xi\ne0$.
- **(S)** $\mathcal M$ is spanned by its non-injective elements, i.e. those $M$ with $\ker M\neq0$. For $m=n$ these are the singular matrices.

Define also:

- $\ell(n,m):=\min\{\dim\mathcal M:\ \mathcal M\subseteq\mathbb R^{m\times n}\text{ satisfies (N) and (S)}\}$;
- $n\#m:=\min\{k:\ \exists$ a nonsingular bilinear map $\mathbb R^n\times\mathbb R^m\to\mathbb R^k\}$, where *nonsingular* means $B(\xi,u)=0\Rightarrow\xi=0$ or $u=0$.

### 0.2 Main statements

**Theorem A (T1, Open Problem 3). PROVED (§2, §4).** For every $n\ge2$,
$$r(n)=\max(n\#n,\ n+1).$$
Equivalently: $r(n)=n\#n$ for $n\notin\{2,4,8\}$, and $r(n)=n+1$ for $n\in\{2,4,8\}$. The "equivalently" uses the CITED theorem $n\#n=n\iff n\in\{1,2,4,8\}$.

**Theorem A′ (T1′). PROVED (§5).** For every $n\ge2$ and every (N)-subspace $V_0\subseteq\mathbb R^{n\times n}$, the following holds.
- Let $M$ be *any* matrix of rank $n-1$ if $n$ is even, or of rank $n-2$ if $n$ is odd.
- Then $V_0+\mathbb RM$ satisfies (N) and (S).
- Hence $r(n)\le n\#n+1$, by a one-matrix construction.

**Theorem B (T2, rectangular). PROVED (§4, §6).** For all $n\ge2$ and $m\ge1$,
$$l^*(n,m)=\ell(n,m)=\max(n\#m,\ m+1).$$
- The identification $l^*=\ell$ rests on Van Schaftingen's Proposition 6.2, which is elementary and is reproved in Lemma 6.1.
- Consequences:
  - $l^*(n,m)=n\#m$ for $m<n$ (elementary);
  - $l^*(4,6)=8$, settling Van Schaftingen's "$7\le l^*(4,6)\le8$" (elementary: Hopf–Stiefel plus his upper bound);
  - $l^*(n,m)=n+m-1$ whenever $\binom{n+m-2}{n-1}$ is odd (elementary, same way);
  - $l^*(3,4)=5$ (this one uses the general formula, or the exact certificate R4 in STATUS.md).

**Theorem C (T3, Open Problem 4, partial). PROVED, except the boundary classification, which is CITED (§7).**
- **O1:** a criterion over any field.
- **O2:** the sharp threshold $\binom n2+2$, proved over $\mathbb R$ and CITED over any field; the boundary case is CITED from de Seguins Pazzis.
- **O3:** odd $n$.
- **O4′:** generic subspaces.
- **O5:** an exact finite test under (N).
- **O6:** the case $n=2$, complete.

**T4 (§8).** Table of $r(n)$ for $n\le33$:
- known exactly for $n\le 24$ except $n=20$, and for $n=32,33$;
- $33\le r(20)\le35$;
- $r(25..31)$ is bracketed.

General facts:
- $r(n)\le 2n-2$ for $n\ge3$. This is CITED (Lam 1968), and PROVED here for $n\not\equiv1\pmod 8$.
- $r(2^k+1)=2^{k+1}$.
- The Bourgain–Brezis bound $2n-1$ is attained only at $n=2$.
- $2n-6\log_2n-4\le r(n)\le 2n-2$. The lower bound is CITED-derived, from Davis 1984 and Adem 1971.
- $r(n)=n+1\iff n\in\{2,3,4,7,8\}$. This is PROVED modulo cited K-theory.

### 0.3 What is new relative to STATUS.md §5

The upper bound $\ell(n,m)\le\max(n\#m,m+1)$ is now proved **without Bertini, without transversality, and without complex geometry**, via an explicit polynomial identity (Lemma 3.1, "cross-product sections").

**The identity.** For $M_1,\dots,M_{m+1}\in\mathbb R^{m\times n}$:
- let $G(\xi)$ be the $(m+1)\times m$ matrix with rows $(M_s\xi)^T$;
- let $\nu(\xi)$ be the vector of signed maximal minors of $G(\xi)$.

Then $\sum_s\nu_s(\xi)M_s\xi=0$. So each $N(\xi)=\sum_s\nu_s(\xi)M_s$ is non-injective. If the $m+1$ forms $\nu_s$ are linearly independent, these $N(\xi)$ span $\mathrm{span}(M_s)$.

**Why this suffices.** An explicit bidiagonal tuple shows that independence is a nonempty Zariski-open condition (Lemma 3.2). This settles both Theorem A and the general rectangular formula (Theorem 4.1), which STATUS.md had only as a sketch (R3).

**The explicit version** (Corollary 4.3): take any optimal nonsingular bilinear map and add $\varepsilon$ times a fixed bidiagonal pattern. All but finitely many small $\varepsilon$ work.

**The requested Bertini/transversality proof** is written out completely as a second, independent proof in Appendix A, items (i)–(iv). Irreducibility *and* squarefreeness of $\det|_V$ are proved there elementarily, via an explicit smooth determinantal plane curve of degree $n$ and a resultant. The Bertini statement is recorded with its exact reference and hypotheses for comparison.

### 0.4 Claim ledger

The **What** column is a short label; the full statements are in the sections listed under **Where**.

| Claim | What | Tag | Where |
|---|---|---|---|
| Lemma 2.1 | systems ↔ subspaces: $r(n)=\ell(n,n)$ | PROVED | §2 |
| Lemma 2.2 | (N) ⟺ nonsingular bilinear; $\dim\ge n\#m$ | PROVED | §2 |
| Lemma 2.3 | (N) is open, with a Lipschitz modulus | PROVED | §2 |
| Lemma 2.4 | (N) ⇒ $\Phi_\xi$ onto; $\dim=m$ ⇒ no (S) | PROVED | §2 |
| Lemma 3.1 | cross-product identity and spanning criterion | PROVED, NUMERICAL check | §3 |
| Lemma 3.2 | bidiagonal tuple: $\nu_s=\pm\xi_1^{s-1}\xi_2^{m+1-s}$ | PROVED, NUMERICAL check | §3 |
| Prop. 3.3 | generic tuples span (S)-spaces ($l\ge m+1$, $n\ge2$) | PROVED | §3 |
| Prop. 3.4 | exact (S)-test for (N)-spaces | PROVED | §3 |
| Thm 4.1 | $\ell(n,m)=\max(n\#m,m+1)$ | PROVED | §4 |
| Cor. 4.2 | Theorem A | PROVED | §4 |
| Cor. 4.3 | explicit perturbation, at most $(l-m)m(m+1)$ bad $\varepsilon$ | PROVED | §4 |
| Thm 5.4 | sandwich $r(n)\le n\#n+1$ | PROVED, NUMERICAL check | §5 |
| Prop. 5.5 | (N) + rank $n-1$ ($n$ even) or rank $n-2$ ($n$ odd) ⇒ (S) | PROVED | §5 |
| Lemma 6.1 | elliptic ⟺ (N); canceling ⟺ (S) | PROVED (re-proof of V.S. Prop. 6.2) | §6 |
| Thm B | $l^*(n,m)=\max(n\#m,m+1)$ and consequences | PROVED (+ CITED $n\#m$ values) | §6 |
| O1, O3, O4′, O5, O6 | Open Problem 4 partial answers | PROVED | §7 |
| O2 | threshold over $\mathbb R$; sharpness | PROVED | §7 |
| O2 | threshold over any field; boundary case | CITED (dSP Thm 1, Thm 7, Cor. 8) | §7 |
| T4 | values of $n\#n$ | CITED (sources per row) | §8 |
| T4 | $r(n)\le2n-2$ | CITED (Lam 1968); PROVED for $n\not\equiv1\ (8)$ | §8 |
| T4 | $r(n)\ge 2n-6\log_2 n-4$ | PROVED from CITED (Davis 1984; Adem 1971 §6) | §8 |
| T4 | $r(n)=n+1\iff n\in\{2,3,4,7,8\}$ | PROVED from CITED (Adem §6; Milnor–Stasheff; Adams) | §8 |
| App. A | Bertini/transversality route, complete | PROVED (+ CITED Guillemin–Pollack; resultant) | App. A |
| — | adding an *invertible* matrix in the odd sandwich | FAILED (does not give (S); see Remark 5.6) | §5 |

---

## 1. Sources and conventions

### 1.1 The source statements (CITED, verbatim)

Source: J. Bourgain, H. Brezis, *New estimates for elliptic equations and Hodge type systems*, J. Eur. Math. Soc. 9 (2007) 277–315, §5, pp. 306–308.

> **Theorem 25.** Assume $L=(L^{(s)})_{1\le s\le r}\subset\mathbb R^{n\times n}$ satisfies
> $\max_s|\langle L^{(s)}\xi,\eta\rangle|\ne0$ if $\xi,\eta\in\mathbb R^n\setminus\{0\}$, (5.29)
> $\det L^{(s)}=0$ for each $s=1,\dots,r$. (5.30)
> Define $L^{(s)}(D)\vec u=\sum_{i,j=1}^nL^{(s)}_{ij}\partial_ju_i$. Then $\|\vec u\|_{n/(n-1)}\le C\max_s\|L^{(s)}(D)\vec u\|_1$. (5.31)

> **Remark 15.** Obviously condition (5.32) may be reformulated by requiring that the linear subspace $[L^{(s)};s=1,\dots,r]$ of $\mathbb R^{n\times n}$, generated by $L$, is also generated by its singular elements.

The label "(5.32)" in Remark 15 evidently refers to (5.30): in the source, (5.32) is a norm equivalence.

> **Open Problem 3.** What is the smallest $r=r(n)$ for which there is a system $(L^{(s)})_{1\le s\le r}\subset\mathbb R^{n\times n}$ satisfying the assumptions of Theorem 25? Obviously $r(n)\ge n+1$ and from the preceding $r(n)\le2n-1$.
>
> **Open Problem 4.** When is a subspace of $\mathbb R^{n\times n}$ generated by its singular elements?

### 1.2 Conventions

- $\langle L\xi,\eta\rangle=\eta^TL\xi$.
- For a subspace $V\subseteq\mathbb R^{n\times n}$:
  - $\Sigma_V:=\{A\in V:\det A=0\}$ is the set of singular elements;
  - $S_V:=\mathrm{span}\,\Sigma_V$;
  - "$V$ is generated" means $S_V=V$, i.e. (S).
- For a tuple $\mathbf A=(A_1,\dots,A_l)$ of matrices, $\mathrm{span}\,\mathbf A$ is the subspace spanned by its entries; repetitions are allowed.
- Tuples are points of the Euclidean space $(\mathbb R^{m\times n})^l$. "Polynomial on tuples" means a polynomial in the $lmn$ entries.
- $\epsilon_1,\dots,\epsilon_n$ is the standard basis of $\mathbb R^n$, and $e_1,\dots,e_m$ that of $\mathbb R^m$.
- $\|\cdot\|_{op}$ is the operator norm.
- $\alpha(k)$ is the number of ones in the binary expansion of $k$.

### 1.3 Three elementary facts about real polynomials

**Lemma 1.1. PROVED.** If $p\in\mathbb R[x_1,\dots,x_N]$ vanishes on a nonempty open set $U\subseteq\mathbb R^N$, then $p=0$.

*Proof.* Induction on $N$.
- $N=1$: a nonzero polynomial has finitely many roots, and $U$ is infinite.
- $N>1$: $U$ contains a box $U'\times I$. Write $p=\sum_kp_k(x')x_N^k$ with $x'=(x_1,\dots,x_{N-1})$.
  - For $x'\in U'$, the one-variable polynomial $p(x',\cdot)$ vanishes on the interval $I$, so all $p_k(x')=0$.
  - Thus each $p_k$ vanishes on $U'$, so $p_k=0$ by induction. ∎

**Lemma 1.2. PROVED.** If $p\in\mathbb R[x_1,\dots,x_N]$ is nonzero, then $Z(p):=\{x\in\mathbb R^N:p(x)=0\}$ is closed, has empty interior, and has Lebesgue measure $0$.

*Proof.*
- **Closed:** by continuity.
- **Empty interior:** by Lemma 1.1.
- **Measure zero:** induction on $N$, with $N=1$ trivial. Write $p=\sum_kp_k(x')x_N^k$ and pick $k_0$ with $p_{k_0}\ne0$.
  - For $x'\notin Z(p_{k_0})$, the slice $\{x_N:p(x',x_N)=0\}$ is finite.
  - $Z(p_{k_0})\times\mathbb R$ is null by induction.
  - Conclude by Fubini. ∎

**Lemma 1.3 (complex coefficients). PROVED.** Let $P\in\mathbb C[x_1,\dots,x_N]$ be nonzero, and write $P=P_1+iP_2$ with $P_1,P_2\in\mathbb R[x]$.
- Then $P_1,P_2$ are not both $0$.
- $\{x\in\mathbb R^N:P(x)=0\}=Z(P_1)\cap Z(P_2)$ is contained in the zero set of a nonzero real polynomial, so it is closed, nowhere dense and null.
- Consequently, the real points of any proper Zariski-closed subset of $\mathbb C^N$ are nowhere dense and null in $\mathbb R^N$, because such a subset lies in $Z_{\mathbb C}(P)$ for some nonzero $P$ in its ideal.

*Proof.* Immediate from Lemma 1.2. ∎

---

## 2. Reformulation and lower bounds

**Lemma 2.1 (systems ↔ subspaces). PROVED.** For $n\ge1$, $r(n)=\ell(n,n)$, i.e.
$$r(n)=\min\{\dim V:\ V\subseteq\mathbb R^{n\times n}\text{ satisfies (N) and (S)}\}.$$
Moreover (5.29) for a system $(L^{(s)})$ is (N) for $V=\mathrm{span}(L^{(s)})$.

*Proof.*
- **(5.29) ⟺ (N).** For $\xi,\eta\ne0$: $\eta^TL^{(s)}\xi=0$ for all $s$ iff $\eta^TA\xi=0$ for all $A\in V$, by linearity in $A$. So (5.29) holds iff (N) holds for $V$.
- **A system gives a subspace.** If $(L^{(s)})_{s\le r}$ satisfies (5.29) and (5.30), then $V=\mathrm{span}(L^{(s)})$ satisfies (N). It is spanned by the singular $L^{(s)}$, so it satisfies (S), and $\dim V\le r$.
- **A subspace gives a system.** If $V$ satisfies (N) and (S), it contains a basis $L^{(1)},\dots,L^{(\dim V)}$ consisting of singular matrices, since a spanning set contains a basis. This basis is a system satisfying (5.29) and (5.30) with $r=\dim V$. ∎

**Lemma 2.2 ((N) and nonsingular bilinear maps). PROVED.** Let $(M_1,\dots,M_l)$ span $\mathcal M\subseteq\mathbb R^{m\times n}$.
- (a) $\mathcal M$ satisfies (N) iff $B(\xi,u):=(u^TM_s\xi)_{s=1}^l$ is a nonsingular bilinear map $\mathbb R^n\times\mathbb R^m\to\mathbb R^l$.
- (b) Hence every (N)-space has $\dim\mathcal M\ge n\#m$.
- (c) For every integer $k$ with $n\#m\le k\le mn$ there is an (N)-subspace of $\mathbb R^{m\times n}$ of dimension exactly $k$.
- (d) (N) is inherited by every larger subspace.

*Proof.*
- **(a)** $B(\xi,u)=0$ iff $u^TM\xi=0$ for all $M\in\mathcal M$.
- **(b)** Apply (a) to a basis ($l=\dim\mathcal M$).
- **(d)** Obvious from the definition.
- **(c)** Let $B:\mathbb R^n\times\mathbb R^m\to\mathbb R^{n\#m}$ be nonsingular bilinear.
  - Write $B(\xi,u)_s=u^TM_s\xi$; the matrices $M_s$ are uniquely determined.
  - By (a), $\mathrm{span}(M_s)$ satisfies (N). Its dimension is $\le n\#m$, hence $=n\#m$ by (b).
  - Enlarge it one matrix at a time and use (d). Note $n\#m\le mn$, using $(\xi,u)\mapsto\xi\otimes u$. ∎

**Lemma 2.3 ((N) is open). PROVED.** For $\mathbf A=(A_1,\dots,A_l)\in(\mathbb R^{m\times n})^l$ put
$$\mu(\mathbf A):=\min_{|\xi|=|u|=1}\max_s|u^TA_s\xi|.$$
Then:
- $\mathrm{span}\,\mathbf A$ satisfies (N) iff $\mu(\mathbf A)>0$;
- $|\mu(\mathbf A)-\mu(\mathbf A')|\le\max_s\|A_s-A'_s\|_{op}$.

In particular $\mathcal O_l:=\{\mathbf A:\mu(\mathbf A)>0\}$ is open.

*Proof.*
- The minimum is attained, since the product of unit spheres is compact. (N) is homogeneous in $(\xi,u)$, so (N) holds iff $\mu(\mathbf A)>0$.
- For fixed unit $\xi,u$:
$$\big|\max_s|u^TA_s\xi|-\max_s|u^TA'_s\xi|\big|\le\max_s|u^T(A_s-A_s')\xi|\le\max_s\|A_s-A'_s\|_{op}.$$
- Taking the minimum over $(\xi,u)$ preserves this bound. ∎

**Lemma 2.4 (evaluation maps). PROVED.** Let $\mathcal M\subseteq\mathbb R^{m\times n}$ satisfy (N), and let $\xi\ne0$. Then:
- $\Phi_\xi:\mathcal M\to\mathbb R^m$, $M\mapsto M\xi$, is onto;
- hence $\dim\mathcal M\ge m$;
- if $\dim\mathcal M=m$, every nonzero element of $\mathcal M$ is injective, so $\mathcal M$ does not satisfy (S).

*Proof.*
- **Onto.** If $\Phi_\xi$ is not onto, some $u\ne0$ is orthogonal to its image, i.e. $u^TM\xi=0$ for all $M\in\mathcal M$. This contradicts (N).
- **The case $\dim\mathcal M=m$.** Each $\Phi_\xi$ ($\xi\ne0$) is then an isomorphism. So $M\xi\ne0$ for all $M\ne0$ and $\xi\ne0$.
- **Failure of (S).** Every non-injective element is $0$. Since $\mathcal M\ne0$, (S) fails. ∎

**Corollary 2.5 (lower bounds). PROVED.** $\ell(n,m)\ge\max(n\#m,\,m+1)$. In particular $r(n)\ge\max(n\#n,\,n+1)$.

*Proof.* Lemma 2.2(b) and Lemma 2.4. ∎

**Remark 2.6.**
- The bound $r(n)\ge n+1$ is Bourgain–Brezis's "Obviously $r(n)\ge n+1$".
- $\dim\ge\max(n,m+1)$ is Van Schaftingen's Proposition 6.9, in the dual language of §6.
- $n\#m\ge\max(n,m)$, because $B(\xi,\cdot)$ and $B(\cdot,u)$ are injective.
- For the identification of (5.29) with nonsingular bilinear maps (L²-Korn literature), see NOTE §5. Novelty is claimed only for its use here.

---

## 3. Cross-product sections (the key lemma)

**Setup.** Let $m,n\ge1$ and $M_1,\dots,M_{m+1}\in\mathbb R^{m\times n}$. For $\xi\in\mathbb R^n$:
- let $G(\xi)\in\mathbb R^{(m+1)\times m}$ be the matrix whose $s$-th row is $(M_s\xi)^T$, i.e. $G(\xi)_{s,i}=(M_s\xi)_i$;
- for $s=1,\dots,m+1$, let $G(\xi)_{\hat s}$ be the $m\times m$ matrix obtained by deleting row $s$;
- set
$$\nu_s(\xi):=(-1)^{s+m+1}\det G(\xi)_{\hat s}.$$

Each $\nu_s$ is a form (homogeneous polynomial) of degree $m$ in $\xi$. Its coefficients are integer polynomials, homogeneous of degree $m$, in the entries of $(M_1,\dots,M_{m+1})$. The vector $\nu(\xi)$ is the generalized cross product of the $m$ columns of $G(\xi)$.

**Lemma 3.1 (cross-product section). PROVED.**
- (a) For every $\xi\in\mathbb R^n$: $\displaystyle\sum_{s=1}^{m+1}\nu_s(\xi)\,M_s\xi=0$. Hence $N(\xi):=\sum_s\nu_s(\xi)M_s$ satisfies $N(\xi)\xi=0$, so $N(\xi)$ is non-injective for every $\xi\ne0$.
- (b) If $\nu_1,\dots,\nu_{m+1}$ are linearly independent over $\mathbb R$ (as polynomials), then $\mathrm{span}(M_1,\dots,M_{m+1})$ is spanned by $\{N(\xi):\xi\ne0\}$. In particular it satisfies (S). **No assumption (N) is needed.**

*Proof.*
- **(a)** Fix $i\in\{1,\dots,m\}$. Append to $G(\xi)$ a copy of its $i$-th column, obtaining an $(m+1)\times(m+1)$ matrix with two equal columns; its determinant is $0$.
  - Expand this determinant along the appended last column. The minor at position $(s,m+1)$ is $G(\xi)_{\hat s}$. So
$$0=\sum_s(-1)^{s+m+1}G(\xi)_{s,i}\det G(\xi)_{\hat s}=\sum_s\nu_s(\xi)(M_s\xi)_i.$$
  - This holds for each $i$, which proves the identity.
- **(b)** Let $\Lambda:=\mathrm{span}\{\nu(\xi):\xi\in\mathbb R^n\setminus0\}\subseteq\mathbb R^{m+1}$.
  - If $\Lambda\ne\mathbb R^{m+1}$, pick $\lambda\ne0$ orthogonal to $\Lambda$. Then the polynomial $\sum_s\lambda_s\nu_s$ vanishes on $\mathbb R^n\setminus0$, and at $0$ by homogeneity ($m\ge1$). So it is the zero polynomial (Lemma 1.1), contradicting independence.
  - Hence $\Lambda=\mathbb R^{m+1}$. The linear map $c\mapsto\sum_sc_sM_s$ sends $\Lambda$ onto $\mathrm{span}(M_s)$ and sends $\nu(\xi)$ to $N(\xi)$.
  - So $\mathrm{span}\{N(\xi):\xi\neq 0\}=\mathrm{span}(M_s)$. ∎

**Lemma 3.2 (bidiagonal tuple). PROVED.** Let $n\ge2$, and put $e_0=e_{m+1}:=0$. Define
$$E_s:=e_s\epsilon_1^T+e_{s-1}\epsilon_2^T\in\mathbb R^{m\times n},\qquad E_s\xi=\xi_1e_s+\xi_2e_{s-1}\quad(s=1,\dots,m+1).$$
Then $\nu_s(\xi)=(-1)^{s+m+1}\xi_1^{s-1}\xi_2^{m+1-s}$. These $m+1$ forms are distinct monomials up to sign, hence linearly independent. Moreover $\|E_s\|_{op}=1$ for all $s$.

*Proof.*
- **Entries of $G$.** $G(\xi)_{s,i}=\xi_1\delta_{i,s}+\xi_2\delta_{i,s-1}$.
- **Block structure.** Delete row $s$. The rows $t<s$ involve only the columns $i\le s-1$. The rows $t>s$ involve only the columns $i\ge s$, since row $t$ has entries in columns $t$ and $t-1$.
- **The two blocks.**
  - Rows $1..s-1$, columns $1..s-1$: lower bidiagonal with diagonal $\xi_1$.
  - Rows $s+1..m+1$, columns $s..m$: upper bidiagonal with diagonal $\xi_2$, since row $t$ has $\xi_2$ in column $t-1$ and $\xi_1$ in column $t$.
- **Determinant.** $G(\xi)_{\hat s}$ is block diagonal with these two triangular blocks, so $\det G(\xi)_{\hat s}=\xi_1^{s-1}\xi_2^{m+1-s}$.
- **Norm.** $|E_s\xi|^2\in\{\xi_1^2,\ \xi_1^2+\xi_2^2,\ \xi_2^2\}$ is at most $|\xi|^2$, with equality for suitable $\xi$. ∎

**Definition (the polynomial $q$).** For a tuple $\mathbf M=(M_1,\dots,M_{m+1})$, write $\nu_s=\sum_{|\alpha|=m}a_{s,\alpha}(\mathbf M)\xi^\alpha$. Let $\alpha^{(t)}:=(t-1,\,m+1-t,\,0,\dots,0)$ for $t=1,\dots,m+1$, and
$$q(\mathbf M):=\det\big[a_{s,\alpha^{(t)}}(\mathbf M)\big]_{s,t=1}^{m+1}.$$
Then:
- $q$ is a polynomial with integer coefficients in the entries of $\mathbf M$, homogeneous of degree $m(m+1)$;
- $q(\mathbf M)\ne0$ implies that $\nu_1,\dots,\nu_{m+1}$ are linearly independent, since their coefficient vectors are already independent on the columns $\alpha^{(t)}$;
- by Lemma 3.2, $a_{s,\alpha^{(t)}}(\mathbf E)=(-1)^{s+m+1}\delta_{st}$, so $q(\mathbf E)=\pm1$ and **$q$ is not the zero polynomial**.

**Proposition 3.3 (generic tuples span (S)-spaces). PROVED.** Let $n\ge2$, $m\ge1$, $l\ge m+1$. For $\mathbf M=(M_1,\dots,M_l)\in(\mathbb R^{m\times n})^l$ put
$$p_l(\mathbf M):=\prod_{k=m+1}^{l}q(M_1,\dots,M_m,M_k).$$
Then $p_l$ is a nonzero polynomial. If $p_l(\mathbf M)\ne0$, then $\mathrm{span}\,\mathbf M$ satisfies (S).

*Proof.*
- **$p_l\ne0$.** Each factor is a nonzero polynomial on $(\mathbb R^{m\times n})^l$: it is $\pm1$ at any tuple with $(M_1,\dots,M_m,M_k)=(E_1,\dots,E_{m+1})$. The polynomial ring is a domain.
- **(S).** If $p_l(\mathbf M)\ne0$, each $\mathcal M_k:=\mathrm{span}(M_1,\dots,M_m,M_k)$ is spanned by non-injective matrices (Lemma 3.1(b)). These lie in $\mathrm{span}\,\mathbf M=\sum_k\mathcal M_k$. ∎

**Proposition 3.4 (exact test for (S) under (N)). PROVED.** Let $\mathcal M\subseteq\mathbb R^{m\times n}$ have a basis $M_1,\dots,M_l$, and assume $l\geq m+1$.
- For each $(m+1)$-subset $T\subseteq\{1,\dots,l\}$, let $\nu^T(\xi)\in\mathbb R^l$ be the vector supported on $T$ whose entries are the $\nu_s$ of the subtuple $(M_s)_{s\in T}$.
- (a) If no $\lambda\in\mathbb R^l\setminus0$ satisfies $\lambda\cdot\nu^T\equiv0$ for all $T$, then $\mathcal M$ satisfies (S).
- (b) If $\mathcal M$ satisfies (N), the converse holds.

So for (N)-spaces, (S) holds iff the coefficient vectors of all forms $\nu^T_s$ span $\mathbb R^l$ in the following sense: the matrix with rows indexed by $s$ and columns indexed by pairs $(T,\alpha)$ has rank $l$. This is a finite exact test. For $l=m+1$ it reads: **(S) ⟺ the $m+1$ maximal minors $\nu_1,\dots,\nu_{m+1}$ are linearly independent.**

*Proof.*
- **(a)** This is the argument of Lemma 3.1(b), with all $\nu^T(\xi)$ in place of $\nu(\xi)$. Each $\nu^T(\xi)$ gives a non-injective $\sum_s\nu^T_s(\xi)M_s$, by Lemma 3.1(a) for the subtuple.
- **(b), setup.** Let $\xi\ne0$. The map $G(\xi)^T:\mathbb R^l\to\mathbb R^m$, $c\mapsto\sum_sc_sM_s\xi$, is onto (Lemma 2.4). So its kernel $K_\xi=\{c:\ M_c\xi=0\}$, where $M_c:=\sum_s c_sM_s$, has dimension $l-m$.
- **(b), $K_\xi$ is spanned by the $\nu^T(\xi)$.**
  - Choose an $m$-subset $\beta$ with $\det G(\xi)_\beta\ne0$, where $G(\xi)_\beta$ consists of the rows in $\beta$.
  - For $j\notin\beta$, the vector $\nu^{\beta\cup\{j\}}(\xi)$ lies in $K_\xi$ (Lemma 3.1(a)). Its $j$-entry is $\pm\det G(\xi)_\beta\ne0$, and it is supported in $\beta\cup\{j\}$.
  - These $l-m$ vectors are independent, as the coordinates outside $\beta$ show. So they span $K_\xi$.
- **(b), conclusion.** Under (S), the non-injective elements $M_c$ span $\mathcal M$. So $\bigcup_{\xi\ne0}K_\xi$ spans $\mathbb R^l$ ($c\mapsto M_c$ is an isomorphism), hence so do the $\nu^T(\xi)$. Then $\lambda\perp\nu^T(\xi)$ for all $T$ and $\xi$ forces $\lambda=0$. ∎

**Remark 3.5 (consistency checks; NUMERICAL, exact).** By Proposition 3.4(b), the criterion must detect the known failures, and it does.

- **The known failures.** The hyperplane restrictions $(\xi,\eta)\mapsto\xi\eta$ of $\mathbb H$ ($n=3$, $l=4$) and $\mathbb O$ ($n=7$, $l=8$) satisfy (N) but not (S), since their singular set is a hyperplane (STATUS.md §5.3).
- **Detection.** For these, the exact rank of the coefficient matrix of $(\nu_1,\dots,\nu_{n+1})$ is $n<n+1$, as computed on a unisolvent point set.
- **Repair.** A random rational perturbation makes the rank $n+1$.

Script `cross_section_check.py`, part (C); see §9.

---

## 4. The main theorem

**Theorem 4.1. PROVED.** Let $n\ge2$, $m\ge1$, and $d:=\max(n\#m,\,m+1)$.
- The set $\mathcal O_d\setminus Z(p_d)$ is a nonempty open subset of $(\mathbb R^{m\times n})^d$, and it is dense in $\mathcal O_d$.
- For every $\mathbf M$ in it, $\mathrm{span}\,\mathbf M$ satisfies (N) and (S) and has dimension $d$.
- Consequently $\ell(n,m)=\max(n\#m,\,m+1)$.

*Proof.*
- **$\mathcal O_d$ is open and nonempty.** It is open by Lemma 2.3. It is nonempty because $d\ge n\#m$: take a basis of an (N)-space of dimension $n\#m$ (Lemma 2.2(c)), and pad it with zero matrices to length $d$; the span is unchanged.
- **Removing $Z(p_d)$.** By Proposition 3.3 ($d\ge m+1$), $Z(p_d)$ is closed with empty interior (Lemma 1.2). So $\mathcal O_d\setminus Z(p_d)$ is open, dense in $\mathcal O_d$, and nonempty.
- **Properties of the span.** For $\mathbf M$ in this set, $\mathrm{span}\,\mathbf M$ satisfies (N) (Lemma 2.3) and (S) (Proposition 3.3). Its dimension is $\le d$, so $\ell(n,m)\le d$.
- **Conclusion.** Corollary 2.5 gives $\ell(n,m)\ge d$. Hence $\ell(n,m)=d$, and $\dim\mathrm{span}\,\mathbf M=d$. ∎

**Corollary 4.2 (Theorem A). PROVED.** For every $n\ge2$, $r(n)=\max(n\#n,\,n+1)$.
- Explicitly, there are $d=\max(n\#n,n+1)$ singular matrices $L^{(1)},\dots,L^{(d)}$ satisfying (5.29), and no smaller system exists.
- Moreover, $r(n)=n\#n$ if $n\notin\{2,4,8\}$, and $r(n)=n+1$ if $n\in\{2,4,8\}$.

*Proof.*
- **The formula.** Lemma 2.1 and Theorem 4.1 with $m=n$. A basis of singular elements of the $d$-dimensional (N)+(S) space is the system.
- **The dichotomy.** By the Bott–Milnor–Kervaire theorem (CITED: R. Bott, J. Milnor, Bull. AMS 64 (1958) 87–89; M. Kervaire, Proc. Nat. Acad. Sci. 44 (1958) 280–283), a nonsingular bilinear map $\mathbb R^n\times\mathbb R^n\to\mathbb R^n$ exists iff $n\in\{1,2,4,8\}$.
  - So $n\#n\ge n+1$ for $n\notin\{1,2,4,8\}$.
  - $n\#n=n$ for $n\in\{2,4,8\}$, by $\mathbb C$, $\mathbb H$, $\mathbb O$. ∎

**Remark (Grassmannian form).** Let $\mathcal U\subseteq\mathrm{Gr}_d(\mathbb R^{m\times n})$ be the open set of $d$-dimensional (N)-subspaces. The map $\pi$ from linearly independent $d$-tuples onto the Grassmannian is continuous, open and surjective. Hence the (S)-subspaces contain an open dense subset of $\mathcal U$, namely the image of $\mathcal O_d\setminus Z(p_d)$ (restricted to independent tuples).

**Corollary 4.3 (explicit construction). PROVED.** Let $n\ge2$, $m\ge1$, $l\ge m+1$, and let $\mathbf A=(A_1,\dots,A_l)$ satisfy $\mu(\mathbf A)>0$ (any spanning tuple of an (N)-space). Let
$$\mathbf B:=(E_1,\dots,E_m,\underbrace{E_{m+1},\dots,E_{m+1}}_{l-m}),$$
with $E_s$ as in Lemma 3.2. Then for all real $\varepsilon$ with $0<|\varepsilon|<\mu(\mathbf A)$, except at most $(l-m)\,m(m+1)$ values, $\mathrm{span}(\mathbf A+\varepsilon\mathbf B)$ satisfies (N) and (S).

*Proof.*
- **(N).** By Lemma 2.3 and $\|E_s\|_{op}=1$: $\mu(\mathbf A+\varepsilon\mathbf B)\ge\mu(\mathbf A)-|\varepsilon|>0$.
- **(S).** For $k=m+1,\dots,l$ put
$$\phi_k(\varepsilon):=q(A_1+\varepsilon E_1,\dots,A_m+\varepsilon E_m,\ A_k+\varepsilon E_{m+1}).$$
  - This is a polynomial of degree $\le m(m+1)$ in $\varepsilon$. By homogeneity of $q$, its $\varepsilon^{m(m+1)}$-coefficient is $q(\mathbf E)=\pm1$.
  - So $\phi_k\not\equiv0$, and $\phi_k$ has at most $m(m+1)$ roots.
  - Off these roots, $p_l(\mathbf A+\varepsilon\mathbf B)=\prod_k\phi_k(\varepsilon)\ne0$, and Proposition 3.3 applies. ∎

**Remark 4.4.**
- **A recipe.** Corollary 4.3 turns Theorem A into a recipe: take an optimal nonsingular bilinear map, written as matrices $A_s$ (pad with one zero matrix if $n\#n=n$), and add $\varepsilon E_s$. For $n\le9$ this is carried out in exact arithmetic in §9(D), giving an independent check of $r(2..9)=3,4,5,8,8,8,9,16$.
- **Why perturbation is needed.** The unperturbed restrictions of $\mathbb H$, $\mathbb O$ fail (Remark 3.5).
- **Answer to Open Problem 3.** The answer is "$r(n)=n\#n$ (for $n\ne2,4,8$)". Determining $r(n)$ is therefore *equivalent* to the classical, still partly open, problem of determining $n\#n$ (§8).

---

## 5. Theorem A′: the explicit sandwich $r(n)\le n\#n+1$

**Lemma 5.1 (top coefficient). PROVED; NUMERICAL check (§9).** Let $M\in\mathbb R^{n\times n}$ have rank $n-j$ with $1\le j\le n$.
- Write $M=P\,\mathrm{diag}(I_{n-j},0_j)\,Q$ with $P,Q\in GL_n(\mathbb R)$, and let $S:=[e_{n-j+1},\dots,e_n]\in\mathbb R^{n\times j}$.
- Put $W:=P^{-T}S$ and $K:=Q^{-1}S$.

Then:
- $MK=0$ and $W^TM=0$, and $K$, $W$ have rank $j$;
- for every $A$, $t\mapsto\det(A+tM)$ has degree $\le n-j$, and its $t^{n-j}$-coefficient is $\det P\,\det Q\,\det(W^TAK)$.

*Proof.*
- **Reduction.** $\det(A+tM)=\det P\det Q\det(A'+tD)$ with $A'=P^{-1}AQ^{-1}$ and $D=\mathrm{diag}(I_{n-j},0)$.
- **Expansion.** The $i$-th column of $A'+tD$ is $a'_i+te_i$ for $i\le n-j$, and $a'_i$ otherwise. Expanding by multilinearity in the first $n-j$ columns:
  - the degree is $\le n-j$;
  - the $t^{n-j}$-coefficient is $\det[e_1,\dots,e_{n-j},a'_{n-j+1},\dots,a'_n]=\det(S^TA'S)$.
- **Identification.** $S^TA'S=S^TP^{-1}AQ^{-1}S=W^TAK$.
- **The remaining claims.** $MK=PDS=0$ and $W^TM=S^TDQ=0$. ∎

**Lemma 5.2 (compression). PROVED.** If $V\subseteq\mathbb R^{n\times n}$ satisfies (N) and $W,K\in\mathbb R^{n\times j}$ have rank $j$, then $V':=\{W^TAK:A\in V\}\subseteq\mathbb R^{j\times j}$ satisfies (N).

*Proof.* For $\xi',\eta'\ne0$ we have $K\xi'\ne0$, $W\eta'\ne0$, and $\eta'^T(W^TAK)\xi'=(W\eta')^TA(K\xi')$. Now apply (N) for $V$. ∎

**Lemma 5.3 (small (N)-spaces contain invertible matrices). PROVED.** Every (N)-subspace of $\mathbb R^{1\times1}$ or of $\mathbb R^{2\times2}$ contains an invertible matrix.

*Proof.*
- **Size $1$:** the space is $\mathbb R$.
- **Size $2$:** let $V'$ satisfy (N), and suppose all its elements are singular.
  - **Choice of $X_1,X_2$.** By Lemma 2.4 there are $X_1,X_2\in V'$ with $X_1e_1=e_1$ and $X_2e_1=e_2$, i.e. $X_1=\begin{pmatrix}1&a\\0&b\end{pmatrix}$ and $X_2=\begin{pmatrix}0&c\\1&d\end{pmatrix}$.
  - **Forced shape.** $\det X_1=b=0$ and $\det X_2=-c=0$. Then $\det(X_1+tX_2)=\det\begin{pmatrix}1&a\\t&td\end{pmatrix}=t(d-a)$, so $d=a$.
  - **Common kernel vector.** Both $X_1$ and $X_2$ kill $\xi_0:=(-a,1)^T$.
  - **An invertible element.** By Lemma 2.4 there is $Y\in V'$ with $Y\xi_0=e_1$. Choose $s,t$ with $Ye_1+se_1+te_2=e_2$. Then $Z:=Y+sX_1+tX_2$ maps $e_1\mapsto e_2$ and $\xi_0\mapsto e_1$. Since $\{e_1,\xi_0\}$ is a basis, $Z$ is invertible. Contradiction. ∎

**Theorem 5.4 (T1′). PROVED.** Let $n\ge2$, and let $V_0\subseteq\mathbb R^{n\times n}$ satisfy (N). Put $j:=1$ if $n$ is even and $j:=2$ if $n$ is odd, so $n-j$ is odd. Let $M$ be any matrix of rank $n-j$; $M\in V_0$ is allowed. Then $V:=V_0+\mathbb RM$ satisfies (N) and (S). Taking $\dim V_0=n\#n$ gives $r(n)\le n\#n+1$.

*Proof.*
- **(N)** holds by Lemma 2.2(d).
- **The top coefficient is not identically zero.** Let $c(A):=\det P\det Q\det(W^TAK)$ for $A\in V_0$, with $P,Q,W,K$ from Lemma 5.1. This is a polynomial on $V_0$.
  - By Lemma 5.2 the compression $W^TV_0K\subseteq\mathbb R^{j\times j}$ satisfies (N).
  - By Lemma 5.3 it contains an invertible $W^TA_1K$, so $c(A_1)\ne0$.
  - Hence $\mathcal G:=\{A\in V_0:c(A)\ne0\}$ is open and dense in $V_0$ (Lemma 1.2).
- **Singular elements.** For $A\in\mathcal G$, $t\mapsto\det(A+tM)$ has exact odd degree $n-j$, hence a real root $t_A$, and $A+t_AM\in\Sigma_V$. Also $M\in\Sigma_V$, since $\mathrm{rank}\,M<n$.
- **Spanning.** So $S_V\ni(A+t_AM)-t_AM=A$ for all $A\in\mathcal G$. A dense subset of $V_0$ spans $V_0$, hence $S_V\supseteq V_0+\mathbb RM=V$. ∎

**Proposition 5.5 (an elliptic criterion). PROVED.** Let $V$ satisfy (N) and contain a matrix $M$ of rank $n-1$ (if $n$ is even) or $n-2$ (if $n$ is odd). Then $V$ is generated.

*Proof.* Apply Theorem 5.4 with $V_0:=V$; then $V_0+\mathbb RM=V$. ∎

**Remark 5.6 (FAILED variant).** For odd $n$, adding an **invertible** $M$ also makes $\det(A+tM)$ of odd degree $n$, so $A+t_AM$ is singular for all $A$. But $M$ itself is then not singular, and the singular elements can all lie in a hyperplane: this is exactly the situation of O3 (§7), e.g. the restriction of $\mathbb H$ for $n=3$. The rank-$(n-2)$ choice makes $M$ itself singular, which closes this gap (NOTE §4 audit point).

---

## 6. Theorem B: the rectangular problem $l^*(n,m)$

### 6.1 Van Schaftingen's definitions and results (CITED, verbatim)

Source: J. Van Schaftingen, *Limiting Sobolev inequalities for vector fields and canceling linear differential operators*, J. Eur. Math. Soc. 15 (2013) 877–921.

Conventions: $A(D)$ is homogeneous of order $k$ on $\mathbb R^n$, from $V$ to $E$, with symbol $A(\xi)\in L(V,E)$.

> **Def. 1.1.** $A(D)$ is *elliptic* if for every $\xi\in\mathbb R^n\setminus\{0\}$, $A(\xi)$ is one-to-one.
>
> **Def. 1.2.** $A(D)$ is *canceling* if $\bigcap_{\xi\in\mathbb R^n\setminus\{0\}}A(\xi)[V]=\{0\}$.
>
> **Theorem 1.3.** Let $A(D)$ be a homogeneous linear differential operator of order $k$ on $\mathbb R^n$ from $V$ to $E$. The estimate $\|D^{k-1}u\|_{L^{n/(n-1)}}\le C\|A(D)u\|_{L^1}$ holds for every $u\in C_c^\infty(\mathbb R^n;V)$ if and only if $A(D)$ is elliptic and canceling.
>
> **§6.2** (p. 898): Bourgain–Brezis proved the estimate "for an elliptic operator $A(D)$ under the structural condition that there exist a basis $e_1,\dots,e_\ell$ of $E$ and vectors $\xi_1,\dots,\xi_\ell\in\mathbb R^n\setminus\{0\}$ such that for every $i$, $e_i\perp A(\xi_i)[V]$. This condition is in fact equivalent to the cancellation condition". Footnote 3: "The statement and proof of [9, Theorem 25] are written for $\dim V=n$; the arguments adapt straightforwardly to the case when $\dim V\ne n$."
>
> **Proposition 6.2** (p. 899). The operator $A(D)$ is canceling if and only if $\mathrm{span}\bigcup_{\xi\in\mathbb R^n\setminus\{0\}}A(\xi)[V]^\perp=E$.
>
> **Proposition 6.9.** Assume that $A(D)$ is a differential operator of order 1 on $\mathbb R^n$ from $V$ to $E$ that is canceling and elliptic. Then $\dim E>\dim V$ and $\dim E\ge n$.
>
> **Definition and (6.1)** (§6.3.5): "If we define $l^*(n,m)$ to be the minimal dimension $l$ such that there is a canceling elliptic linear differential operator on $\mathbb R^n$ from $\mathbb R^m$ to $\mathbb R^l$, by Propositions 6.7 and 6.9 we have $\max(n,m+1)\le l^*(n,m)\le m+n-1$." Further: "We thus have $7\le l^*(4,6)\le8$."
>
> **§6.3.5, later:** "The previous example shows that $l^*(4,3)=4$ … showing that $l^*(8,7)=8$."

### 6.2 The dictionary

Let $A(D)$ be first order from $\mathbb R^m$ to $\mathbb R^l$, so $A(\xi)u=\sum_j\xi_jA_ju$ with $A_j\in\mathbb R^{l\times m}$.
- For $c\in\mathbb R^l$, define $M_c\in\mathbb R^{m\times n}$ by $u^TM_c\xi=c\cdot A(\xi)u$, i.e. $M_c\xi=A(\xi)^Tc$.
- Let $\mathcal M_A:=\{M_c:c\in\mathbb R^l\}$. Its dimension is $\le l$.
- Conversely, every subspace $\mathcal M\subseteq\mathbb R^{m\times n}$ with a spanning tuple $(M_1,\dots,M_l)$ defines an operator: $A(\xi)u:=(u^TM_s\xi)_{s=1}^l$, for which $M_c=\sum_sc_sM_s$.

**Lemma 6.1. PROVED.**
- (a) $A(D)$ is elliptic iff $\mathcal M_A$ satisfies (N).
- (b) $A(\xi)[\mathbb R^m]^\perp=\{c:\ M_c\xi=0\}$.
- (c) $A(D)$ is canceling iff $\mathcal M_A$ satisfies (S).
- (d) Consequently $l^*(n,m)=\ell(n,m)$, and $r(n)=l^*(n,n)$.

*Proof.*
- **(a)** $A(\xi)u=0$ iff $c\cdot A(\xi)u=0$ for all $c$, iff $u^TM\xi=0$ for all $M\in\mathcal M_A$.
- **(b)** $c\perp A(\xi)[\mathbb R^m]$ iff $A(\xi)^Tc=0$ iff $M_c\xi=0$.
- **(c), the cancellation side.** Here Van Schaftingen's $V$ is $\mathbb R^m$. By Proposition 6.2, which is elementary since $\bigcap_\xi A(\xi)[\mathbb R^m]=(\bigcup_\xi A(\xi)[\mathbb R^m]^\perp)^\perp$, cancellation holds iff $Z:=\{c:\ M_c\text{ is non-injective}\}$ spans $\mathbb R^l$. Note $Z=\bigcup_{\xi\ne0}A(\xi)[\mathbb R^m]^\perp$ by (b).
- **(c), comparison with (S).** Let $\pi:c\mapsto M_c$ (linear, onto $\mathcal M_A$). Then $Z=\pi^{-1}(\Sigma')$, where $\Sigma'$ is the set of non-injective elements of $\mathcal M_A$. Since $0\in\Sigma'$, we have $\ker\pi\subseteq Z$.
  - If $\mathrm{span}\,Z=\mathbb R^l$, then $\mathrm{span}\,\Sigma'=\pi(\mathrm{span}\,Z)=\mathcal M_A$.
  - Conversely, if $\mathrm{span}\,\Sigma'=\mathcal M_A$, then $\mathrm{span}\,Z\supseteq\ker\pi$ and $\pi(\mathrm{span}\,Z)=\mathcal M_A$, so $\mathrm{span}\,Z=\mathbb R^l$.
- **(d), $l^*\ge\ell$.** An elliptic canceling operator with $l$ components gives an (N)+(S)-space of dimension $\le l$.
- **(d), $l^*\le\ell$.** An (N)+(S)-space $\mathcal M$ with a basis $M_1,\dots,M_l$ gives an operator with $l$ components that is elliptic and canceling, by (a) and (c).
- **(d), $r(n)$.** $r(n)=\ell(n,n)$ is Lemma 2.1. For $m=n$, $A(\xi)u=(\langle L^{(s)}\xi,u\rangle)_s$ is the symbol of Bourgain–Brezis's $(L^{(s)}(D))_s$, and $\mathcal M_A=\mathrm{span}(L^{(s)})$. ∎

**The relation requested in T2.** For the Bourgain–Brezis system $L^{(1)},\dots,L^{(r)}$:
- (5.29) is ellipticity (Def. 1.1) of $u\mapsto(L^{(s)}(D)u)_s$;
- "$\mathrm{span}(L^{(s)})$ is generated by its singular elements" (Remark 15, i.e. (S)) is exactly cancellation (Def. 1.2), by Lemma 6.1(c), i.e. by V.S. Proposition 6.2;
- V.S.'s "structural condition" ($e_i\perp A(\xi_i)[V]$ for a basis $(e_i)$) is (S) written in the coefficient space: $e_i\perp A(\xi_i)[V]$ iff $M_{e_i}\xi_i=0$;
- by V.S. Theorem 1.3, (5.31) holds **iff** (N) and (S) hold. So $r(n)$ is also the minimal number of first-order scalar components $L(D)u$ controlling $\|u\|_{n/(n-1)}$ in Bourgain–Brezis's form.

Theorem A itself is purely algebraic and does not use Theorem 1.3.

### 6.3 Theorem B

**Theorem B. PROVED** (Theorem 4.1 + Lemma 6.1; numerical values CITED as indicated).
- (i) $l^*(n,m)=\max(n\#m,\,m+1)$ for all $n\ge2$, $m\ge1$.
- (ii) Elementary part, not using §3: $l^*(n,m)\ge n\#m\ge n\circ m$. If $m<n$, every elliptic first-order operator from $\mathbb R^m$ is canceling, so $l^*(n,m)=n\#m$.
- (iii) $l^*(4,6)=8$. This settles Van Schaftingen's "$7\le l^*(4,6)\le 8$" using only (ii) and his upper bound.
- (iv) $l^*(n,m)=n+m-1$ (V.S.'s Proposition 6.7 is optimal) whenever $\binom{n+m-2}{n-1}$ is odd.
- (v) Further explicit values:
  - $l^*(n,1)=n$;
  - $l^*(2,m)=m+1$;
  - $l^*(4,3)=4$ and $l^*(8,7)=8$ (as V.S.);
  - $l^*(3,4)=5$;
  - more generally $l^*(n,m)=\max(n\circ m,\,m+1)$ whenever $\min(n,m)\le9$.
- (vi) $l^*(n,m)=n\#m$ unless $n\#m=m$. The case $n\#m=m$ happens iff $n\le\rho(m)$ (Hurwitz–Radon number; CITED: Adams, Ann. of Math. 75 (1962) 603–632, via vector fields on spheres), and then $l^*(n,m)=m+1$.

*Proofs.*
- **(i)** Theorem 4.1 and Lemma 6.1(d).
- **(ii), first inequality.** $l^*\ge n\#m$ by Lemma 2.2(b) and Lemma 6.1.
- **(ii), Hopf–Stiefel.** $n\#m\ge n\circ m$ is the Hopf–Stiefel theorem (CITED: H. Hopf, Comment. Math. Helv. 13 (1940/41) 219–239; E. Stiefel, ibid. 201–218). The form used is the one in Shapiro's notes, Theorem 6: if a nonsingular bilinear $[r,s,k]$ exists, then $(x+y)^k=0$ in $\mathbb F_2[x,y]/(x^r,y^s)$, equivalently $\binom ki$ is even for all $k-s<i<r$. Here $r\circ s$ is the least such $k$ (Shapiro, Def. 8).
- **(ii), the case $m<n$.** Every $M\in\mathbb R^{m\times n}$ has nontrivial kernel, so (S) is automatic, and $\ell(n,m)=n\#m$ by Lemma 2.2(c). The formula in (i) agrees, since $n\#m\ge n\ge m+1$.
- **(iii), $4\circ6=8$.**
  - For $k=7$ the relevant $i$ are $2,3$, and $\binom72=21$ is odd.
  - For $k=8$ the only relevant $i$ is $3$, and $\binom83=56$ is even.
  - Hence $l^*(4,6)\ge8$. Equality: V.S.'s upper bound. Alternatively, (i) with $4\#6=8$, where $4\#6\le8$ comes from restricting octonion multiplication to $\mathbb R^4\times\mathbb R^6\subseteq\mathbb O\times\mathbb O$.
- **(iv)** In $\mathbb F_2[x,y]/(x^n,y^m)$, $(x+y)^{n+m-2}=\binom{n+m-2}{n-1}x^{n-1}y^{m-1}$. So $n\circ m=n+m-1$ when this coefficient is odd. Then $l^*\ge n+m-1$, which is V.S.'s upper bound (6.1).
- **(v)**
  - $l^*(n,1)$: $n\#1=n$.
  - $l^*(2,m)$: $2\#m\in\{m,m+1\}$ ($\mathbb C$-multiplication for even $m$; $2\circ m=m+1$ for odd $m$).
  - $l^*(4,3)$: $4\#3=4$.
  - $l^*(8,7)$: $8\#7=8$.
  - $l^*(3,4)$: $3\#4=3\circ4=4$, since $\binom41,\binom42$ are even and $\binom30$ is odd; so $\max(4,5)=5$. This agrees with the exact certificate R4 in STATUS.md.
  - $\min(n,m)\le 9$: Shapiro's Lemma 9, "If $r\le9$ then $r*s=r\#s=r\circ s$" (CITED, *secondary*: D. B. Shapiro, *Products of sums of squares*, lecture notes, Lecture 1, 1999), using symmetry $n\#m=m\#n$.
- **(vi)** If $n\#m\ge m+1$, then (i) gives $n\#m$. $n\#m=m$ means a nonsingular bilinear $[n,m,m]$; this yields $n-1$ independent vector fields on $S^{m-1}$, so $n\le\rho(m)$ by Adams, and conversely Hurwitz–Radon matrices give one. ∎

### 6.4 What a Bertini-type proof of (i) would have needed (for the record)

STATUS.md R3 sketched (i) via the variety $D_{n,m}=\{X\in\mathbb C^{m\times n}:\mathrm{rank}\,X<n\}$ ($m\ge n$). That route would need:
- (a) $D_{n,m}$ is irreducible of codimension $m-n+1$. It is the image of $\{(X,\xi):X\xi=0\}$, a vector bundle over $\mathbb P^{n-1}$.
- (b) Bertini irreducibility for $\mathbb P(V)\cap\mathbb P(D_{n,m})$ when $\dim V-1-(m-n+1)\ge1$.
- (c) A "general position" lemma: a general linear section of a nondegenerate irreducible variety is nondegenerate.
- (d) Smooth real points (rank exactly $n-1$) of the section, via transversality, and Zariski density of real points near a smooth real point.

Theorem 4.1 makes (a)–(d) unnecessary, because the explicit sections $N(\xi)$ of Lemma 3.1 produce the spanning non-injective elements directly.

---

## 7. Theorem C: Open Problem 4, partial answers

Notation: $V\subseteq M_n(\mathbb K)$, $\Sigma_V$ is its set of singular elements, $S_V=\mathrm{span}\,\Sigma_V$. Following de Seguins Pazzis (dSP, Def. 1), a linear subspace $H\subseteq M_n(\mathbb K)$ has a *trivial spectrum* if no matrix of $H$ has a nonzero invariant vector, equivalently no element has a nonzero eigenvalue in $\mathbb K$.

**O1 (criterion; any field $\mathbb K$). PROVED.** For a linear subspace $V\ne0$ of $M_n(\mathbb K)$, the following are equivalent:
- (a) $S_V\ne V$;
- (b) there are a linear hyperplane $H\subset V$ and $A_0\in V\setminus H$ with $A_0+H\subseteq GL_n(\mathbb K)$;
- (c) $V=\mathbb KA_0\oplus H$ with $A_0\in GL_n(\mathbb K)$ and $A_0^{-1}H$ of trivial spectrum.

*Proof.*
- **(a)⇒(b).** Choose a hyperplane $H\supseteq S_V$ and $A_0\in V\setminus H$. Then $A_0+H\subseteq V\setminus H\subseteq V\setminus\Sigma_V$.
- **(b)⇒(a).** Each $X\in V\setminus H$ equals $\lambda(A_0+h)$ with $\lambda\ne0$, so it is invertible. Hence $\Sigma_V\subseteq H$ and $S_V\subseteq H$.
- **(b)⇔(c).**
  - $A_0+H\subseteq GL_n$ iff $A_0$ is invertible and $I+A_0^{-1}h$ is invertible for all $h\in H$.
  - The latter means $-1$ is never an eigenvalue of $A_0^{-1}h$.
  - Scaling $h$, this means no $A_0^{-1}h$ has a nonzero eigenvalue in $\mathbb K$. ∎

**O2 (sharp threshold).**
- (i) **PROVED for $\mathbb K=\mathbb R$; CITED for any field.** If $\dim V\ge\binom n2+2$, then $S_V=V$.
- (ii) **PROVED.** The bound is sharp over every field: $\mathbb KI_n\oplus NT_n(\mathbb K)$, with $NT_n$ the strictly upper triangular matrices, has dimension $\binom n2+1$ and is not generated. Over $\mathbb R$, also $\mathbb RI_n\oplus\mathrm{Skew}_n$ is not generated, and moreover it **satisfies (N)**.
- (iii) **CITED + PROVED reduction.** Boundary case $\dim V=\binom n2+1$ over $\mathbb R$: $S_V\ne V$ iff $V\sim\mathbb RI_n\oplus\big(A_{n_1}(\mathbb R)\vee\cdots\vee A_{n_p}(\mathbb R)\big)$ for some $n_1+\dots+n_p=n$.
  - Here $\sim$ is equivalence $V\mapsto PVQ$, $A_k$ is the space of alternate (= skew-symmetric) $k\times k$ matrices, and $\vee$ is block upper triangular with arbitrary off-diagonal block (dSP Notation 3).
  - Over a field with $\#\mathbb K\ge3$, the same holds with $P_kA_{n_k}(\mathbb K)$, $P_k$ non-isotropic (dSP Def. 5).

*Proof.*
- **(i), over $\mathbb R$.** Otherwise, by O1, $A_0^{-1}H$ has trivial spectrum and $\dim H\ge\binom n2+1$.
  - Every nonzero real symmetric matrix has a nonzero real eigenvalue (spectral theorem). So $A_0^{-1}H\cap\mathrm{Sym}_n(\mathbb R)=0$.
  - Hence $\dim H\le n^2-\binom{n+1}2=\binom n2$. Contradiction.
- **(i), any field.** dSP Theorem 1: "Let $V$ be a linear subspace of $M_n(\mathbb K)$ with a trivial spectrum. Then $\dim V\le\binom n2$." dSP attributes this, for an arbitrary field, to Quinlan [LAA 434 (2011) 1580–1587] and to dSP [LAA 435 (2011) 147–151]. Apply it to $A_0^{-1}H$, which has dimension $\dim V-1$.
- **(ii), $NT_n$.** $\lambda I+N$ ($N$ strictly upper triangular) is invertible iff $\lambda\ne0$. So $\Sigma_V=NT_n$ is a hyperplane of $V$.
- **(ii), $\mathrm{Skew}_n$, not generated.** Skew matrices have purely imaginary eigenvalues, so $sI+K$ is invertible for $s\ne0$.
- **(ii), $\mathrm{Skew}_n$, (N).** Let $\xi,\eta\ne0$.
  - If $\eta^T\xi\ne0$, use $I$.
  - Otherwise use $K=\eta\xi^T-\xi\eta^T$: $\eta^TK\xi=|\eta|^2|\xi|^2-(\eta\cdot\xi)^2=|\eta|^2|\xi|^2>0$.
- **(iii), reduction.** By O1, $S_V\ne V$ iff $V$ contains an affine hyperplane $\mathcal A\subseteq GL_n$, of dimension $\binom n2$.
- **(iii), dSP Corollary 8** (CITED, verbatim): "Let $\mathcal V$ be an affine subspace of $M_n(\mathbb R)$ included in $GL_n(\mathbb R)$ with dimension $\binom n2$. Then there is a unique list $(n_1,\dots,n_p)$ of positive integers such that $n=n_1+\dots+n_p$ and $\mathcal V\sim I_n+\big(A_{n_1}(\mathbb R)\vee\cdots\vee A_{n_p}(\mathbb R)\big)$." For $\#\mathbb K\ge3$ the same comes from dSP Theorem 7.
- **(iii), passing to spans.** $\mathrm{span}(P\mathcal A'Q)=P\,\mathrm{span}(\mathcal A')\,Q$, and $\mathrm{span}(I+W)=\mathbb RI\oplus W$ for a linear $W\not\ni I$.
- **(iii), the converse.** Such spaces are not generated: $I+(A_{n_1}\vee\cdots)$ consists of block-triangular matrices with diagonal blocks $I+\text{skew}$, which are invertible. ∎

**Remark (relevance to Open Problem 3).** For $n=3$, $\mathbb RI\oplus\mathrm{Skew}_3$ is a 4-dimensional (N)-space, so it has dimension $r(3)$, but it is not generated. This is the hyperplane restriction of $\mathbb H$ in disguise, and it shows that (N) plus minimal dimension does not force (S).

**O3 (odd $n$). PROVED.** Let $n$ be odd, $V\subseteq\mathbb R^{n\times n}$, and $V\cap GL_n\ne\emptyset$. Then:
- $S_V\ne V$ iff $\Sigma_V$ is exactly a linear hyperplane of $V$;
- in that case $\det|_V$ has a real linear factor;
- in particular, if $\det|_V$ is irreducible over $\mathbb R$, then $V$ is generated.

*Proof.*
- **"If".** Trivial.
- **"Only if", setup.** By O1, $V=\mathbb RA_0\oplus H$ with $\Sigma_V\subseteq H$ and $A_0$ invertible.
- **"Only if", every $h\in H$ is singular.** For $h\in H$, $t\mapsto\det(h+tA_0)=\det A_0\det(A_0^{-1}h+tI)$ has exact odd degree $n$, hence a real root $t_h$.
  - Then $h+t_hA_0\in\Sigma_V\subseteq H$, so $t_hA_0\in H$, so $t_h=0$.
  - So $\det h=0$. Thus $\Sigma_V=H$.
- **Linear factor.** Write $H=\ker\ell$, and choose coordinates on $V$ with $\ell=x_1$. Then $\det|_V=x_1g+f(0,x_2,\dots)$, and $f(0,\cdot)\equiv0$ as a function, hence as a polynomial (Lemma 1.1).
- **Irreducible case.** An irreducible $\det|_V$ has degree $n\ge3$ and no linear factor; it is nonzero, so $V\cap GL_n\ne\emptyset$. ∎

**O4′ (generic subspaces). PROVED.**
- (a) For every $n\ge2$ and $k\ge n+1$, all $k$-tuples outside the zero set of the nonzero polynomial $p_k$ (Proposition 3.3, $m=n$) span generated subspaces.
- (b) For odd $n$ and $k\ge3$, all $k$-tuples outside the zero set of the nonzero polynomial $\Delta$ (Lemma A.5) span generated subspaces.
- (c) For even $n$ and $2\le k\le\rho(n)$, the non-generated $k$-dimensional subspaces contain a nonempty open set.

*Proof.*
- **(a)** Proposition 3.3.
- **(b)** Lemma A.5 makes $f_{\mathbf A}(t)=\det(\sum_it_iA_i)$ irreducible over $\mathbb C$, hence over $\mathbb R$. Then $\det|_V$ has no real linear factor, even if $\mathbf A$ is dependent: $f_{\mathbf A}=\det|_V\circ L$ with $L:t\mapsto\sum_it_iA_i$ linear and onto $V$, so a factorization $\det|_V=\ell h$ would give $f_{\mathbf A}=(\ell\circ L)(h\circ L)$ with both factors nonconstant ($n\ge3$). Also $V\cap GL_n\ne\emptyset$ since $f_{\mathbf A}\not\equiv0$. Now apply O3.
- **(c)** $\{V:\ V\setminus0\subseteq GL_n\}$ is open (compactness of the unit sphere of $V$). It is nonempty for $k\le\rho(n)$, by Hurwitz–Radon matrices: a nonsingular bilinear $[k,n,n]$ gives $k$ matrices all of whose nonzero combinations are invertible. Such $V$ have $\Sigma_V=\{0\}$. ∎

**O5 (exact finite test under (N)). PROVED.** Proposition 3.4: for an (N)-space with a basis $M_1,\dots,M_l$, $V$ is generated iff the circuit forms $\nu^T$ have no common linear relation. For rational data this is decidable by exact linear algebra.

**O6 ($n=2$). PROVED.** For $V\subseteq\mathbb R^{2\times2}$, let $q_V:=\det|_V$, a quadratic form. Then:
- $V$ is generated iff $q_V\equiv0$ or $q_V$ is indefinite;
- every $V$ with $\dim V\ge3$ is generated.

*Proof.*
- **$q_V\equiv0$:** then $\Sigma_V=V$.
- **$q_V$ indefinite:** diagonalize $q_V=\sum_{i\le a}x_i^2-\sum_{a<i\le a+b}x_i^2$ with $a,b\ge1$. The isotropic vectors $e_i\pm e_j$ ($i\le a<j\le a+b$) and $e_k$ ($k>a+b$) span $V$, since $e_i=\tfrac12[(e_i+e_j)+(e_i-e_j)]$.
- **$q_V$ semidefinite and $\not\equiv0$:** $q_V(x)=0$ iff $x\in\mathrm{rad}(q_V)$ (Cauchy–Schwarz for semidefinite forms). So $S_V=\mathrm{rad}(q_V)\ne V$.
- **$\dim V\ge3$.** $\det=ad-bc$ has signature $(2,2)$: it is positive definite on $\mathrm{span}(I,J)$, with $J$ the rotation by $\pi/2$, and negative definite on $\mathrm{span}\big(\mathrm{diag}(1,-1),\begin{pmatrix}0&1\\1&0\end{pmatrix}\big)$. A subspace of dimension $\ge3$ meets both 2-planes nontrivially, so $q_V$ is indefinite. ∎

---

## 8. T4: consequences table and asymptotics

By Theorem A, $r(n)=\max(n\#n,n+1)$. The lower bounds for $n\#n$ used below are:
- (HS) $n\#n\ge n\circ n=2^{\lceil\log_2n\rceil}$ (Hopf–Stiefel; values NUMERICAL, §9(1));
- (Imm) if $n\#n>n$, then $n\#n\ge\mathrm{Imm}(\mathbb RP^{n-1})+1$, where $\mathrm{Imm}$ is the least dimension of a Euclidean space into which the manifold immerses.

(Imm) is CITED from Adem 1971, §6: "The real projective space $P^{n-1}$ has an immersion in $\mathbb R^{t-1}$ if and only if there exists a nonsingular skew-linear map $\mathbb R^n\times\mathbb R^n\to\mathbb R^t$, with $t>n$." A nonsingular bilinear map is skew-linear. The same implication is in Shapiro's notes: "A nonsingular $[r,r,n]$ provides an immersion of $P^{r-1}$ into euclidean space $\mathbb R^{n-1}$."

The nonimmersion results are quoted from D. Davis's online *Table of immersions and embeddings of real projective spaces* (*secondary*; each entry is attributed there to its original paper, listed in the last column):
- [BB] Baum–Browder, Topology 3 (1965) 305–336;
- [G] Gitler, Topology 7 (1968) 47–53;
- [J] James, Bull. AMS 69 (1963) 231–238;
- [AG] Adem–Gitler, Bol. Soc. Mat. Mex. 9 (1964) 37–50;
- [R85] Randall, AMS Contemp. Math. 36 (1985) 145–149;
- [AD] Astey–Davis, Bol. Soc. Mat. Mex. 24 (1980) 15–22.

The upper bounds are the entries of the table in J. Adem, *On nonsingular bilinear maps II*, Bol. Soc. Mat. Mexicana (2) 16 (1971) 64–70, §6, pp. 69–70. Adem: "The cases without * are the best possible, in the sense that for the given $n$ the $t=\varphi(n)$ is the minimal." In the table below, every unstarred entry of Adem coincides with the lower bound in our column 3. This was checked row by row, so these values do not depend on trusting the "best possible" remark.

| $n$ | $n\#n$ | lower bound (source) | upper bound (source) | $r(n)$ |
|---|---|---|---|---|
| 2 | 2 | trivial | $\mathbb C$ | **3** |
| 3 | 4 | $3\circ3=4$ (HS) | $\mathbb H$ restricted | **4** |
| 4 | 4 | trivial | $\mathbb H$ | **5** |
| 5 | 8 | $5\circ5=8$ (HS) | $\mathbb O$ restricted | **8** |
| 6 | 8 | HS | $\mathbb O$ restricted | **8** |
| 7 | 8 | HS | $\mathbb O$ restricted | **8** |
| 8 | 8 | trivial | $\mathbb O$ | **9** |
| 9 | 16 | HS | Shapiro Lemma 9; Adem | **16** |
| 10 | 16 | HS | Shapiro (normed $[10,10,16]$); Adem | **16** |
| 11 | 17 | $P^{10}\not\subset\mathbb R^{15}$ [BB] | Adem | **17** |
| 12 | 17 | $P^{11}\not\subset\mathbb R^{15}$ [BB] | Adem | **17** |
| 13 | 19 | $P^{12}\not\subset\mathbb R^{17}$ [G] | Adem | **19** |
| 14 | 23 | $P^{13}\not\subset\mathbb R^{21}$ [G] | Adem | **23** |
| 15 | 23 | $P^{14}\not\subset\mathbb R^{21}$ [G] | Adem | **23** |
| 16 | 23 | $P^{15}\not\subset\mathbb R^{21}$ [J] | Lam 1967 (Adem §1, table) | **23** |
| 17 | 32 | HS | Adem | **32** |
| 18 | 32 | HS | Adem | **32** |
| 19 | 33 | $P^{18}\not\subset\mathbb R^{31}$ [BB] | Adem | **33** |
| 20 | 33–35 | $P^{19}\not\subset\mathbb R^{31}$ [BB] | Adem \*35 | **33 ≤ r ≤ 35** |
| 21 | 35 | $P^{20}\not\subset\mathbb R^{33}$ [G] | Adem | **35** |
| 22 | 39 | $P^{21}\not\subset\mathbb R^{37}$ [AG] | Adem | **39** |
| 23 | 39 | $P^{22}\not\subset\mathbb R^{37}$ [AG] | Adem | **39** |
| 24 | 39 | $P^{23}\not\subset\mathbb R^{37}$ [AG] | Adem | **39** |
| 25 | 39–47 | $P^{24}\not\subset\mathbb R^{37}$ [AG] | Adem \*47 | 39 ≤ r ≤ 47 |
| 26 | 47–48 | $P^{25}\not\subset\mathbb R^{45}$ [AG] | Adem \*48 | 47 ≤ r ≤ 48 |
| 27 | 47–50 | $P^{26}\not\subset\mathbb R^{45}$ [AG] | Adem \*50 | 47 ≤ r ≤ 50 |
| 28 | 47–50 | $P^{27}\not\subset\mathbb R^{45}$ [AG] | Adem \*50 | 47 ≤ r ≤ 50 |
| 29 | 48–52 | $P^{28}\not\subset\mathbb R^{46}$ [R85] | Adem \*52 | 48 ≤ r ≤ 52 |
| 30 | 48–54 | $P^{29}\not\subset\mathbb R^{46}$ [R85] | Adem \*54 | 48 ≤ r ≤ 54 |
| 31 | 48–54 | $P^{30}\not\subset\mathbb R^{46}$ [AD] | Adem \*54 | 48 ≤ r ≤ 54 |
| 32 | 54 | $P^{31}\not\subset\mathbb R^{52}$ [J] | Adem (Milgram's map, Adem §5) | **54** |
| 33 | 64 | $33\circ33=64$ (HS) | $2n-2$ (Lam 1968, below) | **64** |

**Notes on the table.**
- Bourgain–Brezis's bounds were $n+1\le r(n)\le 2n-1$.
- "$P^k\not\subset\mathbb R^j$" means $P^k$ does not immerse in $\mathbb R^j$, hence $n\#n\ge j+2$.
- For $n\le 8$ the upper bounds are restrictions of the bilinear maps of $\mathbb C,\mathbb H,\mathbb O$ to coordinate subspaces.
- For $n=16$, Shapiro's notes also state "K. Y. Lam (1972), (1985) proved that $16\#16=23$" (*secondary*; I did not see Lam's 1972/1985 papers). The row above uses instead James's nonimmersion of $P^{15}$ in $\mathbb R^{21}$ and Lam's 1967 map.
- The lower bounds for $n=25,\dots,31$ are the ones obtainable from (Imm) and Davis's table. I do not claim they are the best known.
- $n=20$: Adem asks "Can we have $\varphi(20)=33$ …?". I found no later resolution; NOTE §5 also lists $n=20$ as the first unknown case.

**Consistency check.** The exact certificates of STATUS.md (`code/bb_certify_standalone.py`) and §9(D) give $r(2..9)=3,4,5,8,8,8,9,16$ independently of Theorem A, in agreement with the table.

**Corollary 8.1 ($r(n)\le 2n-2$).** For $n\ge3$, $r(n)\le2n-2$. Equality holds at $n=2^k+1$ ($k\ge1$), where $r(2^k+1)=2^{k+1}$. In particular, Bourgain–Brezis's bound $2n-1$ is attained only at $n=2$.

*Tags.* CITED for general $n$: K. Y. Lam, *Construction of some nonsingular bilinear maps*, Bol. Soc. Mat. Mex. (2) 13 (1968) 88–94, Thm 5.5, as used in F. Cassese, arXiv:2512.02784, Prop. 3.3 ("Let $d\ge2$. Then $g(d)\le2d-2$") (*secondary*: I did not see Lam's paper). PROVED below for $n\not\equiv1\pmod 8$.

*Proof.*
- **Reduction.** $r(n)=\max(n\#n,n+1)$, and $n+1\le 2n-2$ for $n\ge3$. So it suffices to have $n\#n\le 2n-2$.
- **Polynomial multiplication over $\mathbb A\in\{\mathbb C,\mathbb H,\mathbb O\}$** ($\dim_{\mathbb R}\mathbb A=a$). Let $\mathbb A_{<k}[z]$ be the polynomials of degree $<k$ with coefficients in $\mathbb A$, where $z$ is a central formal variable. Define $(\sum p_iz^i)(\sum q_jz^j):=\sum_h(\sum_{i+j=h}p_iq_j)z^h$.
  - This is a real bilinear map $\mathbb A_{<k}\times\mathbb A_{<k}\to\mathbb A_{<2k-1}$.
  - It is nonsingular: if $p_{i_0},q_{j_0}$ are the top nonzero coefficients, the coefficient of $z^{i_0+j_0}$ is $p_{i_0}q_{j_0}\ne0$, since $\mathbb A$ has no zero divisors. Associativity is not needed.
  - This gives $[ak,ak,a(2k-1)]$, i.e. $[N,N,2N-a]$ for $N=ak$.
- **Restriction to $n\le N$.** Restricting gives $n\#n\le 2N-a$:
  - $n$ even: $N=n$, $a=2$, so $n\#n\le 2n-2$;
  - $n\equiv3\ (4)$: $N=n+1$, $a=4$, so $n\#n\le 2n-2$;
  - $n\equiv5\ (8)$: $N=n+3$, $a=8$, so $n\#n\le 2n-2$.
- **Equality at $n=2^k+1$.** $n\circ n=2^{k+1}=2n-2$ gives the lower bound. The matching upper bound is explicit for $k\le3$ ($\mathbb H$, $\mathbb O$, and the normed $[9,16,16]$ restricted to $[9,9,16]$). For $k\ge4$, $2^k+1\equiv1\pmod 8$, so it uses the CITED bound of Lam. ∎

**Corollary 8.2 (asymptotics). PROVED from CITED inputs.** For all $n\ge3$:
$$2n-6\log_2n-4\ \le\ r(n)\ \le\ 2n-2,\qquad\text{so}\quad r(n)=2n-O(\log n).$$

*Inputs.*
- Davis 1984 (CITED, *secondary*, statement as in Davis's table: D. Davis, *A strong nonimmersion theorem for real projective spaces*, Ann. of Math. 120 (1984) 517–528): $P^{2(m+\alpha(m)-1)}$ does not immerse in $\mathbb R^{4m-2\alpha(m)}$.
- (Imm), as above.
- Cassese, Thm 3.5, states $\mathrm{Imm}(\mathbb RP^d)=2d-O(\log d)$, citing Astey–Davis 1980, Thm 1.4.

*Proof.*
- **Choice of $m$.** Let $N:=n-1\ge2$ and $h(m):=2(m+\alpha(m)-1)$. Let $m\ge1$ be maximal with $h(m)\le N$; it exists since $h(1)=2$ and $h(m)\ge2m$.
- **Size of $m$.** Then $2(m+\alpha(m+1))=h(m+1)\ge N+1$, so $4m\ge2N+2-4\alpha(m+1)$. Also $m+1\le N/2+1\le N$, so $\alpha(m),\alpha(m+1)\le\log_2N+1$.
- **Nonimmersion.** $P^{h(m)}\subseteq P^N$ is a submanifold, so an immersion of $P^N$ restricts to one of $P^{h(m)}$. With Davis:
$$\mathrm{Imm}(P^N)\ge4m-2\alpha(m)+1\ge2N+3-4\alpha(m+1)-2\alpha(m)\ge2N-6\log_2N-3.$$
- **Conclusion.** For $n\notin\{4,8\}$, $n\#n>n$, so $r(n)\ge n\#n\ge\mathrm{Imm}(P^{n-1})+1\ge2n-6\log_2(n-1)-4$. For $n\in\{4,8\}$ the claimed bound is negative. ∎

**Corollary 8.3 ($r(n)=n+1$ exactly for $n\in\{2,3,4,7,8\}$). PROVED from CITED inputs.**

*Inputs:*
- (Imm) with $t=n+1$;
- Milnor–Stasheff, *Characteristic classes*, Thm 4.5: $\tau(P^k)\oplus\varepsilon^1\cong(k+1)\gamma$;
- Adams, Ann. of Math. 75 (1962) 603–632, Thm 7.4: $\widetilde{KO}(P^k)$ is cyclic of order $2^{\phi(k)}$ generated by $x=[\gamma]-1$, where $\phi(k)=\#\{1\le j\le k: j\equiv0,1,2,4\ (8)\}$.

*Proof.*
- **Reduction.** $r(n)=n+1$ iff $n\#n\le n+1$. The cases $n\#n=n$ are $n\in\{2,4,8\}$ (Corollary 4.2). Suppose $n\#n=n+1$, so $n\notin\{1,2,4,8\}$, and put $k=n-1$.
- **A codimension-one immersion.** By (Imm), $P^k$ immerses in $\mathbb R^{k+1}$. Its normal line bundle $\nu$ satisfies $\tau\oplus\nu\cong\varepsilon^{k+1}$, so $w_1(\nu)=w_1(\tau)=(k+1)w_1(\gamma)$. Thus $\nu\cong\gamma$ for even $k$ and $\nu$ is trivial for odd $k$.
- **Divisibility.** In $\widetilde{KO}(P^k)$ we get $(k+1)x=0$ ($k$ odd) or $(k+2)x=0$ ($k$ even). So $2^{\phi(k)}$ divides $k+1$ or $k+2$ respectively.
- **Small $k$.**
  - $k=1,2,3$: $2\mid2$, $4\mid4$, $4\mid4$ (allowed);
  - $k=4,5$: $8\nmid6$ (excluded);
  - $k=6,7$: $8\mid8$ (allowed).
- **Large $k$.** For $8\le k\le15$, $\phi(k)\ge4$ and $2^{\phi(k)}>k+2$ ($\phi(8..15)=4,5,6,6,7,7,7,7$). For $k\ge16$, $2^{\phi(k)}\ge16^{\lfloor k/8\rfloor}>k+2$.
- **Conclusion.** So $k\in\{1,2,3,6,7\}$, i.e. $n\in\{2,3,4,7,8\}$, and of these only $n=3,7$ have $n\#n=n+1$. Conversely, $3\#3=4$ and $7\#7=8$. ∎

---

## 9. Computations (NUMERICAL, exact arithmetic)

Both scripts are in `targets/bb-singular/code/constructor/`. Outputs are saved next to them, and both end with `ALL VALID`.

**`cross_section_check.py`** (standard library only, exact `Fraction` arithmetic, about 6 s). Output: `cross_section_check.out`.
- (A) The identity $\sum_s\nu_s(\xi)M_s\xi=0$ on random integer data, for $(m,n)\in\{(2,2),(3,3),(4,4),(5,5),(3,5),(5,3),(4,2),(6,4)\}$. Result: True.
- (B) The bidiagonal tuple gives $\nu_s=\pm\xi_1^{s-1}\xi_2^{m+1-s}$, with full rank, for several $(m,n)$ up to $m=12$. Result: True.
- (C) Hyperplane restrictions of $\mathbb H$ ($n=3$) and $\mathbb O$ ($n=7$). The exact rank of the $\nu$ coefficient matrix is $3$ (resp. $7$), i.e. dependent. This is computed by evaluation on the unisolvent set $\{\alpha:|\alpha|=n\}$, which gives the exact coefficient rank. After a rational perturbation the rank is $4$ (resp. $8$).
- (D) Corollary 4.3 in exact arithmetic for $n=2,\dots,9$:
  - **Starting tuple.** A normed bilinear map, i.e. a coordinate restriction of $\mathbb C/\mathbb H/\mathbb O$ multiplication or the Spin(9) map $[9,16,16]$, padded by one zero matrix when $n\in\{2,4,8\}$.
  - **(N).** The composition identity $\sum_s(\eta^TA_s\xi)^2=|\xi|^2|\eta|^2$ is verified exactly, and $\varepsilon^2\sum_s\|B_s\|_F^2<1$. For unit $\xi,\eta$ these give $\big|(\eta^T(A_s+\varepsilon B_s)\xi)_s\big|_{\ell^2}\ge1-|\varepsilon|(\sum_s\|B_s\|_F^2)^{1/2}>0$, so (N) persists. This is an $\ell^2$ variant of Lemma 2.3.
  - **Independence.** Independence of $\nu$ for every subtuple $(1..n,k)$ is certified by a full-rank exact evaluation matrix.
  - **Results.** $(n,d,\varepsilon)$ = $(2,3,1/3)$, $(3,4,1/3)$, $(4,5,1/3)$, $(5,8,1/4)$, $(6,8,1/4)$, $(7,8,1/4)$, $(8,9,1/5)$, $(9,16,1/5)$: all OK.
  - This independently re-proves $r(n)\le\max(n\#n,n+1)$ for $n\le9$.

**`symbolic_checks.py`** (sympy 1.14, exact, about 2 s). Output: `symbolic_checks.out`.
- (1) $n\circ n$ for $n=1..33$ equals $2^{\lceil\log_2n\rceil}$; $4\circ6=8$; $3\circ4=4$.
- (2) For $n=2..7$: $\det(xI+yP-zC)=\prod_i(x-iz)+(-1)^{n-1}y^n$ ($P$ the cyclic shift, $C=\mathrm{diag}(1..n)$). The three partials have only the trivial common zero: a Gröbner basis contains pure powers of $x,y,z$, so the ideal is zero-dimensional, and a homogeneous ideal with finitely many zeros has only $0$. This illustrates Lemma A.5, which is proved by hand for all $n$.
- (3) Jacobi's formula, and $\mathrm{adj}(Y)=c\,vw^T$ with $c\ne0$ for a random rank-$(n-1)$ $Y$ ($n=5$).
- (4) Lemma 5.1 for $j=2$, $n=5$: degree $\le n-2$, and top coefficient $=\det P\det Q\det(W^TAK)$.

The numerics are not used in any proof. They check the identities and the bookkeeping of signs and indices.

---

## 10. Missing lemmas, risks, and audit priorities

**Missing lemmas.**
- **None for Theorems A, A′, B(i)–(iv), O1, O2(i, over $\mathbb R$), O2(ii), O3, O4′, O5, O6.** Every step is proved in this file from scratch, apart from linear algebra (Laplace expansion, the spectral theorem) and the Hopf–Stiefel/Bott–Milnor–Kervaire theorems. B(v) and B(vi) additionally use the cited values in Shapiro's Lemma 9 and Adams' vector-field theorem.
- **The Hopf–Stiefel and Bott–Milnor–Kervaire theorems** are used only to evaluate $n\#n$, not in the identity $r(n)=\max(n\#n,n+1)$.
- **Values of $n\#n$ for $n\ge 11$** rest on the CITED topology (Adem's table, nonimmersion theorems).

**Residual risks** (things a referee may question):
1. The CITED values of $n\#n$ in §8: each row depends on one nonimmersion theorem and one construction. The nonimmersion entries were read from Davis's table (secondary). I could not consult Baum–Browder, Gitler, James, Adem–Gitler, Randall and Astey–Davis directly.
2. Lam 1968 Thm 5.5 ($n\#n\le2n-2$ for all $n$) was seen only through Cassese's citation. For $n\not\equiv1\ (8)$ it is proved here independently.
3. Shapiro's Lemma 9 is from lecture notes (secondary). It is only needed for $l^*(n,m)$ with $\min(n,m)\le9$ and for $9\#9$, $10\#10$ (both also in Adem's table).
4. Corollary 8.3 depends on the exact form of Adams' theorem and of Adem's §6 equivalence (direction: bilinear with $t>n$ implies immersion in $\mathbb R^{t-1}$). It is a side remark; Theorem A does not depend on it.

**The five steps an auditor should check first.**
1. **Lemma 3.1(a)–(b).** The determinant identity $\sum_s\nu_s(\xi)M_s\xi=0$: Laplace expansion along a duplicated column, with the sign $(-1)^{s+m+1}$. Then the passage "independent forms ⇒ the values $\nu(\xi)$ span $\mathbb R^{m+1}$ ⇒ the $N(\xi)$ span $\mathrm{span}(M_s)$". This needs no (N).
2. **Lemma 3.2 and the definition of $q$.** In the bidiagonal tuple, $G(\xi)_{\hat s}$ is block-triangular with determinant $\xi_1^{s-1}\xi_2^{m+1-s}$. So $q(\mathbf E)=\pm1$ and $q\not\equiv0$. This needs $n\ge2$.
3. **Theorem 4.1, genericity.** $\mathcal O_d$ is open (Lemma 2.3) and nonempty ($d\ge n\#m$, padding). $Z(p_d)$ has empty interior (Lemma 1.2). (S) for each $\mathrm{span}(M_1..M_m,M_k)$ implies (S) for the sum (Proposition 3.3).
4. **§2 reformulation and lower bounds.** System ↔ subspace (Lemma 2.1); (N) ⟺ nonsingular bilinear (Lemma 2.2); $\dim=n$ ⇒ no singular element (Lemma 2.4).
5. **§6 dictionary and §8 citations.** Lemma 6.1(c), including the case where $c\mapsto M_c$ is not injective. The computation $4\circ6=8$. The row-by-row match between Adem's unstarred entries and the cited nonimmersions.

---

## Appendix A. Second proof of the upper bound: Bertini/transversality route, items (i)–(iv)

This appendix proves $r(n)\le d:=\max(n\#n,n+1)$ along the lines of STATUS.md §5.2 and NOTE §4, with every step complete, as requested. Irreducibility is proved elementarily (A.5). The Bertini theorem is stated with its reference for comparison (A.5′).

**A.1 Rank strata and the Schur complement. PROVED.** For $0\le k\le n$ let $\Sigma^{(k)}:=\{X\in\mathbb R^{n\times n}:\mathrm{rank}\,X=n-k\}$.

**Lemma A.1.** $\Sigma^{(k)}$ is a smooth embedded submanifold of codimension $k^2$. More precisely, near $X_0\in\Sigma^{(k)}$:
- choose permutation matrices $\Pi_1,\Pi_2$ such that the top-left $(n-k)\times(n-k)$ block of $\Pi_1X_0\Pi_2$ is invertible;
- on a neighborhood $U$ of $X_0$ where this block $\mathsf A(X)$ stays invertible, write $\Pi_1X\Pi_2=\begin{pmatrix}\mathsf A&\mathsf B\\\mathsf C&\mathsf D\end{pmatrix}$ and put $\varphi(X):=\mathsf D-\mathsf C\mathsf A^{-1}\mathsf B\in\mathbb R^{k\times k}$.

Then:
- $\mathrm{rank}\,X=(n-k)+\mathrm{rank}\,\varphi(X)$ on $U$;
- $\varphi$ is a submersion;
- $\Sigma^{(k)}\cap U=\varphi^{-1}(0)$ and $T_X\Sigma^{(k)}=\ker d\varphi_X$.

*Proof.*
- **Rank formula.**
$$\begin{pmatrix}I&0\\-\mathsf C\mathsf A^{-1}&I\end{pmatrix}\begin{pmatrix}\mathsf A&\mathsf B\\\mathsf C&\mathsf D\end{pmatrix}\begin{pmatrix}I&-\mathsf A^{-1}\mathsf B\\0&I\end{pmatrix}=\begin{pmatrix}\mathsf A&0\\0&\varphi\end{pmatrix}.$$
- **Submersion.** $\partial\varphi/\partial\mathsf D=\mathrm{id}$, since $\mathsf D$ enters $\varphi$ only through the term $\mathsf D$ itself.
- **Submanifold.** This follows from the regular value theorem. ∎

**A.2 Parametric transversality. CITED + PROVED application.**

*Statement* (V. Guillemin, A. Pollack, *Differential Topology*, Prentice-Hall 1974, Ch. 2 §3, p. 68): "**The Transversality Theorem.** Suppose that $F:X\times S\to Y$ is a smooth map of manifolds, where only $X$ has boundary, and let $Z$ be any boundaryless submanifold of $Y$. If both $F$ and $\partial F$ are transversal to $Z$, then for almost every $s\in S$, both $f_s$ and $\partial f_s$ are transversal to $Z$."

*Application.* Take:
- $X=\mathbb R^d\setminus\{0\}$, which has no boundary, so the $\partial F$ condition is vacuous;
- $S=(\mathbb R^{n\times n})^d$ and $Y=\mathbb R^{n\times n}$;
- $F(t,\mathbf A)=\sum_it_iA_i$.

$F$ is a submersion: at $(t,\mathbf A)$ with $t_{i_0}\ne0$, $dF(0,\dot{\mathbf A})=\sum_it_i\dot A_i$, which is onto (take $\dot A_{i_0}=E/t_{i_0}$). Hence $F$ is transversal to every $\Sigma^{(k)}$.

So for a.e. $\mathbf A$ (finitely many $k$), every $f_{\mathbf A}=F(\cdot,\mathbf A)$ is transversal to every $\Sigma^{(k)}$. Since $\mathrm{im}\,d(f_{\mathbf A})_t=V:=\mathrm{span}\,\mathbf A$, this means:
$$V+T_X\Sigma^{(k)}=\mathbb R^{n\times n}\quad\text{for every }X=\textstyle\sum t_iA_i\in\Sigma^{(k)},\ t\neq 0.\tag{T}$$

For $k=n$, i.e. $X=0$, (T) is impossible when $d<n^2$. So (T) also forces $\mathbf A$ to be linearly independent. Hence (T) holds at every $X\in V\setminus\{0\}$, for a.e. $\mathbf A$.

**A.3 A real rank-$(n-1)$ element. PROVED.** Let $\mathbf A$ satisfy (T) with $d>n$. Then $V$ contains an element of rank $n-1$.

*Proof.*
- **A singular element.** $\Phi_{\epsilon_1}:V\to\mathbb R^n$ has a kernel since $d>n$, which gives $X\in V\setminus0$ with $X\epsilon_1=0$. Let $k:=n-\mathrm{rank}\,X\ge1$. If $k=1$ we are done.
- **$\varphi|_V$ is a submersion at $X$.** Otherwise take $\varphi$ from Lemma A.1 near $X$. By (T), $V+\ker d\varphi_X=\mathbb R^{n\times n}$, so $d\varphi_X(V)=d\varphi_X(\mathbb R^{n\times n})=\mathbb R^{k\times k}$. Thus $\varphi|_{V\cap U}$ is a submersion at $X$, hence open near $X$ (local submersion theorem).
- **Conclusion.** Its image contains $\mathrm{diag}(\delta,\dots,\delta,0)$ for small $\delta$. So some $Y\in V\cap U$ has $\mathrm{rank}\,\varphi(Y)=k-1$, i.e. $\mathrm{rank}\,Y=n-1$. ∎

**A.4 Regular points. PROVED; NUMERICAL check (§9(3)).**
- **Jacobi's formula.** $\frac{d}{d\varepsilon}\det(Y+\varepsilon B)|_{\varepsilon=0}=\sum_{i,j}B_{ij}\,\mathrm{cof}_{ij}(Y)=\mathrm{tr}(\mathrm{adj}(Y)B)$. This comes from multilinearity in the rows: differentiating replaces one row of $Y$ by the corresponding row of $B$.
- **Adjugate at rank $n-1$.** Let $\mathrm{rank}\,Y=n-1$, $Yv=0$, $w^TY=0$ ($v,w\ne0$).
  - $Y\mathrm{adj}(Y)=\mathrm{adj}(Y)Y=\det(Y)I=0$. So the columns of $\mathrm{adj}(Y)$ lie in $\mathbb Rv$ and its rows in $\mathbb Rw^T$, i.e. $\mathrm{adj}(Y)=c\,vw^T$.
  - $\mathrm{adj}(Y)\ne0$ because some $(n-1)$-minor is nonzero, so $c\ne0$.
- **Hence** $d(\det)_Y(B)=c\,w^TBv$. If $V$ satisfies (N), some $B\in V$ has $w^TBv\ne0$, so $d(\det|_V)_Y\ne0$.

**A.5 Irreducibility and squarefreeness of $\det|_V$, item (i). PROVED (elementary; no Bertini).**

**Lemma A.5.** Let $n\ge2$. There is a polynomial $\Delta$ with integer coefficients in the entries of $(A_1,A_2,A_3)\in(\mathbb R^{n\times n})^3$ such that:
- $\Delta(I,P,-C)\ne0$, where $P$ is the cyclic shift ($P_{i,i+1}=1$, $P_{n,1}=1$) and $C=\mathrm{diag}(c_1,\dots,c_n)$ with distinct $c_i$;
- for every $d\ge3$ and every $\mathbf A=(A_1,\dots,A_d)$ with $\Delta(A_1,A_2,A_3)\ne0$, the polynomial $f_{\mathbf A}(t):=\det(\sum_it_iA_i)$ is irreducible in $\mathbb C[t_1,\dots,t_d]$, of degree $n$; in particular it is squarefree;
- if moreover $\mathbf A$ is linearly independent, $\det|_V$ is irreducible and squarefree for $V=\mathrm{span}\,\mathbf A$.

*Proof.*
- **(1) An explicit smooth curve.**
  - Determinant: in $xI+yP-zC$, the only permutations supported on {diagonal, superdiagonal, corner $(n,1)$} are the identity and the $n$-cycle. If $\sigma(i)=i+1$ then $\sigma(i+1)=i+2$, and so on around. Hence
$$f_0(x,y,z):=\det(xI+yP-zC)=b(x,z)+(-1)^{n-1}y^n,\qquad b:=\prod_{i=1}^n(x-c_iz).$$
  - Smoothness: suppose $\nabla f_0(p)=0$ with $p=(x_0,y_0,z_0)\in\mathbb C^3$.
    - $\partial_yf_0=\pm ny^{n-1}$ gives $y_0=0$. Then $\partial_xb=\partial_zb=0$ at $(x_0,z_0)$.
    - By Euler, $b(x_0,z_0)=0$, so $x_0=c_iz_0$ for some $i$.
    - If $z_0\neq0$: $\nabla b=b_i\nabla(x-c_iz)$ at that point, with $b_i(x_0,z_0)=z_0^{n-1}\prod_{j\ne i}(c_i-c_j)\ne0$. This contradicts $\nabla b=0$. Hence $z_0=0$, and then $x_0=0$.
  - So the three partials of $f_0$ have only the trivial common zero. (For $n\le7$ this is also confirmed by §9(2).)
- **(2) The resultant.** Let $\mathrm{Res}$ be the multivariate resultant of three ternary forms of degree $n-1$ (CITED: D. Cox, J. Little, D. O'Shea, *Using Algebraic Geometry*, 2nd ed., GTM 185, Springer 2005, Ch. 3, Thm 2.3). It is an integer polynomial in the coefficients such that, over $\mathbb C$, $\mathrm{Res}(F_1,F_2,F_3)=0$ iff the $F_i$ have a common nontrivial zero.
  - Put $\Delta(A_1,A_2,A_3):=\mathrm{Res}(\partial_1g,\partial_2g,\partial_3g)$ with $g(t_1,t_2,t_3):=\det(t_1A_1+t_2A_2+t_3A_3)$. The coefficients of $g$ are integer polynomials in the entries.
  - By (1), $\Delta(I,P,-C)\ne0$.
- **(3) Nonvanishing $\Delta$ implies irreducibility.** If $\Delta\ne0$, then $g\not\equiv0$ (otherwise all partials vanish), so $\deg g=n$, and $g$ has no singular point in $\mathbb P^2_{\mathbb C}$ (by Euler, $ng=\sum t_i\partial_ig$).
  - Suppose $g=g_1g_2$ with $g_1,g_2$ nonconstant. They are homogeneous: factors of a homogeneous polynomial are homogeneous, by comparing top and bottom degree components.
  - Two projective plane curves meet (CITED: R. Hartshorne, *Algebraic Geometry*, GTM 52, Thm I.7.2, the projective dimension theorem, applied to irreducible components of $\{g_1=0\}$ and $\{g_2=0\}$; or W. Fulton, *Algebraic Curves*, Ch. 5 §3, Bézout). At a common zero $p$, $\nabla g(p)=g_1(p)\nabla g_2(p)+g_2(p)\nabla g_1(p)=0$, a singular point. Contradiction.
  - So $g$ is irreducible over $\mathbb C$. Squarefree is immediate, since $g=h^2k$ would be a factorization.
- **(4) Passing from $g$ to $f_{\mathbf A}$.** If $f_{\mathbf A}=h_1h_2$ with nonconstant homogeneous factors, then setting $t_4=\dots=t_d=0$ gives $g=h_1(t_1,t_2,t_3,0..)\,h_2(t_1,t_2,t_3,0..)$. Both restrictions are homogeneous of positive degree and nonzero, since their product is $g\ne0$. This contradicts (3). ∎

**A.5′ The Bertini route, for comparison (CITED; not used).**
- **(a) Irreducibility of $\det$ (PROVED).** $\det$ is irreducible in $\mathbb C[x_{ij}]$ for $n\ge1$.
  - Suppose $\det=gh$ with $g,h$ nonconstant. Since $\det$ has degree $1$ in each $x_{ij}$, each variable occurs in exactly one of $g,h$.
  - If $x_{11}$ occurs in $g$ and $x_{1j}$ in $h$, write $g=g_1x_{11}+g_0$ and $h=h_1x_{1j}+h_0$. Then $\det$ would contain $g_1h_1x_{11}x_{1j}\ne0$, a product of two entries of row $1$, which is impossible.
  - So row $1$, and likewise every column meeting it, hence all variables, occur in $g$. Then $h$ is constant.
- **(b) Jouanolou's theorem.** J.-P. Jouanolou, *Théorèmes de Bertini et applications*, Progress in Math. 42, Birkhäuser 1983, **Théorème 6.3(4)**, as quoted by Poonen–Slavov and others; I could not access the book itself. Let $k$ be an infinite field, $X$ a geometrically irreducible $k$-scheme of finite type, and $f:X\to\mathbb P^N_k$ a morphism with $\dim\overline{f(X)}\ge2$. Then for $H$ in a dense open subset of the dual projective space, $f^{-1}(H)$ is geometrically irreducible.
- **(c) Iterating.** Apply (b) to $D=\{\det=0\}\subset\mathbb P^{n^2-1}$, which is geometrically irreducible by (a), of dimension $n^2-2$. Cutting $n^2-d$ times keeps the dimension $\ge2$ before each cut iff $d\ge3$. So $\mathbb P(V)\cap D$ is irreducible for general $V$.
- **(d) What this route lacks.** It gives irreducibility of the **zero set**, i.e. $\det|_V=g^e$ with $g$ irreducible. Reducedness ($e=1$) needs Bertini's smoothness theorem in characteristic $0$ applied to $D_{\rm reg}=\{\mathrm{rank}=n-1\}$, plus $\mathrm{codim}_D\{\mathrm{rank}\le n-2\}=3$. A standard reference is Hartshorne III.10.9 (Bertini in characteristic $0$: general members of a base-point-free linear system on a nonsingular variety are nonsingular). I did not re-check whether that statement requires the variety to be projective, which matters because $D_{\rm reg}$ is only quasi-projective; this route is not used. Jouanolou's 6.3 also contains a reducedness item, whose number I could not verify.
- **(e) Passing to real subspaces.** Lemma 1.3 is the step from "outside a proper Zariski-closed subset of the complex Grassmannian, defined over $\mathbb Q$" to "a dense open set of real subspaces". The bad set pulls back to tuples inside $Z(P)\cup\{\text{dependent tuples}\}$, where $P$ is a nonzero polynomial and the dependent tuples lie in the zero set of a maximal minor.

Lemma A.5 delivers (a)–(e) at once for real tuples, with an explicit integer polynomial $\Delta$.

**A.6 Real versus complex genericity, item (ii). PROVED.** This is Lemma 1.3. Here the bad sets are the real zero sets of the nonzero integer polynomials $\Delta$ (Lemma A.5) and of a maximal minor (dependence). They are closed, nowhere dense and null (Lemma 1.2).

**A.7 The hyperplane / linear-factor argument, item (iv). PROVED.**

**Proposition A.7.** Let $V$ satisfy (N), contain $Y$ with $\mathrm{rank}\,Y=n-1$, and suppose $g:=\det|_V$ has no linear factor over $\mathbb R$. Then $V$ is generated.

*Proof.*
- **Local graph.** By A.4, $dg_Y\ne0$. Choose $u\in V$ with $dg_Y(u)=1$ and let $K:=\ker dg_Y$, so $V=K\oplus\mathbb Ru$. By the implicit function theorem there are an open $\mathcal W\ni0$ in $K$, an interval $J\ni0$, and a smooth $\tau:\mathcal W\to J$ with $\tau(0)=0$, such that for $(k,s)\in\mathcal W\times J$: $g(Y+k+su)=0\iff s=\tau(k)$.
- **Suppose $\Sigma_V\subseteq H=\ker\ell$**, a hyperplane. Then $Y\in H$, and $\ell(k)+\tau(k)\ell(u)=0$ on $\mathcal W$.
  - If $\ell(u)=0$, then $\ell$ vanishes on an open subset of $K$, hence on $K$ and on $V$. Impossible.
  - So $\tau(k)=-\ell(k)/\ell(u)$ is linear. The map $k\mapsto k-\frac{\ell(k)}{\ell(u)}u$ is a linear isomorphism $K\to H$: it is injective since $K\cap\mathbb Ru=0$, and the dimensions agree.
- **Contradiction.** Hence $g$ vanishes on a nonempty open subset of $H$, so $g|_H\equiv0$ (Lemma 1.1). Then $\ell\mid g$ (as in O3). Contradiction. ∎

**A.8 Conclusion of the second proof. PROVED.** Let $d=\max(n\#n,n+1)\ge3$, so $d>n$.
- The set $\mathcal O_d$ is open and nonempty (Theorem 4.1).
- Removing the null set where (T) fails (A.2) and the null closed set $Z(\Delta)$ leaves a set of positive measure, in particular a nonempty one.
- For $\mathbf A$ in it:
  - $V$ satisfies (N);
  - $V$ contains a rank-$(n-1)$ element (A.3);
  - $\det|_V$ is irreducible over $\mathbb C$ of degree $n\ge2$ (A.5). So it has no real linear factor: a real linear factor would be a complex one, and $n\ge2$.
- By Proposition A.7, $V$ is generated, and $r(n)\le d$. ∎

**A.9 Parity variant. PROVED.**
- For **odd $n$**, A.5 + O3 suffice: no transversality and no rank-$(n-1)$ point are needed.
- For **even $n$**, A.3 + Proposition 5.5 suffice: no irreducibility is needed.

Both are superseded by the elementary §3–§4.

---

## Appendix B. References (as used; verbatim quotes above were checked against these texts)

**The problem and its reformulation.**
- J. Bourgain, H. Brezis, *New estimates for elliptic equations and Hodge type systems*, J. Eur. Math. Soc. 9 (2007) 277–315: Theorem 25, Remarks 15–16, Open Problems 3–4 (pp. 306–308).
- J. Van Schaftingen, *Limiting Sobolev inequalities for vector fields and canceling linear differential operators*, J. Eur. Math. Soc. 15 (2013) 877–921: Def. 1.1, 1.2; Thm 1.3; §6.2 with footnote 3; Prop. 6.2, 6.7, 6.9; (6.1); §6.3.5.

**Spaces of non-singular matrices.**
- C. de Seguins Pazzis, *Large affine spaces of non-singular matrices*, Trans. Amer. Math. Soc. 365 (2013) 2569–2596 (arXiv:1102.2493v5): Def. 1, Thm 1, Notation 3, Def. 5, Thm 7, Cor. 8.
- R. Quinlan, LAA 434 (2011) 1580–1587 (cited via dSP).
- C. de Seguins Pazzis, *On the matrices of given rank in a large subspace*, LAA 435 (2011) 147–151 (cited via dSP).

**Nonsingular bilinear maps.**
- J. Adem, *On nonsingular bilinear maps II*, Bol. Soc. Mat. Mexicana (2) 16 (1971) 64–70: §1, §5, §6, table.
- K. Y. Lam, *Construction of nonsingular bilinear maps*, Topology 6 (1967) 423–426 (via Adem).
- K. Y. Lam, *Construction of some nonsingular bilinear maps*, Bol. Soc. Mat. Mex. (2) 13 (1968) 88–94, Thm 5.5 (via Cassese).
- F. Cassese, arXiv:2512.02784: Prop. 3.3, Remark 7, Thm 3.5 (secondary source for Lam 1968 and Astey–Davis).
- H. Hopf, Comment. Math. Helv. 13 (1940/41) 219–239; E. Stiefel, Comment. Math. Helv. 13 (1941) 201–218. The statement used is Shapiro's Theorem 6.
- D. B. Shapiro, *Products of sums of squares*, lecture notes (1999), Lecture 1: Thm 6, Def. 8, Lemma 9 (secondary).
- R. Bott, J. Milnor, Bull. AMS 64 (1958) 87–89; M. Kervaire, Proc. Nat. Acad. Sci. USA 44 (1958) 280–283.

**Immersions of projective spaces and K-theory.**
- D. Davis, *Table of immersions and embeddings of real projective spaces* (online table, Lehigh): the nonimmersion entries [BB], [G], [J], [AG], [R85], [AD] and the statement of D84.
- D. Davis, Ann. of Math. 120 (1984) 517–528.
- J. F. Adams, *Vector fields on spheres*, Ann. of Math. 75 (1962) 603–632, Thm 7.4 (as recalled; used only in Corollary 8.3 and Theorem B(vi)).
- J. Milnor, J. Stasheff, *Characteristic Classes*, Ann. of Math. Studies 76, Thm 4.5.

**General tools.**
- V. Guillemin, A. Pollack, *Differential Topology*, Prentice-Hall 1974, Ch. 2 §3, p. 68 (Transversality Theorem).
- D. Cox, J. Little, D. O'Shea, *Using Algebraic Geometry*, 2nd ed., GTM 185, Springer 2005, Ch. 3, Thm 2.3 (multivariate resultant).
- R. Hartshorne, *Algebraic Geometry*, GTM 52: Thm I.7.2 (projective dimension theorem; two plane curves meet); III.10.9 (Bertini, characteristic 0), the latter only for the comparison in A.5′.
- J.-P. Jouanolou, *Théorèmes de Bertini et applications*, Progress in Math. 42 (1983), Thm 6.3(4) (statement as quoted in the literature; comparison only).
