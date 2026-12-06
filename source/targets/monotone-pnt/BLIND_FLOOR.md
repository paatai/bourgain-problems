# BLIND_FLOOR: blind reconstruction of the monotone-PNT floor

Target: `monotone-pnt`. Role: blind reconstructor (project BOURGAIN72, owner Paata Ivanisvili).
The section "Independent reconstruction" was written and saved before opening any file under `targets/` or
`paper/`, and without any web search for the claim. The section "Comparison and rating" was appended afterwards.

## Claim under test (as given to the reconstructor)

Identify $0\le x<2^n$ with its binary digits $(x_0,\dots,x_{n-1})\in\{0,1\}^n$, $x=\sum_i x_i2^i$ ($x_0$ least
significant). $\Lambda$ is the von Mangoldt function. For $f:\{0,1\}^n\to\{0,1\}$ monotone (nondecreasing in each
digit) with $f(x)=0$ for every even $x$, put $\mu=2^{-n}|f^{-1}(1)|$.

**CLAIM.** There is an absolute $n_4$ such that for every $n\ge n_4$ some such $f$ satisfies
$$\Big|\sum_{0<x<2^n}\Lambda(x)f(x)-2^{n+1}\mu\Big|\ \ge\ \frac{2^n}{5\sqrt{n\log n}} .$$

Allowed input: the prime number theorem (PNT) with any classical error term, and elementary estimates.
$\log$ is the natural logarithm throughout. If $\log_2$ were meant, the right side would be smaller, so everything
below covers that reading too.

## Independent reconstruction

**Outcome: the claim is TRUE (PROVED below), and a stronger statement holds.** For every $n\ge2$ some admissible
$f$ has deviation at least
$$\binom{n-1}{\lfloor (n-1)/2\rfloor}-\#\{\text{prime powers }<2^n\}=(1-o(1))\,\frac{2^n}{\sqrt{2\pi n}} ,$$
so the floor is of order $2^n/\sqrt n$, which is larger than the claimed $2^n/\sqrt{n\log n}$ by a factor of order
$\sqrt{\log n}$. There are two proofs:

- **Route A** (main proof, elementary). It compares $U_{k+1}$ with $U_{k+1}$ plus the *composites* of the middle
  layer. It uses only Chebyshev's upper bound and gives an explicit $n_4=256$ (in fact $n_4=224$).
- **Route B** (the hinted route). It compares $U_{k+1}$ with $U_{k+1}$ plus the *primes* of one layer. It uses PNT
  and gives the claim with constant $\frac14$ (asymptotically $\frac{1}{2\sqrt2}$) in place of $\frac15$. With the
  explicit classical Rosser–Schoenfeld form of PNT it gives $n_4=36$.

### 0. Conventions and the key identity

- $O_n=\{x\in[0,2^n):x_0=1\}$ is the set of odd numbers below $2^n$. $|x|=\sum_i x_i$ is the binary digit sum. The
  partial order is $x\preceq y\iff x_i\le y_i$ for all $i$.
- $f$ is nondecreasing in each digit $\iff$ ($x\preceq y\Rightarrow f(x)\le f(y)$). To see this, walk from $x$ to $y$
  by switching the differing digits from 0 to 1 one at a time. This holds $\iff$ $S:=f^{-1}(1)$ is an up-set
  ($x\in S$, $x\preceq y\Rightarrow y\in S$). Also, $f$ vanishes on even numbers $\iff S\subseteq O_n$. Call such
  $f$ (or $S$) *admissible*. Conversely, every up-set $S\subseteq O_n$ gives an admissible $f=1_S$.
- Layers: $L_k=\{x\in O_n:|x|=k\}$ for $1\le k\le n$, with $|L_k|=\binom{n-1}{k-1}$ (the digit $x_0=1$ is fixed and
  $k-1$ of the other $n-1$ digits are chosen). Also $U_k=\{x\in O_n:|x|\ge k\}$ and $U_{n+1}=\emptyset$.
- $D_n(f):=\sum_{0<x<2^n}\Lambda(x)f(x)-2^{n+1}\mu$. Since $2^{n+1}\mu=2|S|$ and $0\notin S$,

