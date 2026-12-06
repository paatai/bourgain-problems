# BDFKK "Theorem C": the optimal exponent $c_0$ — blind reconstruction (BLIND1)

Project BOURGAIN72 (owner: Paata Ivanisvili), target `bdfkk-c0`.

**Protocol.** The section *Independent reconstruction* below was written and saved before any file
under `targets/` or `catalog/` was opened (other than writing this file). Sources consulted for it:
the BDFKK text arXiv:1008.4535v3 (statement of Proposition 3 and its context), and the two incidence
preprints Lewko arXiv:2609.27023v3 (dated 7 Oct 2026) and Miao–Xie arXiv:2609.35190v2 (dated
30 Sep 2026), used only for the exact statement of the incidence bound. No web search on the
claims themselves was made.

---

## Independent reconstruction

### 0. Statement and notation

For finite $X,Y\subset\mathbb F_p$ let
$E(X,Y)=\#\{(x_1,x_2,y_1,y_2)\in X^2\times Y^2:\ x_1+y_1=x_2+y_2\}$.

**BDFKK, Proposition 3 (= Bourgain's Theorem C).** *For $A\subset\mathbb F_p$, $B\subset\mathbb F_p^{*}$ with $|A|\ge|B|$,*

$$
S(A,B):=\sum_{b\in B}E(A,bA)\ \ll\ \min\Big(\frac{p}{|A|},|B|\Big)^{-c_0}|A|^3|B| .
\qquad (\mathrm{TC}_{c_0})
$$

(BDFKK quote $c_0=1/10430$ from Bourgain–Glibichuk and ask for the best $c_0$.)

Throughout, $n=|A|$, $m=|B|$. Trivial facts, for $b\ne0$: $n^2\le E(A,bA)\le n^3$, and by
Cauchy–Schwarz $E(A,bA)=\sum_s r_{A+bA}(s)^2\ge n^4/|A+bA|\ge n^4/p$. Hence

$$
m\max\big(n^2,\ n^4/p\big)\ \le\ S(A,B)\ \le\ n^3m. \qquad (0.1)
$$

**Lemma 0 (energy = squared line richness).** For $b\in\mathbb F_p^*$, $c\in\mathbb F_p$ let
$\ell_{b,c}=\{(x,y)\in\mathbb F_p^2: y=bx+c\}$ and $i_b(c)=|\ell_{b,c}\cap(A\times A)|$. Then

$$
E(A,bA)=\sum_{c\in\mathbb F_p} i_b(c)^2,\qquad \sum_{c} i_b(c)=n^2,\qquad i_b(c)\le n .
$$

*Proof.* As $b\neq0$, $a\mapsto ba$ is a bijection $A\to bA$, so
$E(A,bA)=\#\{(x_1,x_2,a_1,a_2)\in A^4: x_1+ba_1=x_2+ba_2\}$. The equation is equivalent to
$x_1-ba_2=x_2-ba_1$. Sorting solutions by the common value $c$, the solutions with value $c$ are in
bijection with ordered pairs of points $\big((a_2,x_1),(a_1,x_2)\big)\in\big(\ell_{b,c}\cap A\times A\big)^2$.
Hence $E(A,bA)=\sum_c i_b(c)^2$. The lines $\ell_{b,c}$ ($c\in\mathbb F_p$) partition $\mathbb F_p^2$,
so $\sum_c i_b(c)=|A\times A|=n^2$; a non-vertical line contains at most one point of $A\times A$ per
abscissa, so $i_b(c)\le n$. $\square$

(If $0\in B$ were allowed: $E(A,0\cdot A)=E(A,\{0\})=n$; see Remark 3.1.)

---

### 1. Claim (U): no exponent $c_0>1/2$ is possible (unconditional)

**Theorem 1.** Let $M\ge2$ and $N\ge M^2$ be integers and let $p>NM^2$ be a prime. Put

$$
A=\{1,2,\dots,N\}\subset\mathbb F_p,\qquad
B=\{\,u v^{-1}\bmod p:\ 1\le u,v\le M\,\}\subset\mathbb F_p^{*}.
$$

Then:

1. $|B|=\Phi(M):=\#\{(u,v)\in[1,M]^2:\gcd(u,v)=1\}$ and $\tfrac12M^2<|B|\le M^2\le N=|A|$;
2. $p/|A|>|B|$, hence $\min(p/|A|,|B|)=|B|$;
3. for $b=u/v$ with $\gcd(u,v)=1$, $h:=\max(u,v)$:
   $$E(A,bA)=\sum_{t\in\mathbb Z}(N-u|t|)_+(N-v|t|)_+\ \ge\ \Big(\frac23-\frac1M\Big)\frac{N^3}{h};$$
4. $$S(A,B)\ \ge\ \frac{2/3-1/M}{\sqrt2}\,|A|^3|B|^{1/2}\ \ge\ \frac{1}{6\sqrt2}\,|A|^3|B|^{1/2}.$$

*Proof.* Note $N<p$, so $A$ consists of $N$ distinct residues, and $u,v\not\equiv0$, so $B\subset\mathbb F_p^*$.

(1) Every $b\in B$ has a representation $b=u/v$ with $(u,v)\in[1,M]^2$ coprime (cancel
$\gcd(u,v)$; the reduced pair stays in $[1,M]^2$). If $u/v\equiv u'/v'\pmod p$ for two coprime pairs
in $[1,M]^2$, then $uv'\equiv u'v\pmod p$ with $1\le uv',u'v\le M^2<p$, so $uv'=u'v$ in $\mathbb Z$ and
coprimality gives $(u,v)=(u',v')$. Hence $|B|=\Phi(M)\le M^2\le N$. A non-coprime pair has a common
prime divisor $q\le M$, and at most $\lfloor M/q\rfloor^2\le M^2/q^2$ pairs are divisible by $q$; thus
$$\Phi(M)\ge M^2\Big(1-\sum_{q\ \mathrm{prime}}q^{-2}\Big)>M^2\Big(1-\tfrac14-\sum_{j\ge1}(2j+1)^{-2}\Big)
=M^2\Big(\tfrac74-\tfrac{\pi^2}{8}\Big)>0.516\,M^2>\tfrac12M^2 .$$

(2) $p>NM^2\ge N|B|$.

(3) $E(A,bA)=\#\{(a_1,a_2,a_3,a_4)\in A^4: a_1-a_3\equiv b(a_4-a_2)\}
=\#\{v(a_1-a_3)\equiv u(a_4-a_2)\pmod p\}$. Both sides are integers of absolute value
$\le M(N-1)$, so their difference has absolute value $<2MN\le M^2N<p$ (as $M\ge2$); the congruence
is therefore an equality in $\mathbb Z$. Since $\gcd(u,v)=1$, $v(a_1-a_3)=u(a_4-a_2)$ holds iff
$a_1-a_3=ut$, $a_4-a_2=vt$ for some $t\in\mathbb Z$. As $\#\{(a,a')\in[1,N]^2:a-a'=d\}=(N-|d|)_+$,
the exact formula follows. Each factor is $\ge(N-h|t|)_+$, so with the nonincreasing function
$f(s)=(N-hs)_+^2$ on $[0,\infty)$,
$$E(A,bA)\ge\sum_{t\in\mathbb Z}f(|t|)=f(0)+2\sum_{t\ge1}f(t)\ge f(0)+2\!\int_1^\infty\! f
\ge 2\!\int_0^\infty\! f-f(0)=\frac{2N^3}{3h}-N^2 .$$
Since $h\le M\le N/M$, we have $N^2=N^3/N\le N^3/(hM)$, giving $E(A,bA)\ge(\frac23-\frac1M)N^3/h$.

(4) Summing (3) over $b\in B$ with $h\le M$: $S(A,B)\ge(\frac23-\frac1M)N^3|B|/M$. By (1),
$M<\sqrt{2|B|}$, so $|B|/M>|B|^{1/2}/\sqrt2$. For $M\ge2$, $\frac23-\frac1M\ge\frac16$. $\square$

**Corollary 1 (claim U).** $(\mathrm{TC}_{c_0})$ is false for every $c_0>1/2$.

*Proof.* Suppose $S(A,B)\le C\min(p/|A|,|B|)^{-c_0}|A|^3|B|$ for all admissible $p,A,B$. Take
$N=M^2$ and $p$ the least prime $>M^4$ in Theorem 1. Then $|A|\ge|B|$, $\min(p/|A|,|B|)=|B|$, and
$\frac{1}{6\sqrt2}|A|^3|B|^{1/2}\le C|B|^{1-c_0}|A|^3$, i.e. $|B|^{c_0-1/2}\le6\sqrt2\,C$, which fails
as $M\to\infty$ since $|B|>M^2/2$. $\square$

Remarks on Theorem 1.
* The family is non-degenerate: with $N=M^2$, $|B|\approx(6/\pi^2)|A|$ and (Bertrand) one may take
  $p\le 2M^4<8|B|^2$. Hence even a bound with an extra factor $C_\varepsilon p^{\varepsilon}$
  (resp. $(\log p)^{C}$) cannot hold with $c_0>\frac12+2\varepsilon$ (resp. any $c_0>\frac12$).
* Taking $N\ge M^2$ arbitrary gives counterexamples with $|A|/|B|$ arbitrarily large.
* Heuristically (from the exact formula in (3), $E\approx\frac{N^3}{h}(1-\frac{\min(u,v)}{3h})$, and
  $\sum_{h\le M}\varphi(h)/h\sim\frac{6}{\pi^2}M$) one has
  $S/(|A|^3|B|^{1/2})\to\frac{10}{\pi\sqrt6}\approx1.30$ when $N=M^2\to\infty$; numerically the ratio is
  $1.248$ at $M=24$ (Section 4).
* This is the classical Szemerédi–Trotter extremal configuration (the grid $[N]^2$ with lines of
  slopes of height $\le M$), read through Lemma 0.

---

### 2. Claim (C): $c_0=1/2$ under the sharp prime-field Szemerédi–Trotter bound

**Hypothesis $(\mathrm{ST}_p)$ — exact version used.** *For every finite $P\subset\mathbb F_p^2$ and every
finite set $L$ of distinct lines in $\mathbb F_p^2$,*
$$
I(P,L)\ \le\ 3\,(|P||L|)^{2/3}+|P|+|L|+\frac{|P||L|}{p}.
$$

Source: Lewko, arXiv:2609.27023v3, Theorem 1, inequality (4): "If $k=\mathbb F_p$ with $p$ prime, then
for every $m,n$, $I(P,L)\le3(mn)^{2/3}+m+n+mn/p$" ($m=|P|$, $n=|L|$, $L$ a finite set of distinct affine
lines). (Inequality (2) there gives the same with $2mn/p$ in any field of characteristic $p$; only
constants below would change.) Miao–Xie, arXiv:2609.35190v2, Theorem 1.1, state the same bound
$I(A,\mathcal L)\lesssim |A||\mathcal L|/p+|A|^{2/3}|\mathcal L|^{2/3}+|A|+|\mathcal L|$ with an
unspecified absolute constant, equivalently (their Theorem 1.2) $|\mathcal L_r(A)|\lesssim|A|^2/r^3+|A|/r$
for $r\ge\max\{2,16|A|/p\}$. As requested, $(\mathrm{ST}_p)$ is treated as a hypothesis; nothing else from
these preprints is used.

**Lemma 1 (rich lines).** Assume $(\mathrm{ST}_p)$. Let $P\subset\mathbb F_p^2$, $|P|=N$, let $k\ge2+2N/p$,
and let $L$ be a finite set of distinct lines each containing at least $k$ points of $P$. Then
$$|L|\ \le\ \frac{8N}{k}+\frac{512N^2}{k^3}.$$

*Proof.* Let $x=|L|$. Then $kx\le I(P,L)\le3(Nx)^{2/3}+N+x(1+N/p)$, and $1+N/p\le k/2$, so
$\frac{k}{2}x\le3(Nx)^{2/3}+N$. If $x>8N/k$, then $N<kx/8$, hence $\frac{3}{8}kx<3(Nx)^{2/3}$, i.e.
$x^{1/3}<8N^{2/3}/k$, i.e. $x<512N^2/k^3$. $\square$

**Theorem 2.** Assume $(\mathrm{ST}_p)$. Let $A\subset\mathbb F_p$, $B\subset\mathbb F_p^*$ with $|A|\ge|B|\ge1$.
Then
$$
\sum_{b\in B}E(A,bA)\ \le\ 83\,|A|^3|B|^{1/2}+2\,\frac{|A|^4|B|}{p}
\ \le\ \frac{85}{\min\big(p/|A|,\ |B|^{1/2}\big)}\,|A|^3|B|
\ \le\ 85\,\min\Big(\frac{p}{|A|},|B|\Big)^{-1/2}|A|^3|B| .
$$