$$\textbf{(KEY)}\qquad D_n(1_S)=\sum_{x\in S}\bigl(\Lambda(x)-2\bigr).$$

  Hence, for disjoint $S,T$: $D_n(1_{S\cup T})-D_n(1_S)=\sum_{x\in T}(\Lambda(x)-2)$.

### 1. Sandwich lemma

**Lemma 1.** Let $1\le k\le n$ and $U_{k+1}\subseteq S\subseteq U_k$. Then $S$ is an up-set contained in $O_n$, so
$1_S$ is admissible.

*Proof.* $S\subseteq U_k\subseteq O_n$. Let $x\in S$ and $x\preceq y$. Then $y_0\ge x_0=1$ and $|y|\ge|x|\ge k$. If
$|y|\ge k+1$ then $y\in U_{k+1}\subseteq S$. If $|y|=k$ then $|x|=k=|y|$, and $x\preceq y$ forces $y=x\in S$. $\square$

**Corollary 2.** For every $1\le k\le n$ and every $T\subseteq L_k$,
$$\max\bigl\{|D_n(1_{U_{k+1}})|,\ |D_n(1_{U_{k+1}\cup T})|\bigr\}\ \ge\ \tfrac12\Bigl|\sum_{x\in T}(\Lambda(x)-2)\Bigr| .$$
*Proof.* Both sets are admissible by Lemma 1. By (KEY) their $D_n$-values differ by $\sum_{x\in T}(\Lambda(x)-2)$.
Apply the triangle inequality. $\square$

Taking $T=\{x\in L_k:\Lambda(x)>2\}$ and $T=\{x\in L_k:\Lambda(x)<2\}$ shows, more generally, that
$\max_f|D_n(f)|\ge\frac12\sum_{x\in L_k}|\Lambda(x)-2|$ for every $k$.

### 2. Elementary inputs

**Lemma 3 (central binomial coefficient).** For $N\ge1$, $\binom{N}{\lfloor N/2\rfloor}\ge 2^N/\sqrt{2(N+1)}$.

*Proof.* For $m\ge1$, $4^{-m}\binom{2m}{m}=\prod_{j=1}^m\frac{2j-1}{2j}=:P_m$. Using $(2j-1)^2\ge(2j-2)(2j)$ for
$j\ge2$,
$P_m^2\ge\frac14\prod_{j=2}^m\frac{(2j-2)(2j)}{(2j)^2}=\frac14\prod_{j=2}^m\frac{j-1}{j}=\frac1{4m}$, so
$\binom{2m}{m}\ge 4^m/(2\sqrt m)$.
- If $N=2m$: $\binom{N}{m}\ge 2^N/\sqrt{2N}$.
- If $N=2m+1$ ($m\ge0$): $\binom{2m+1}{m}=\frac12\binom{2m+2}{m+1}\ge \frac{2^{2m+1}}{2\sqrt{m+1}}=\frac{2^N}{\sqrt{2(N+1)}}$.
$\square$

**Lemma 4 (Chebyshev-type upper bounds, elementary).**
(a) $\theta(x)=\sum_{p\le x}\log p<x\log4$ for real $x\ge1$.
(b) $\pi(2^n)<2^{n/2}+4\cdot 2^n/n$ for $n\ge1$.
(c) The number $\Pi^*(2^n)$ of prime powers $p^m$ ($m\ge1$) below $2^n$ satisfies
$\Pi^*(2^n)<4\cdot2^n/n+(n-1)2^{n/2}$ for $n\ge2$.

*Proof.*
(a) We show $\prod_{p\le N}p<4^N$ for integers $N\ge1$ by induction. The cases $N=1,2$ are clear. If $N\ge4$ is
even, it is not prime, and the bound follows from the one for $N-1$. If $N=2m+1$ with $m\ge1$, every prime
$p\in(m+1,2m+1]$ divides $\binom{2m+1}{m}=\frac{(2m+1)!}{m!\,(m+1)!}$. Moreover
$2\binom{2m+1}{m}=\binom{2m+1}{m}+\binom{2m+1}{m+1}\le 2^{2m+1}$. Hence
$\prod_{p\le 2m+1}p\le\binom{2m+1}{m}\prod_{p\le m+1}p<4^m\cdot4^{m+1}=4^{N}$. Finally apply this with $N=\lfloor x\rfloor$.
(b) $\pi(x)\le\pi(\sqrt x)+\#\{\sqrt x<p\le x\}\le\sqrt x+\theta(x)/\log\sqrt x<\sqrt x+4x\log2/\log x$. Put $x=2^n$.
(c) If $p^m<2^n$ with $m\ge2$, then $2\le m\le n-1$ and $p<2^{n/m}\le 2^{n/2}$. That gives fewer than $2^{n/2}$ primes
for each of the at most $n-2$ values of $m$. Add (b). $\square$

**Lemma 5 (Hoeffding, counting form).** For $N\ge1$ and $t>0$,
$\#\{y\in\{0,1\}^N:\ ||y|-N/2|\ge t\}\le 2^{N+1}e^{-2t^2/N}$.

*Proof.* $\sum_y e^{\lambda(|y|-N/2)}=2^N\cosh(\lambda/2)^N\le 2^Ne^{N\lambda^2/8}$, using $\cosh u\le e^{u^2/2}$
(compare the series term by term). Therefore $\#\{|y|-N/2\ge t\}\le 2^Ne^{-\lambda t+N\lambda^2/8}=2^Ne^{-2t^2/N}$
for $\lambda=4t/N$. The lower tail is symmetric. $\square$

**PNT input (Route B only).** $\theta(x)=x(1+o(1))$. For explicit constants we use the classical explicit form of
Rosser–Schoenfeld (1962): $\pi(x)<1.25506\,x/\log x$ for $x>1$, and $\theta(x)>x(1-1/\log x)$ for $x\ge41$.

### 3. Route A: composites of the middle layer (main proof, elementary)

**Theorem A.** For every $n\ge2$ there is an admissible $f$ with
$$|D_n(f)|\ \ge\ \binom{n-1}{\lfloor (n-1)/2\rfloor}-\Pi^*(2^n)\ >\ \frac{2^n}{2\sqrt{2n}}-\frac{4\cdot2^n}{n}-(n-1)\,2^{n/2}.$$

*Proof.* Let $k=1+\lfloor (n-1)/2\rfloor$ and $C=\{x\in L_k:\Lambda(x)=0\}$, the elements of the layer that are not
prime powers. Since $\sum_{x\in C}(\Lambda(x)-2)=-2|C|$, Corollary 2 with $T=C$ shows that $1_{U_{k+1}}$ or
$1_{U_{k+1}\cup C}$ has $|D_n|\ge|C|$. Now $|C|\ge|L_k|-\Pi^*(2^n)$. By Lemma 3 with $N=n-1$,
$|L_k|=\binom{n-1}{\lfloor (n-1)/2\rfloor}\ge 2^{n-1}/\sqrt{2n}$. Finish with Lemma 4(c). $\square$

**Corollary A (the claim, with explicit $n_4$).** For every $n\ge256$ (in fact for every $n\ge224$), some
admissible $f$ satisfies $|D_n(f)|\ge 2^n/(5\sqrt{n\log n})$.

*Proof.* By Theorem A, $|D_n(f)|>\frac{2^n}{\sqrt n}h(n)$ with
$h(n)=\frac1{2\sqrt2}-\frac4{\sqrt n}-(n-1)\sqrt n\,2^{-n/2}$. It suffices to show $h(n)\ge\frac{1}{5\sqrt{\log n}}$.
For $n\ge256$:
- $\frac4{\sqrt n}\le\frac14$.
- $(n-1)\sqrt n\,2^{-n/2}\le n^{3/2}2^{-n/2}\le 256^{3/2}2^{-128}=2^{-116}$, because $n^{3/2}2^{-n/2}$ is decreasing
  for $n\ge5$.
- $\frac1{2\sqrt2}>0.35355$.
- $\log n\ge 8\log 2>5.5448>2.354^2$, so $\frac1{5\sqrt{\log n}}<\frac1{11.77}<0.08497$.