*Proof.* Let $P=A\times A$ ($|P|=n^2$), $\mathcal L=\{\ell_{b,c}: b\in B,\ c\in\mathbb F_p\}$ (a set of $mp$
distinct lines), $i(\ell)=|\ell\cap P|$. By Lemma 0,
$$S:=S(A,B)=\sum_{\ell\in\mathcal L}i(\ell)^2,\qquad \sum_{\ell\in\mathcal L}i(\ell)=mn^2,\qquad i(\ell)\le n.$$
For $k\ge1$ put $\mathcal L_k=\{\ell\in\mathcal L: i(\ell)\ge k\}$. Since $i^2=\sum_{k=1}^{i}(2k-1)$, for
every integer $K\ge1$
$$S=\sum_{\ell}\min(i(\ell),K)^2+\sum_{k=K+1}^{n}(2k-1)|\mathcal L_k| .$$
The first sum is $\le K\sum_\ell i(\ell)=Kmn^2$. If moreover $K\ge2+2n^2/p$, then every $k\ge K+1$
satisfies the hypothesis of Lemma 1 (with $N=n^2$, $L=\mathcal L_k$), so
$(2k-1)|\mathcal L_k|\le16n^2+1024n^4/k^2$ and
$$\sum_{k=K+1}^{n}(2k-1)|\mathcal L_k|\le16n^3+1024\,n^4\sum_{k>K}k^{-2}\le16n^3+\frac{1024\,n^4}{K}.$$
Thus, for every integer $K\ge2+2n^2/p$,
$$S\le Kmn^2+\frac{1024\,n^4}{K}+16n^3 .\qquad(\star)$$
Choose $K=\lceil\max(32n/\sqrt m,\ 2+2n^2/p)\rceil$, so $32n/\sqrt m\le K\le 32n/\sqrt m+2n^2/p+3$. Then
$$S\le\big(32n^3\sqrt m+2mn^4/p+3mn^2\big)+32n^3\sqrt m+16n^3\le 83\,n^3\sqrt m+2mn^4/p,$$
using $mn^2\le n^3\le n^3\sqrt m$ (here $m\le n$ is used). Next,
$83n^3\sqrt m+2mn^4/p\le85\,n^3m\max(m^{-1/2},n/p)=85\,n^3m/\min(\sqrt m,p/n)$. Finally
$\min(\sqrt m,p/n)\ge\min(m,p/n)^{1/2}$: if $p/n\ge m$ both sides equal $\sqrt m$; if
$\sqrt m\le p/n<m$ the left side is $\sqrt m>(p/n)^{1/2}$; if $p/n<\sqrt m$ the left side is
$p/n\ge(p/n)^{1/2}$ because $n\le p$. $\square$