Hence $h(n)-\frac1{5\sqrt{\log n}}>0.35355-0.25-2^{-116}-0.08497>0.0185>0$.

A 40-digit evaluation (not needed for the proof) confirms that $h(n)\ge1/(5\sqrt{\log n})$ first holds at $n=224$
($h-\tfrac{1}{5\sqrt{\log n}}=+3.2\cdot10^{-4}$, versus $-3.2\cdot10^{-4}$ at $n=223$). It then holds for all larger
$n$, because every subtracted term is decreasing for $n\ge6$. $\square$

**Remarks on Route A.**
1. $\binom{n-1}{\lfloor (n-1)/2\rfloor}\sim 2^n/\sqrt{2\pi n}$ and $\Pi^*(2^n)=O(2^n/n)$, so
   $\max_f|D_n(f)|\ge(1-o(1))\,2^n/\sqrt{2\pi n}\approx0.399\cdot2^n/\sqrt n$. The claim's
   $2^n/(5\sqrt{n\log n})$ is smaller by a factor of order $\sqrt{\log n}$.
2. With Rosser–Schoenfeld in place of Lemma 4(b), $\Pi^*(2^n)<1.8107\cdot2^n/n+(n-2)2^{n/2}$, and the same
   computation gives $n_4=52$.
3. The mechanism is not arithmetic. It only uses that $|\Lambda-2|=2$ on all but $O(2^n/n)$ points of the middle
   layer, which has $\asymp 2^n/\sqrt n$ points, and that any subset of a single layer can be added on top of
   $U_{k+1}$ without losing monotonicity.

### 4. Route B: primes of one layer (the hinted route)

For $1\le k\le n$ let $P_k=\{p\in L_k: p\ \text{prime}\}$. Each odd prime below $2^n$ lies in exactly one $P_k$. Put
$E_k=\sum_{p\in P_k}(\log p-2)$.

**(B1)** By Corollary 2 with $T=P_k$:
$\max\{|D_n(1_{U_{k+1}})|,|D_n(1_{U_{k+1}\cup P_k})|\}\ge\frac12|E_k|$. The set $U_{k+1}\cup P_k$ contains the
primes of layer $k$ and $U_{k+1}$ does not.

**(B2)** $\sum_{k=1}^nE_k=\sum_{3\le p<2^n}(\log p-2)=\theta(2^n)-2\pi(2^n)+2-\log2$.

**(B3) Tail.** Fix $t>0$ and let $K=\{k\in[1,n]:|k-\frac{n+1}{2}|\le t\}$, so $\#K\le 2t+1$. For $x\in O_n$ we have
$|x|-\frac{n+1}2=|y|-\frac{n-1}2$ with $y=(x_1,\dots,x_{n-1})$, and $y$ runs bijectively over $\{0,1\}^{n-1}$.
Since $E_k\le\sum_{p\in P_k}\log p\le|P_k|\,n\log2$ and $P_k\subseteq L_k$, Lemma 5 with $N=n-1$ gives
$$\sum_{k\notin K}E_k\ \le\ n\log 2\cdot 2^n e^{-2t^2/(n-1)} .$$

**(B4)** Take $t=\sqrt{(n-1)\log n}$, so the tail is at most $2^n\log2/n$. Then
$\sum_{k\in K}E_k\ge R_n:=\theta(2^n)-2\pi(2^n)-2^n\log 2/n$ (dropping $2-\log2>0$). If $R_n>0$, the pigeonhole
principle gives some $k\in K$ with $E_k\ge R_n/(2t+1)$, and then by (B1)
$$\max_f|D_n(f)|\ \ge\ \frac{R_n}{2\bigl(2\sqrt{(n-1)\log n}+1\bigr)} .$$

**(B5) Conclusion.**
- *Via PNT.* $R_n=2^n(1-o(1))$, by PNT for $\theta$ and Lemma 4(b) for $\pi$. Hence
  $\max_f|D_n(f)|\ge(1-o(1))\,2^n/(4\sqrt{n\log n})$, which exceeds $2^n/(5\sqrt{n\log n})$ for all large $n$.