**Corollary 2 (claim C).** If $(\mathrm{ST}_p)$ holds for all primes $p$, then $(\mathrm{TC}_{1/2})$ holds with
implied constant $85$. Together with Corollary 1, $c_0=1/2$ is the best possible exponent in
Theorem C, and it is attained (not merely approached).

Remarks on Theorem 2.
* **Sharper form, and sharpness of both terms.** Theorem 2 gives
  $S\le85\min(p/|A|,|B|^{1/2})^{-1}|A|^3|B|$, which is stronger than $(\mathrm{TC}_{1/2})$ whenever
  $p/|A|<|B|$. Both terms of $83n^3\sqrt m+2mn^4/p$ are necessary: $S\ge mn^4/p$ always by (0.1), and
  $S\ge\frac{1}{6\sqrt2}n^3\sqrt m$ for the family of Theorem 1. So, under $(\mathrm{ST}_p)$, the exponent $1/2$
  is forced only by the regime $\min=|B|$; in the regime $p/|A|\le|B|^{1/2}$ the bound is
  $\ll(|A|/p)|A|^3|B|$, matching (0.1).
* **What is actually used.** $(\mathrm{ST}_p)$ is used only for the Cartesian product $P=A\times A$, for
  lines with slopes in $B$, and only for $k$-rich lines with $k>K\ge\max(32n/\sqrt m,2+2n^2/p)$.
* **Implicit-constant version.** With Miao–Xie's Theorem 1.2 in the form
  $|\mathcal L_r(P)|\le C(|P|^2/r^3+|P|/r)$ for $r\ge\max\{2,16|P|/p\}$, the same argument (with
  $K=\lceil\max(n/\sqrt m,\,2+16n^2/p)\rceil$) gives $S\le(4+4C)n^3\sqrt m+16mn^4/p$, hence
  $(\mathrm{TC}_{1/2})$ with constant $4C+20$.
* **$|A|<|B|$.** Without the hypothesis $m\le n$, the proof gives
  $S\le64n^3\sqrt m+3mn^2+16n^3+2mn^4/p$.

---

### 3. Further remarks

**3.1 ($0\in B$).** If $B\subset\mathbb F_p$ with $0\in B$ is allowed, then
$S(A,B)=S(A,B\setminus\{0\})+n$. Since $m\mapsto m\min(X,m)^{-1/2}$ is nondecreasing and
$n\le n^3\le n^3m\min(p/n,m)^{-1/2}$, Theorem 2 gives $(\mathrm{TC}_{1/2})$ with constant $86$. Theorem 1 is
unaffected ($0\notin B$ there).

**3.2 (Consistency).** For the family of Theorem 1, $p>NM^2\ge nm$, so $mn^4/p<n^3$, and the two
theorems give $\frac{1}{6\sqrt2}\le S/(|A|^3|B|^{1/2})\le85$; numerically the ratio is about $1$–$1.25$.

---

### 4. Numerical checks (scratch script outside the repository)

* Lemma 0 identity $E(A,bA)=\sum_c i_b(c)^2$ checked against brute-force sumset counting on 200 random
  $(p,A,b)$ with $p<120$: all equal.
* Theorem 1 family ($N=M^2$, $p$ = least prime $>M^4$): checked $|B|=\Phi(M)$, $M^2/2<|B|\le M^2$,
  $p/|A|\ge|B|$, the exact formula of (3) for every $b$, the bound $E\ge(\frac23-\frac1M)N^3/h$ for every
  $b$, and both bounds of 3.2:

| $M$ | $\lvert A\rvert$ | $\lvert B\rvert$ | $p$ | $S/(\lvert A\rvert^3\lvert B\rvert^{1/2})$ |
|---:|---:|---:|---:|---:|
| 2 | 4 | 3 | 17 | 0.902 |
| 4 | 16 | 11 | 257 | 1.047 |
| 8 | 64 | 43 | 4099 | 1.160 |
| 12 | 144 | 91 | 20743 | 1.200 |
| 16 | 256 | 159 | 65537 | 1.223 |
| 20 | 400 | 255 | 160001 | 1.240 |
| 24 | 576 | 359 | 331777 | 1.248 |

  (Here $\min(p/|A|,|B|)=|B|$, so the last column is also $S/(\min^{-1/2}|A|^3|B|)$.)
* Theorem 2 inequality $S\le83n^3\sqrt m+2mn^4/p$ checked on 60 random configurations ($p<4100$,
  $n\le600$; $A$ an interval, a random set, an arithmetic or a geometric progression; $B$ random, an
  interval, or a Farey-type set): all satisfied; the largest observed value of
  $S/(n^3m\min(p/n,m)^{-1/2})$ was $1.10$.