- *Explicitly, with Rosser–Schoenfeld* (valid since $2^n\ge41$):
  $R_n\ge2^n\bigl(1-\frac{1+2\cdot1.25506}{n\log 2}-\frac{\log2}{n}\bigr)>2^n(1-\frac{5.758}{n})$. We need
  $5\sqrt{n\log n}\,(1-\frac{5.758}{n})\ge 2(2\sqrt{(n-1)\log n}+1)$. The right side is at most
  $4\sqrt{n\log n}+2$, so it suffices that $\sqrt{n\log n}\,(1-\frac{28.79}{n})\ge2$. This holds at $n=36$
  ($11.358\times0.2003>2.27$), and the left side increases for $n>28.79$. So Route B proves the claim with
  $n_4=36$.

**(B6) The best this route gives, and why $\sqrt{\log n}$ appears.** With $t=\sqrt{\frac{n-1}{2}\log(n\log n)}$,
the tail is at most $2^n\log 2/\log n=o(2^n)$ and $2t+1\sim\sqrt{2n\log n}$. This gives
$\max_f|D_n(f)|\ge(1-o(1))\,2^n/(2\sqrt2\,\sqrt{n\log n})$.

The loss of $\sqrt{\log n}$ against Route A comes from the method. PNT alone cannot locate the primes in a
prescribed layer. So one must pigeonhole over a window of about $\sqrt{2n\log n}$ layers. That window has to be
wide enough that the number of integers outside it, which is the only available bound for the primes there, is
$o(\pi(2^n)\cdot\log 2^n)$, that is, $ne^{-2t^2/n}=o(1)$. Route A avoids this by using composites, whose number in
the middle layer is known up to $O(2^n/n)$.

### 5. Numerical sanity check (NUMERICAL: evidence only, not used in any proof)

An exact sieve up to $2^{27}$ was run. In the table, "A" means $\max(|D_n(1_{U_{k+1}})|,|D_n(1_{U_{k+1}\cup C})|)$ at
the middle layer $k=1+\lfloor (n-1)/2\rfloor$, and "B" means
$\max_k\max(|D_n(1_{U_{k+1}})|,|D_n(1_{U_{k+1}\cup P_k})|)$. Both are given as ratios to the target
$2^n/(5\sqrt{n\log n})$.

| n | 4 | 5 | 6 | 8 | 10 | 12 | 16 | 20 | 24 | 27 |
|---|---|---|---|---|---|---|---|---|---|---|
| A / target | 0.80 | 0.46 | 1.33 | 3.14 | 4.14 | 3.58 | 5.27 | 5.50 | 6.07 | 6.47 |
| B / target | 2.42 | 1.75 | 2.49 | 2.52 | 3.93 | 5.50 | 5.13 | 6.03 | 6.19 | 6.42 |

For every $4\le n\le27$ at least one family beats the target, and family A alone does so for $6\le n\le 27$. The
ratios grow slowly, as expected from the extra $\sqrt{\log n}$. At $n=27$, family A gives
$1.77\,|L_k|\approx 0.71\cdot 2^n/\sqrt{n}$.

### Status at saving time (before reading any target or paper file)

- CLAIM: **PROVED**. Route A is elementary with $n_4=256$ (in fact 224). Route B uses PNT, with $n_4=36$ via
  Rosser–Schoenfeld.
- Stronger statement: **PROVED**. $\max_f|D_n(f)|\ge\binom{n-1}{\lfloor (n-1)/2\rfloor}-\Pi^*(2^n)=(1-o(1))2^n/\sqrt{2\pi n}$.
  The $\sqrt{\log n}$ in the claim comes from the hinted method, not from the problem.

## Comparison and rating

(Written after the section above was saved. Source read: `paper/monotone_pnt/monotone_pnt.tex`, Proposition
`prop:floor` and its proof (lines 470–493). For definitions, also read §2 (lines 141–185: `eq:hoeffding`,
`eq:halfcube`, $G=\Lambda\circ\iota$, Lemma `lem:moments`), the definition of $\mathcal M_n$ (line 270), and the places that
cite the proposition (abstract line 32, intro line 134, numerics lines 494–508, open question line 513).)

### Ratings