---

## Comparison and rating

Written only after the section above was saved. That section is unchanged here: it is byte-identical to the version
recorded in commit `4e03f1c` (2026-12-05 22:45:30 UTC), which was made before `CONSTRUCTOR.md` was read. Compared
against `targets/bdfkk-c0/CONSTRUCTOR.md` (Sections 0–4 and 6 read in full; Sections 5 and 7 skimmed) and `NOTE.md`.

**Numbering.** The two files number the theorems in opposite order. CONSTRUCTOR Theorem 1 (with Corollary 1) is the
conditional upper bound, i.e. my Theorem 2. CONSTRUCTOR Theorem 2 (with Corollary 2) is the unconditional example,
i.e. my Theorem 1. The ratings below use the CONSTRUCTOR numbering.

### Ratings

| Item | Rating |
|---|---|
| Claim (U): unconditionally, no $c_0>1/2$ | **VALID** |
| Claim (C): $c_0=1/2$, assuming the sharp prime-field Szemerédi–Trotter bound | **VALID** as a conditional implication |
| CONSTRUCTOR Theorem 1 + Corollary 1 (explicit conditional bound, constant 179) | **VALID** (conditional on IT) |
| CONSTRUCTOR Theorem 2 + Corollary 2 (example, constant 0.0744) | **VALID** |

* **(U).** I proved it independently (my Theorem 1 and Corollary 1). Every step of CONSTRUCTOR Theorem 2 and
  Corollary 2 was checked line by line and is correct.
* **(C).** I proved it independently (my Theorem 2 and Corollary 2). The hypothesis used is Lewko,
  arXiv:2609.27023v3, Theorem 1, inequality (4) ("main-prime"):
  $I(P,L)\le3(|P||L|)^{2/3}+|P|+|L|+|P||L|/p$ over $\mathbb F_p$, with no size restriction. The CONSTRUCTOR quotes
  the same inequality verbatim. Without the hypothesis, (C) is only as reliable as that unrefereed preprint (or, with
  an unspecified constant, Miao–Xie's Theorems 1.1/1.2). I did not audit either preprint.
* **CONSTRUCTOR Theorem 1 + Corollary 1.** Checked line by line:
  * Lemma 1: distinct lines, the energy identity, $\sum i=KN^2$, $i\le N$, and the layer-cake identity.
  * Lemma 2: the threshold $t\ge2(1+m/p)$ absorbs $n+mn/p$; the split gives $1728m^2/t^3+4m/t$.
  * Lemma 3(a): $\sum_j\min(\alpha,\beta/j^2)\le\int_0^\infty=2\sqrt{\alpha\beta}$.
  * Low range: $(T-1)KN^2<2(1+N^2/p)KN^2$.
  * High range: Markov combined with Lemma 2, $\min(a,b+c)\le\min(a,b)+c$, and $2\sqrt{6912}=166.28\le167$.
  * Corollary 1: the four ratios are each $\le M'^{-1/2}$ using $1\le M'\le\min(|A|,|B|,p/|A|)$; $2+2+8+167=179$.
* **CONSTRUCTOR Theorem 2 + Corollary 2.** Checked line by line:
  * No wraparound: $(x+y)(N-1)<2mN\le m^2N<p$.
  * Distinct ratios: $|xy'-x'y|<m^2<p$.
  * The exact formula, which uses $\gcd(x,y)=1$ through $x\mid d_1$.
  * The count of $s$: $2\lfloor u\rfloor+1\ge u$, giving $E\ge N^3/(8m)$.
  * $\Phi(m)\ge(2-\pi^2/6)m^2$, and $\sqrt{2-\pi^2/6}/8=0.07448$.
  * $\min(p/|A|,|B|)=|B|$.

  Corollary 2 is immediate from these.
* **Code.** All four CONSTRUCTOR scripts were re-run on copies outside the repository. Each prints "ALL CHECKS PASSED"
  (or the stated values), and every output is byte-identical to the stored `.out` file.

### Agreement

* **(U), same construction.** Both use $A=\{1,\dots,N\}$ and $B=\{x/y:1\le x,y\le m\}$ (coprime representatives),
  with $N\ge m^2$ and $p>Nm^2$. Both derive the same exact formula
  $E(A,(x/y)A)=\sum_{s}(N-|s|x)_+(N-|s|y)_+$ and the same lower bound $\asymp N^3/\max(x,y)$, and both conclude
  $\sum_bE\gg|A|^3|B|^{1/2}$ with $\min(p/|A|,|B|)=|B|\to\infty$.
* **(C), same architecture.** Both write the energy as the sum of squared richness of lines through $A\times A$ with
  slope parameter in $B$, use the layer-cake identity and a rich-line lemma derived from Lewko (4) at the same
  threshold $2(1+|P|/p)$, then sum. Both get
  $\sum_bE\ll|A|^3|B|^{1/2}+|A|^4|B|/p$ (plus lower-order terms), hence $c_0=1/2$, attained.
* **Further agreements.**
  * Both remark that Miao–Xie Theorem 1.2 yields the same result with an unspecified constant.
  * Both note that $b=0$ is harmless.
  * Both identify the heuristic limit $10/(\pi\sqrt6)\approx1.2995$ for the normalized ratio of the example.
  * At the shared data points the numerics coincide: 1.1602 at $(m,N,p)=(8,64,4099)$ and 1.2004 at
    $(12,144,20743)$.

### Discrepancies (none affects validity)

1. **Constants.** Upper bound: 179 (CONSTRUCTOR) vs 85 (mine). The difference comes from the rich-line split
   ($1728/t^3+4/t$ vs $512/k^3+8/k$) and from the summation (Markov plus integral comparison vs an explicit threshold
   $K\approx32|A|/|B|^{1/2}$). Lower bound: 0.0744 vs $1/(6\sqrt2)\approx0.118$, from a coarser count of $s$ and a
   coarser coprime-pair bound ($2-\pi^2/6$ vs $7/4-\pi^2/8$). All four constants are correct.
2. **$|A|<|B|$.** The CONSTRUCTOR's Theorem 1 does not assume $|A|\ge|B|$, and Corollary 1 gives
   $\min(|A|,|B|,p/|A|)^{-1/2}$ with constant 179, covering BDFKK's extension without splitting $B$. This is more
   than I wrote: I recorded only the raw inequality $S\le64n^3\sqrt m+3mn^2+16n^3+2mn^4/p$. Checked: correct.
3. **Normalization.** I state the sharper form $S\le85\min(p/|A|,|B|^{1/2})^{-1}|A|^3|B|$. It shows that the
   exponent $1/2$ is forced only in the regime $\min=|B|$. The CONSTRUCTOR's Theorem 1 implies the same, and its
   Remark 3.7(a) says each term is needed, but it does not state it in this form. No conflict.
4. **Line parametrization.** The CONSTRUCTOR uses lines $x+by=c$ (sumset form); I use $y=bx+c$ (difference form).
   They are equivalent. NOTE.md L3's suggested points $(a_2-a_4,a_3-a_1)$ are used by neither, and neither needs them.
5. **Not checked by me.** I did not verify the CONSTRUCTOR's literature and novelty survey (Section 5), the RIP
   side remarks (Section 7), or its reading of the Lean formalization. Presentational point: Section 0 says
   "the best published exponent is $c_0=1/3$" without the range restriction ($|A|\ll p^{2/3}$, $|X|\le|A|^3$) that
   Section 5.1 attaches to the Murphy–Petridis lemma. The headline should carry that restriction.

**Summary.** Both claims are confirmed by an independent proof:
* (U) is unconditional: Theorem C fails for every $c_0>1/2$.
* (C) holds conditionally on Lewko's inequality (4): Theorem C holds with $c_0=1/2$ and an explicit constant.

So, conditionally, the best possible value asked for in BDFKK Remark 6 (TeX line 1037) is exactly $c_0=1/2$, and it
is attained. The CONSTRUCTOR's written proofs are correct as written; I found no mathematical errors.

---