| Item | Rating |
|---|---|
| The claim (Proposition `prop:floor`) | **VALID** |
| The paper's proof of `prop:floor` | **VALID** (complete and correct; the floor it proves is not sharp, see D1) |

### The paper's proof, step by step

The paper works on the odd half-cube $\{0,1\}^m$, $m=n-1$, with $\iota(y)=1+\sum_{j\ge1}y_j2^j$ and $G=\Lambda\circ\iota$.
Its layer index $l=|y|$ is my $k-1$. Its $T_l,S_l$ are my $U_{l+1},L_{l+1}$. Its $P_l=\{y\in S_l:G(y)>0\}$ is the set
of odd *prime powers* in the layer; mine are primes only, which makes no difference.

1. $e(A)=\sum_{y\in A}(G(y)-2)$ via `eq:halfcube`. This is identical to my (KEY), since $2^{n+1}\mu(f_A)=2|A|$ and
   $\sum\Lambda f_A=\sum_A G$. Correct.
2. "$T_l$ and $T_l\setminus P_l$ are up-sets, since every $y'\ne y$ above $y\in S_l$ lies in $T_{l+1}$." This is my
   Lemma 1, since $T_{l+1}\subseteq T_l\setminus P_l\subseteq T_l$. Correct. That $f_A\in\mathcal M_n$ is also correct:
   $\iota$ is an order isomorphism onto the odd numbers. If $x\preceq x'$ and $x$ is odd, then $x'$ is odd and
   $\iota^{-1}(x)\le\iota^{-1}(x')$, so the extension by zero of $1_A\circ\iota^{-1}$ is monotone.
3. `eq:floor`: $e(T_l)-e(T_l\setminus P_l)=\sum_{S_l}G-2|P_l|$, because $G=0$ on $S_l\setminus P_l$, and then the
   triangle inequality. This is my (B1), with the same difference set and the same factor $\frac12$. Correct.
4. $\sum_yG=2^m\E G\ge2^m(2-\frac1n)$ by Lemma `lem:moments`. That lemma's proof, $\E G=2^{1-n}(\psi(2^n-1)-(n-1)\log 2)$
   plus PNT with the classical error term, is correct, and the step holds for $n\ge n_2$.
5. Tail: with $t=\sqrt{m\log n}$, `eq:hoeffding` applied to both tails gives at most $2\cdot2^mn^{-2}$ points outside
   $W$. Since $G<n\log2$, the $G$-mass outside $W$ is at most $2n\log2\cdot2^mn^{-2}=2^n\log2/n$. Correct, and it is
   exactly my (B3)–(B4) with the same $t$.
6. The number of odd prime powers below $2^n$ is at most $1.5\cdot2^n/n$ for large $n$. Correct, because
   $\pi(2^n)\sim2^n/(n\log2)\approx1.4427\cdot2^n/n$ and higher powers number $O(n2^{n/2})$.
7. $\sum_{l\in W}(\sum_{S_l}G-2|P_l|)\ge2^n(1-\frac1{2n}-\frac{\log2}{n}-\frac3n)\ge2^n(1-\frac5n)$. The arithmetic
   is correct: $\frac12+\log2+3<5$.
8. $|W|\le2t+1\le2\sqrt{n\log n}+1$, then pigeonhole and `eq:floor`. The lower bound obtained is
   $2^n(1-\frac5n)/\bigl(2(2\sqrt{n\log n}+1)\bigr)$. The implicit last step, $\ge 2^n/(5\sqrt{n\log n})$, is equivalent
   to $\sqrt{n\log n}\,(1-\frac{25}{n})\ge2$. This holds for every $n\ge32$ and fails for $6\le n\le31$ (checked to
   30 digits: the normalized gap is $-1.4\cdot10^{-6}$ at $n=31$ and $+1.3\cdot10^{-4}$ at $n=32$, and the left side
   is increasing). So "for large $n$" is
   justified, and $n_4=\max(n_2,\ n_{\rm pp},\ 32)$ is effective, where $n_{\rm pp}$ is the threshold for the
   $1.5\cdot2^n/n$ count.

No gap and no false step was found. The method is the same as my Route B: the hinted prime-layer comparison,
Hoeffding with $t=\sqrt{(n-1)\log n}$, pigeonhole over $\le2t+1$ layers, and asymptotic constant $\frac14$.

### Discrepancies (none of them invalidates the claim or the proof)

- **D1 (the floor is not sharp: the $\sqrt{\log n}$ can be removed, and PNT is not needed).** The paper's own set
  $T_l\setminus P_l$ equals $T_{l+1}\cup(S_l\setminus P_l)$, which is my Route A set. If one compares it with
  $T_{l+1}$ instead of $T_l$, then $e(T_l\setminus P_l)-e(T_{l+1})=-2|S_l\setminus P_l|$, so
  $$\max\bigl(|e(T_{l+1})|,|e(T_l\setminus P_l)|\bigr)\ \ge\ |S_l|-|P_l|\ \ge\ \binom{m}{\lfloor m/2\rfloor}-\Pi^*(2^n)
  \ =\ (1-o(1))\frac{2^n}{\sqrt{2\pi n}}\qquad(l=\lfloor m/2\rfloor).$$
  Here $\Pi^*(2^n)<4\cdot2^n/n+(n-1)2^{n/2}$ by Chebyshev (Lemma 4(c)), or $\Pi^*(2^n)\le1.5\cdot2^n/n$ for large $n$
  by PNT. This is my Theorem A, with $k=l+1$. It needs only Chebyshev's bound, and it gives the claim's inequality
  for every $n\ge224$. Consequences for the paper:
  - The abstract (line 32, "Unconditionally, the error cannot be $o(2^n/\sqrt{n\log n})$") and the intro (line 134)
    remain true, but can be upgraded to "cannot be $o(2^n/\sqrt n)$, by an elementary argument".
  - The bound $\theta^*\le\frac12$ is unchanged, but it is now witnessed without a log loss.
  - The numerics remark (line 508), "data consistent with $\max_f|E(f)|\asymp n^{-1/2}$", becomes half a theorem:
    $\liminf_n\sqrt n\max_f|E(f)|\ge1/\sqrt{2\pi}\approx0.399$. This is consistent with the paper's table values
    $0.72$–$0.87$, and with my own sieve: at $n=24$, $\sqrt{24}\,|E|\approx0.68$ for the Route A pair, against the
    paper's exact maximum $0.854$. Only the matching upper bound $O(n^{-1/2})$ would then remain open.
- **D2 (inputs and explicitness).** The paper uses $\E G\ge2-\frac1n$ (PNT for $\psi$, $n\ge n_2$) together with a
  $1.5\cdot2^n/n$ prime-power count "for large $n$", so its $n_4$ is effective but not stated. My Route B uses
  $\theta(2^n)-2\pi(2^n)$ with the explicit Rosser–Schoenfeld bounds and gets $n_4=36$. Route A gets $n_4=224$ with no
  PNT at all. These are differences of presentation only.
- **D3 (cosmetic).** The paper compares $T_l$ with $T_l\setminus P_l$; my Route B compares $U_{k+1}$ with
  $U_{k+1}\cup P_k$. The two pairs have the same difference set (the prime powers, or primes, of one layer) and give
  the same bound. The paper indexes layers by the weight $l$ on the half-cube, which is my $k-1$. The paper's
  $\log$ is natural (line 40), matching my reading.

### Summary

The claim is VALID and the paper's proof of Proposition `prop:floor` is VALID. It is the hinted argument, carried
out correctly, with the same window and the same asymptotic constant $\frac14$ as my independent Route B. The
independent reconstruction found a strictly stronger and more elementary floor. For every $n\ge2$,
$\max_f|D_n(f)|\ge\binom{n-1}{\lfloor (n-1)/2\rfloor}-\Pi^*(2^n)=(1-o(1))2^n/\sqrt{2\pi n}$, and this gives the
claim's inequality for every $n\ge224$ using only Chebyshev's bound. It is obtained by pairing the paper's own
extremal set $T_l\setminus P_l$ with $T_{l+1}$. Recommendation:
the coordinator may strengthen `prop:floor`, the abstract and the intro to "the error cannot be $o(2^n/\sqrt n)$",
after the usual audit.
